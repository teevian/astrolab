# Sism

Modelo solar inicial do Laboratório de Astrofísica, com MESA r24.08.1 e
o GYRE 7.2.1 incluído nessa versão.

## Executar

É necessária uma instalação compilada do MESA, o MESA SDK correspondente
e o executável autónomo do GYRE. Se a instalação local não for encontrada
automaticamente, indicar os caminhos:

```bash
export MESA_DIR=/caminho/para/mesa-24.08.1
export MESASDK_ROOT=/caminho/para/mesasdk
export GYRE_DIR="$MESA_DIR/gyre/gyre"
```

Iniciar o ambiente e compilar:

```bash
source mesa-env.sh
./mk
./rn
"$GYRE_DIR/bin/gyre" gyre.in
```

O GYRE lê o modelo exportado em `solar.mesa` e escreve
`freqs_summary.txt`, com frequências em µHz. Executar GYRE só depois de
confirmar que o MESA terminou na idade pretendida.

As opções físicas encontram-se em `inlist_project`; a configuração das
oscilações está em `gyre.in`. O ponto de partida é a mistura GS98,
uma massa solar, Y₀ = 0,28, Z₀ = 0,02 e idade final de 4,57 Gyr.
Não é um modelo solar calibrado. A visualização PGSTAR está desligada
para permitir a execução sem janelas.

## Teste rápido

```bash
./test.sh
```

Este comando compila o mesmo programa num diretório temporário local
(`.runs/`), evolui apenas 20 modelos e testa o cálculo de frequências
GYRE. Não modifica os inlists principais nem representa uma evolução
completa até à idade solar.

Documentação: [MESA 24.08.1](https://docs.mesastar.org/en/24.08.1/) e
[GYRE 7.2.1](https://gyre.readthedocs.io/en/v7.2.1/).

Os ficheiros Fortran e de compilação seguem o modelo padrão MESA e o
exemplo distribuído pela cadeira. O MESA é distribuído sob a sua
[licença](LICENSE-MESA).
