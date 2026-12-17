#!/bin/bash
set -eo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
if ./astrolab setup; then
    echo 'Instalação e testes concluídos. Consulte README.md para começar.'
else
    code=$?
    echo "Instalação interrompida (código $code). Consulte ../meta/logs/setup.log."
    read -r -p 'Prima Enter para fechar esta janela. '
    exit "$code"
fi
read -r -p 'Prima Enter para fechar esta janela. '
