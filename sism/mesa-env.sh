# Source in bash or zsh before compiling or running the model.
if [ -n "${BASH_VERSION:-}" ]; then
    _sism_env_file="${BASH_SOURCE[0]}"
elif [ -n "${ZSH_VERSION:-}" ]; then
    eval '_sism_env_file=${(%):-%x}'
else
    echo 'Source mesa-env.sh from bash or zsh.' >&2
    return 1
fi

_sism_root="$(cd -- "$(dirname -- "$_sism_env_file")" && pwd)"
_sism_mesa="$_sism_root/.local/mesa-24.08.1"
if [ -d "$_sism_root/../.local/mesa-24.08.1" ]; then
    _sism_mesa="$_sism_root/../.local/mesa-24.08.1"
fi

export MESA_DIR="${MESA_DIR:-${ASTROLAB_MESA_DIR:-$_sism_mesa}}"
export MESASDK_ROOT="${MESASDK_ROOT:-${ASTROLAB_SDK_DIR:-/Applications/mesasdk}}"
export GYRE_DIR="${GYRE_DIR:-$MESA_DIR/gyre/gyre}"
export OMP_NUM_THREADS="${OMP_NUM_THREADS:-4}"

if [ ! -f "$MESA_DIR/lib/libstar.a" ] ||
   [ ! -f "$MESASDK_ROOT/bin/mesasdk_init.sh" ] ||
   [ ! -x "$GYRE_DIR/bin/gyre" ]; then
    echo 'MESA, MESA SDK or standalone GYRE not found. Set MESA_DIR, MESASDK_ROOT and GYRE_DIR as described in README.md.' >&2
    unset _sism_env_file _sism_root _sism_mesa
    return 1
fi
if [ "$(tr -d '[:space:]' < "$MESA_DIR/data/version_number")" != r24.08.1 ]; then
    echo 'This model requires MESA r24.08.1.' >&2
    unset _sism_env_file _sism_root _sism_mesa
    return 1
fi
. "$MESASDK_ROOT/bin/mesasdk_init.sh"
export PATH="$MESA_DIR/scripts/shmesa:$PATH"
unset _sism_env_file _sism_root _sism_mesa

