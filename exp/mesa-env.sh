# Source this file from bash or zsh. The ./astrolab commands load it automatically.
if [ -n "${BASH_VERSION:-}" ]; then
    _astrolab_env_file="${BASH_SOURCE[0]}"
elif [ -n "${ZSH_VERSION:-}" ]; then
    eval '_astrolab_env_file=${(%):-%x}'
else
    echo 'Use bash or zsh to source mesa-env.sh.' >&2
    return 1
fi
export ASTROLAB_ROOT="$(cd -- "$(dirname -- "$_astrolab_env_file")" && pwd)"
export MESA_DIR="${ASTROLAB_MESA_DIR:-$ASTROLAB_ROOT/.local/mesa-24.08.1}"
export MESASDK_ROOT="${ASTROLAB_SDK_DIR:-/Applications/mesasdk}"
if [ -z "${ASTROLAB_SDK_DIR:-}" ] && [ -f "$ASTROLAB_ROOT/.local/mesasdk/bin/mesasdk_init.sh" ]; then
    export MESASDK_ROOT="$ASTROLAB_ROOT/.local/mesasdk"
fi
export OMP_NUM_THREADS="${OMP_NUM_THREADS:-4}"
export GYRE_DIR="$MESA_DIR/gyre/gyre"
export MPLCONFIGDIR="${MPLCONFIGDIR:-$ASTROLAB_ROOT/.local/matplotlib}"
export PIP_CACHE_DIR="${PIP_CACHE_DIR:-$ASTROLAB_ROOT/.local/pip-cache}"
export PYTHONPYCACHEPREFIX="${PYTHONPYCACHEPREFIX:-$ASTROLAB_ROOT/.local/python-cache}"
if [ -f "$MESASDK_ROOT/bin/mesasdk_init.sh" ]; then
    # The upstream SDK initialisation is not designed to run with nounset enabled.
    . "$MESASDK_ROOT/bin/mesasdk_init.sh"
fi
# Use the local Python packages after initialising the SDK's compiler paths.
if [ -x "$ASTROLAB_ROOT/.venv/bin/python3" ]; then
    export PATH="$ASTROLAB_ROOT/.venv/bin:$PATH"
fi
export PATH="$MESA_DIR/scripts/shmesa:$PATH"
unset _astrolab_env_file
