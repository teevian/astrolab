#!/bin/bash
# Run in Terminal.app: system packages need macOS administrator authentication.
set -Eeo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
LOG_DIR="$ROOT/../meta/logs"
mkdir -p "$ROOT/.local/downloads" "$LOG_DIR"
if [[ "${ASTROLAB_SETUP_LOGGING:-}" != 1 ]]; then
    # A normal pipeline also works in restricted shells without /dev/fd access.
    set +e
    ASTROLAB_SETUP_LOGGING=1 /bin/bash "$0" "$@" 2>&1 | tee -a "$LOG_DIR/setup.log"
    exit "${PIPESTATUS[0]}"
fi
trap 'code=$?; echo "Instalação interrompida na linha $LINENO (código $code). Consulte meta/logs/setup.log."; exit "$code"' ERR

if [[ "$(uname -s)" != Darwin || "$(uname -m)" != arm64 ]]; then
    echo 'Este instalador foi preparado para macOS em Apple Silicon.' >&2
    exit 1
fi
if ! xcode-select -p >/dev/null 2>&1; then
    echo 'Instale as Command Line Tools com xcode-select --install e volte a executar.' >&2
    exit 1
fi
for cmd in python3 make curl ditto pkgutil; do
    command -v "$cmd" >/dev/null || { echo "Falta o comando $cmd" >&2; exit 1; }
done

fetch() {
    local url="$1" destination="$2" expected_md5="${3:-}"
    if [[ -f "$destination" && -n "$expected_md5" ]]; then
        if [[ "$(md5 -q "$destination")" == "$expected_md5" ]]; then
            echo "A reutilizar $(basename "$destination") (checksum verificado)."
            return
        fi
    elif [[ -f "$destination" ]]; then
        return
    fi
    echo "A descarregar $(basename "$destination")..."
    curl --fail --location --proto '=https' --tlsv1.2 --connect-timeout 20 \
        --retry 3 --continue-at - --output "$destination.part" "$url"
    if [[ -n "$expected_md5" && "$(md5 -q "$destination.part")" != "$expected_md5" ]]; then
        echo "Checksum inválido: $destination.part. Remova apenas esse download e repita." >&2
        return 1
    fi
    mv "$destination.part" "$destination"
}

install_package() {
    local package="$1"
    # XQuartz is signed. Some official SDK packages are unsigned; their exact
    # bytes were already checked against the digest published by Zenodo.
    if ! pkgutil --check-signature "$package"; then
        if [[ "${2:-}" != checksum-verified ]]; then
            echo 'A assinatura do instalador não pôde ser verificada.' >&2
            return 1
        fi
        echo 'SDK identificado pelo checksum oficial verificado acima.'
    fi
    echo 'O macOS poderá pedir a palavra-passe de administrador para instalar este pacote.'
    sudo /usr/sbin/installer -pkg "$package" -target /
}

echo "Astrolab — instalação MESA 24.08.1 — $(date -u '+%Y-%m-%dT%H:%M:%SZ')"
echo 'São necessários cerca de 20 GB livres; o download do MESA ocupa 2,2 GB.'
python3 - "$ROOT" <<'PY'
import shutil, sys
free = shutil.disk_usage(sys.argv[1]).free
if free < 25 * 1024**3:
    raise SystemExit('São necessários pelo menos 25 GiB livres para download e compilação.')
PY

# Official stable XQuartz package. Homebrew is not required.
if [[ ! -f /opt/X11/lib/libX11.6.dylib ]]; then
    XQ="$ROOT/.local/downloads/XQuartz-2.8.6.pkg"
    fetch 'https://github.com/XQuartz/XQuartz/releases/download/XQuartz-2.8.6/XQuartz-2.8.6.pkg' "$XQ"
    install_package "$XQ"
fi
if [[ ! -f /opt/X11/lib/libX11.6.dylib ]]; then
    echo 'XQuartz não ficou disponível em /opt/X11.' >&2
    exit 1
fi

# Pin an official native ARM SDK. Reuse a pre-existing SDK when explicitly supplied.
SDK_ROOT="${ASTROLAB_SDK_DIR:-/Applications/mesasdk}"
if [[ -z "${ASTROLAB_SDK_DIR:-}" && -f "$ROOT/.local/mesasdk/bin/mesasdk_init.sh" ]]; then
    SDK_ROOT="$ROOT/.local/mesasdk"
fi
if [[ ! -f "$SDK_ROOT/bin/mesasdk_init.sh" ]]; then
    if [[ "$SDK_ROOT" != /Applications/mesasdk ]]; then
        echo "O SDK indicado em ASTROLAB_SDK_DIR não existe: $SDK_ROOT" >&2
        exit 1
    fi
    SDK="$ROOT/.local/downloads/mesasdk-aarch64-macos-26.6.1.pkg"
    fetch 'https://zenodo.org/records/20598224/files/mesasdk-aarch64-macos-26.6.1.pkg?download=1' \
        "$SDK" '2e72f36face25328bfc5d8c11cfdd662'
    install_package "$SDK" checksum-verified
fi
source "$ROOT/mesa-env.sh"
command -v gfortran
gfortran --version
[[ -f "$MESASDK_ROOT/bin/mesasdk_init.sh" ]]

if [[ ! -f "$MESA_DIR/install" ]]; then
    if [[ -e "$MESA_DIR" ]]; then
        echo "Já existe uma pasta incompleta em $MESA_DIR; reveja-a antes de repetir." >&2
        exit 1
    fi
    ZIP="$ROOT/.local/downloads/mesa-24.08.1.zip"
    fetch 'https://zenodo.org/records/13353788/files/mesa-24.08.1.zip?download=1' \
        "$ZIP" '75418c76ad48783cdb8a2cfdc8be020f'
    STAGING="$(mktemp -d "$ROOT/.local/unpack.XXXXXX")"
    echo 'A descomprimir MESA...'
    ditto -x -k "$ZIP" "$STAGING"
    if [[ -f "$STAGING/install" ]]; then
        SOURCE="$STAGING"
    else
        SOURCE=''
        for candidate in "$STAGING"/*; do
            if [[ -f "$candidate/install" && -d "$candidate/data" ]]; then
                SOURCE="$candidate"
                break
            fi
        done
    fi
    if [[ -z "$SOURCE" ]]; then
        echo "Arquivo inesperado; os ficheiros foram preservados em $STAGING" >&2
        exit 1
    fi
    mkdir -p "$(dirname "$MESA_DIR")"
    mv "$SOURCE" "$MESA_DIR"
    if [[ -d "$STAGING" ]]; then rmdir "$STAGING" 2>/dev/null || true; fi
fi

if [[ ! -f "$MESA_DIR/.astrolab-installed" ]]; then
    echo "A compilar MESA com OMP_NUM_THREADS=$OMP_NUM_THREADS..."
    (cd "$MESA_DIR" && ./install) 2>&1 | tee "$LOG_DIR/mesa-install.log"
    if ! grep -q 'MESA installation was successful' "$LOG_DIR/mesa-install.log"; then
        echo 'O instalador não confirmou uma compilação bem-sucedida.' >&2
        exit 1
    fi
    touch "$MESA_DIR/.astrolab-installed"
fi

# MESA builds GYRE's library/interface, but not its stand-alone executable.
# Build the frontends explicitly so the guide's gyre.in can be executed.
if [[ ! -x "$GYRE_DIR/bin/gyre" ]]; then
    echo 'A compilar o executável autónomo do GYRE...'
    make -C "$GYRE_DIR" install FRONTENDS=yes TOOLS=no IFACES=yes \
        2>&1 | tee "$LOG_DIR/gyre-install.log"
    if [[ ! -x "$GYRE_DIR/bin/gyre" ]]; then
        echo 'O executável do GYRE não foi criado.' >&2
        exit 1
    fi
fi

# Use the Apple-provided Python in a project-local virtual environment.
if [[ ! -x "$ROOT/.venv/bin/python3" ]]; then
    /usr/bin/python3 -m venv "$ROOT/.venv"
fi
# A completed local installation must also work without Internet access.
if ! "$ROOT/.venv/bin/python3" - "$ROOT/requirements.txt" <<'PY'
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
import sys
from pip._vendor.packaging.requirements import Requirement

missing = []
for line in Path(sys.argv[1]).read_text().splitlines():
    if not line.strip() or line.lstrip().startswith('#'):
        continue
    requirement = Requirement(line)
    try:
        installed = version(requirement.name)
    except PackageNotFoundError:
        missing.append(str(requirement))
        continue
    if installed not in requirement.specifier:
        missing.append(str(requirement))
if missing:
    print('Dependências Python a instalar: ' + ', '.join(missing))
    sys.exit(1)
print('Dependências Python já instaladas e compatíveis.')
PY
then
    "$ROOT/.venv/bin/python3" -m pip install -r "$ROOT/requirements.txt"
fi
"$ROOT/.venv/bin/python3" -m pip check

echo 'A validar os quatro modelos solares e os dados GOLF...'
"$ROOT/astrolab" test
"$ROOT/astrolab" status
echo 'Instalação e testes concluídos. Para validar o estudo, execute ./astrolab verify'
