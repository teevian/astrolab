# Registo de desenvolvimento — Astrolab

Gerado a partir de `meta/research_log.jsonl`. Corrigir ou acrescentar informação através de uma nova entrada; não editar este ficheiro diretamente.

Após a reorganização de 6 de dezembro de 2026, os novos caminhos são relativos à raiz de Astrolab. Os caminhos históricos mantêm os nomes originais; consultar o mapa de diretórios em `meta/README.md`.

As entradas retrospetivas reconstituem trabalhos anteriores a partir dos ficheiros disponíveis. A data de registo não é uma data de execução.

## AST-20261129T181643-51e762 — Instalação inicial de MESA e ferramentas

**Registo:** 2026-11-29T18:16:43+00:00 · **Tipo:** software · **Estado:** retrospective

**Motivo:** Estabelecer o ambiente exigido pelo guião da disciplina.

**Método e parâmetros:** MESA 24.08.1; SDK ARM 26.6.1; GNU Fortran 15.2.0; XQuartz 2.8.6; ambiente Python local; quatro threads.

**Resultado e limitações:** Os registos existentes confirmam a compilação do MESA e dois testes de 20 modelos. A primeira sessão teve downloads bloqueados; as dependências foram depois instaladas pelo utilizador. A abertura das janelas XQuartz não foi verificada.

**Impacto no artigo:** O ambiente MESA 24.08.1 foi instalado e testado com dois exemplos de 20 modelos. A execução sem janelas foi confirmada; a interface gráfica permaneceu por verificar.

**Ficheiros no momento do registo:**

- `scripts/setup-mesa.sh` — SHA-256 `f253d0c8d12bdc86e30a41a21e0fb6b2f3ceb3de62b90179dfeb5e30d07e6e53`

- `mesa-env.sh` — SHA-256 `25fcda52276f9b4969536c2d8c39b3823576056f88b35771c91c2eda4148026e`

- `logs/setup-verification.log` — SHA-256 `40ba67cbed99d3a958eff2efa797ce8ea535e19903f8e11d9766aa00028a19e7`

- `logs/mesa-install.log` — SHA-256 `cda511e94aae42ddbf433e0cbf5bc2deb4be03934f6e6474ab31be5d3564b4f7`

## AST-20261129T181643-f86edc — Correção do executável autónomo do GYRE

**Registo:** 2026-11-29T18:16:43+00:00 · **Tipo:** software · **Estado:** retrospective

**Motivo:** O setup terminava com código 1 apesar de os testes MESA terem passado.

**Método e parâmetros:** Compilação explícita dos frontends GYRE 7.2.1; reutilização das dependências Python existentes sem acesso à rede.

**Resultado e limitações:** O executável antes ausente foi criado; o setup terminou com código 0. O teste GYRE do modelo curto produziu 146 modos. Reconstituição a partir dos registos existentes, sem nova execução nesta entrada.

**Impacto no artigo:** A instalação inicial compilava a interface GYRE usada pelo MESA, mas não o programa autónomo. Esse passo foi acrescentado e o percurso de instalação terminou sem erros.

**Ficheiros no momento do registo:**

- `logs/gyre-install.log` — SHA-256 `7ace30b2eb4db907345ae2b0743d2cfc8deeb7fc02c90bfc1cb3c14b90b5038e`

- `logs/setup-verification.log` — SHA-256 `40ba67cbed99d3a958eff2efa797ce8ea535e19903f8e11d9766aa00028a19e7`

- `scripts/setup-mesa.sh` — SHA-256 `f253d0c8d12bdc86e30a41a21e0fb6b2f3ceb3de62b90179dfeb5e30d07e6e53`

## AST-20261129T181643-f95d63 — Modelo solar inicial GS98 e frequências adiabáticas

**Registo:** 2026-11-29T18:16:43+00:00 · **Tipo:** execution · **Estado:** retrospective

**Motivo:** Obter uma referência funcional para o estudo da estrutura e das oscilações.

**Método e parâmetros:** Massa 1 Msun; Y0=0.28; Z0=0.02; alpha_MLT=1.91; idade 4.57 Gyr; difusão microscópica desativada. GYRE: graus 0 a 3; COLLOC_GL6; fronteira JCD; pesquisa 50 a 8000 microHz.

**Resultado e limitações:** 215 modelos e 779 zonas finais; L/Lsun=1.004877; R/Rsun=1.014971; Teff=5736.25 K. Foram calculados 233 modos. Não houve calibração solar nem teste de convergência.

**Impacto no artigo:** O primeiro modelo GS98 atingiu 4.57 Gyr e forneceu 233 frequências adiabáticas. Os parâmetros iniciais foram escolhas de partida; estes resultados não selecionam uma composição solar.

**Ficheiros no momento do registo:**

- `report/data/inlist_project_GS98` — SHA-256 `da68b0ddd92f42cfc446287b4703983d831d932a901a1eac0edb7d81567d36e6`

- `report/data/gyre.in` — SHA-256 `63fc1448fbeaa60846b2c7069a3ae8000c30c6ddf530f9a2fa834f7bd4b6bc03`

- `report/data/model_validation.json` — SHA-256 `b8b2b03417697a6b06ebd7ed46edd65064614267d6b9aab8e386785fa5bb6eca`

- `report/data/gyre_validation.json` — SHA-256 `e0c4a0eb2821b9e448dc6f6ac7b87f1259f69d418993b8944ea079d98fa21b13`

- `work/solar/LOGS/history.data` — SHA-256 `9f17de211cb42d1c257b0f907d38364510c8ec843048b15a3fe9e4ced1bd66f0`

- `work/solar/solar.profile` — SHA-256 `0c45db55a74f379a3a9f3ee90817c173faab43f5fcd452959e20bae7418d394c`

- `work/solar/freqs_summary.txt` — SHA-256 `5f76c6b3aeda8899a806ebd04ea7cff79a75c1f297cbf26fe10e87f8001c4b02`

## AST-20261129T181643-cd8bcc — Base bibliográfica e dados de referência disponíveis

**Registo:** 2026-11-29T18:16:43+00:00 · **Tipo:** bibliography · **Estado:** retrospective

**Motivo:** Fundamentar os métodos e as comparações com fontes identificáveis.

**Método e parâmetros:** Base local baseres/sun: artigos, BibTeX e dados documentados de Basu, B16, GOLF, BiSON, Model S e TCL93.

**Resultado e limitações:** A base disponível contém 41 entradas bibliográficas. A presente entrada documenta a base encontrada no projeto; não reconstitui individualmente a data de cada aquisição nem acrescenta verificações de origem.

**Impacto no artigo:** Foi adotada a base bibliográfica local de heliossismologia e a respetiva documentação de dados. Os resultados publicados são distinguidos dos cálculos próprios.

**Ficheiros no momento do registo:**

- `baseres/sun/README.md` — SHA-256 `f6f53bbc464ffd52aef374f18cec9bb33ed5bb3350b392ac50319a99c3b5e54c`

- `baseres/sun/referencias.bib` — SHA-256 `403bed1992fa80f5da54caab5a72bd2c64df3c698145fcb5ebe1d48bd263201a`

- `baseres/sun/dados/README.md` — SHA-256 `cb82bd9e68effe649a19af94edb89efd71b734ce41347519e3ee19cd9808a11e`

## AST-20261129T181643-a5fe55 — Primeiros diagnósticos estruturais e sísmicos

**Registo:** 2026-11-29T18:16:43+00:00 · **Tipo:** analysis · **Estado:** retrospective

**Motivo:** Avaliar o modelo existente sem apresentar análises observacionais ainda não executadas.

**Método e parâmetros:** PCHIP sem extrapolação em r/R_fot; resíduo (c_inversão-c_modelo)/c_modelo; pares p consecutivos entre 2000 e 3500 microHz; médias sem pesos.

**Resultado e limitações:** 37 raios de Basu; RMS relativo=0.7384908%; máximo absoluto=1.4002616%; média radial Delta_nu=132.392578 microHz em 10 pares. As dispersões entre pares não são erros observacionais. Não foram ajustadas frequências GOLF.

**Impacto no artigo:** O confronto com Basu forneceu um RMS relativo de 0.74%; a separação grande radial média foi 132.39 microHz. São diagnósticos preliminares do modelo não calibrado e sem difusão.

**Ficheiros no momento do registo:**

- `report/generate_results.py` — SHA-256 `6ef20f9c726c1c3214aa9d54557592c3a5635abc22e1cc61f211ec5de316d02d`

- `report/data/summary.json` — SHA-256 `e6257887f687a418d29795924411dc84fe3d4e375084639d2286936671706668`

- `report/data/source_hashes.json` — SHA-256 `b9918a8a4cf856cdbc246de0372abe554d87d6d2f11757ec59b1b0ee878408e7`

- `report/data/sound_speed_comparison.csv` — SHA-256 `a40797c34406757387eabbf85d008ef40f39024bcc3a304db92c22651518bd3d`

- `report/data/large_separations.csv` — SHA-256 `6cf88c36fd73961f73eb541a0c2d682fc25c75135c377d1c96c9b5486c7b43be`

## AST-20261129T181643-7b92d8 — Primeiro draft científico em LaTeX

**Registo:** 2026-11-29T18:16:43+00:00 · **Tipo:** editorial · **Estado:** retrospective

**Motivo:** Construir o relatório como um argumento dedutivo com fontes e resultados rastreáveis.

**Método e parâmetros:** Teoria, modelação, método observacional, resultados preliminares, discussão e proveniência; 15 referências citadas e três figuras. A comparação AGSS09, as calibrações, a convergência e os ajustes GOLF foram marcados como pendentes.

**Resultado e limitações:** Fontes e figuras foram verificadas estaticamente; não foi possível compilar o PDF por indisponibilidade do motor TeX e do compilador integrado. A entrada documenta o conteúdo do draft anterior; os hashes refletem os ficheiros no momento deste registo.

**Impacto no artigo:** O primeiro draft integrou os resultados disponíveis e definiu as análises ainda necessárias. O texto separou resultados próprios, referências publicadas e métodos por executar.

**Ficheiros no momento do registo:**

- `report/README.md` — SHA-256 `3fcf2d14d7bfdde2f87c862adeea13df2febccf68e29dfbebc66fc7f8f6e91c7`

- `report/references.bib` — SHA-256 `c370bd6498c0d1c9f704bea247d5fe54c73d79f9da712a892a4229146e084c7f`

- `report/data/summary.json` — SHA-256 `e6257887f687a418d29795924411dc84fe3d4e375084639d2286936671706668`

## AST-20261129T181803-b6a5ad — Regeneração dos diagnósticos do relatório

**Registo:** 2026-11-29T18:18:03+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Manter os números, tabelas e figuras do artigo ligados às saídas efetivas.

**Método e parâmetros:** PCHIP sem extrapolação; coordenada r/R_fot; resíduo (c_inversão-c_modelo)/c_modelo; pares p consecutivos, com ambas as frequências entre 2000 e 3500 microHz.

**Resultado e limitações:** {"age_years": 4570000000.0, "L_Lsun": 1.004877124271324, "R_Rsun": 1.0149706291983547, "Teff_K": 5736.250160738632, "X_c": 0.3450289564300428, "Y_surface": 0.28, "Y_c": 0.6344706328806544, "model_count": 215, "radial_zones": 779, "gyre_modes": 233, "large_separations": {"0": {"count": 10, "mean_microHz": 132.3925780392605, "std_microHz": 0.9592907877569347}, "1": {"count": 10, "mean_microHz": 132.59630178993922, "std_microHz": 0.9709797154485652}, "2": {"count": 11, "mean_microHz": 132.82726938050482, "std_microHz": 0.9956400095981957}, "3": {"count": 10, "mean_microHz": 133.0158561626958, "std_microHz": 0.968014335491888}}, "basu_comparison": {"point_count": 37, "radial_range": [0.061949, 0.95661], "rms_relative_unweighted": 0.007384907995396346, "max_absolute_relative": 0.014002615913510904}}

**Impacto no artigo:** Diagnósticos regenerados: 37 raios sísmicos; RMS relativo não ponderado de 0.738491%; separação grande radial média de 132.393 microHz. Não são novos modelos evolutivos nem ajustes aos dados GOLF.

**Ficheiros no momento do registo:**

- `report/generate_results.py` — SHA-256 `6ef20f9c726c1c3214aa9d54557592c3a5635abc22e1cc61f211ec5de316d02d`

- `report/data/summary.json` — SHA-256 `e6257887f687a418d29795924411dc84fe3d4e375084639d2286936671706668`

- `report/data/source_hashes.json` — SHA-256 `b9918a8a4cf856cdbc246de0372abe554d87d6d2f11757ec59b1b0ee878408e7`

- `report/data/sound_speed_comparison.csv` — SHA-256 `a40797c34406757387eabbf85d008ef40f39024bcc3a304db92c22651518bd3d`

- `report/data/large_separations.csv` — SHA-256 `6cf88c36fd73961f73eb541a0c2d682fc25c75135c377d1c96c9b5486c7b43be`

## AST-20261129T181838-a3ae71 — Histórico rastreável e artigo em duas colunas

**Registo:** 2026-11-29T18:18:38+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Pedido do autor: conservar alterações e análises para a redação final e adotar apresentação de artigo científico.

**Método e parâmetros:** Registo JSONL por acrescento, vistas Markdown e LaTeX, hashes, entradas retrospetivas identificadas, instruções persistentes AGENTS.md; registo automático de execuções MESA/GYRE, diagnósticos e mudanças da bibliografia. Corpo de 10 pt em duas colunas, título e resumo a toda a largura, floats largos e equações repartidas.

**Resultado e limitações:** Testes de preservação do histórico, hashes, escapes LaTeX e caminhos de sucesso/falha passaram. A regeneração real dos diagnósticos foi registada e manteve todos os números. Fontes LaTeX verificadas estaticamente; compilação PDF e inspeção das páginas continuam indisponíveis nesta sessão.

**Impacto no artigo:** Foi estabelecido um histórico de decisões, métodos e análises ligado aos ficheiros de origem. O artigo passou a duas colunas, com título e resumo a toda a largura e um apêndice gerado do histórico. A alteração é editorial: os resultados científicos mantiveram-se.

**Ficheiros no momento do registo:**

- `AGENTS.md` — SHA-256 `911c5018489e6a1c503bf8dafc6c7bf8b314ee726ce2d401d7099a271fef310b`

- `scripts/project_log.py` — SHA-256 `d5025ac592febfa5aec130bc10f8eff103fb3f0e7ca01f210b1f74bb57833a00`

- `scripts/mesa.py` — SHA-256 `1653b8e28b592a472998db837c317bb0fa90636ba4381fdc4e293499594d4d5e`

- `RESEARCH_LOG.md` — SHA-256 `7b34bb0682bd53adb50063477ef56db1d586dd3084d36c896d0b5cead2fccf3e`

- `report/main.tex` — SHA-256 `3c285e3a27ab8a4e9cc982a7be42d072b0e78c7b7bd39146d51ba3ec5c923f02`

- `report/sections/02_physics.tex` — SHA-256 `225d8c28054760146fa6071a17f8c4794afd5fa7ff17997864f520333a7c387b`

- `report/sections/03_modelling.tex` — SHA-256 `70b1e20d7a8eb433cae34052a6d9cc3ef9242bd1d75ce171557e3313bb1c4afd`

- `report/sections/04_observations.tex` — SHA-256 `271caf10dd7a84a53f8a2ed2a401cc53ee8417efd051bb006a1a9d10808fe9e0`

- `report/sections/05_results.tex` — SHA-256 `814438e49219abad42c5f0cf875558b6d1cfffdc40a94ec82496c0afb80fac03`

- `report/sections/08_research_log.tex` — SHA-256 `4fd15506a9002a0192bb02e91e828eac4d4a07886efd708164e40971cde384b3`

- `report/generate_results.py` — SHA-256 `6ef20f9c726c1c3214aa9d54557592c3a5635abc22e1cc61f211ec5de316d02d`

- `report/sync_bibliography.py` — SHA-256 `1a06219c38d1040522131f526b9decb61a7b6cc7ba176e7ea438c91bf46cf9d7`

- `report/build.sh` — SHA-256 `7abc117ae730114e762478fb4bfa0c4f3ea7f0953ed3f4fb7de3b76c89f38a8a`

- `report/README.md` — SHA-256 `a38c6160966c8157668bade72ebb2065e90f01bed037b2781c4b684047b15488`

## AST-20261129T184750-55e1b3 — Plano de investigação em três fases (GUIDE.md)

**Registo:** 2026-11-29T18:47:50+00:00 · **Tipo:** method · **Estado:** planned

**Motivo:** Organizar todos os requisitos do guião e extensões quantitativas e de fronteira sustentadas pela literatura.

**Método e parâmetros:** Mapeamento das secções 1–3 do guião oficial; auditoria do estado MESA/GYRE, GOLF e base bibliográfica; fases com tarefas, critérios de aceitação, testes de hipóteses, validação e plano editorial.

**Resultado e limitações:** Guia criado no root; investigação principal proposta sobre identificabilidade composição–opacidade, alternativa de resolução inversa. Nenhuma análise nova foi executada; viabilidade dos métodos avançados depende de pilotos, dados e convergência.

**Impacto no artigo:** O plano orienta as futuras secções científicas, os testes de hipóteses e a seleção de figuras; a contribuição original só entrará como resultado após execução e validação.

**Ficheiros no momento do registo:**

- `GUIDE.md` — SHA-256 `601803da836f2edb871a015ab2855dc9eea71d7cbc661d5ac97f9a6b4d37c600`

- `student_project-package_26-27/Astrophysics_Laboratory_Project_Guide_2026-2027.pdf` — SHA-256 `145020e9f441ae7e0fa5588d390d7655ee7f73f20f20330d48619c54756d50f3`

- `baseres/sun/referencias.bib` — SHA-256 `403bed1992fa80f5da54caab5a72bd2c64df3c698145fcb5ebe1d48bd263201a`

- `baseres/sun/dados/README.md` — SHA-256 `cb82bd9e68effe649a19af94edb89efd71b734ce41347519e3ee19cd9808a11e`

- `report/data/summary.json` — SHA-256 `e6257887f687a418d29795924411dc84fe3d4e375084639d2286936671706668`

## AST-20261129T185457-d1c3df — Manual pessoal de estudo e defesa da Fase I

**Registo:** 2026-11-29T18:54:57+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Explicar a física, métodos e decisões de implementação antes da execução, para preparar a defesa oral.

**Método e parâmetros:** Manual independente do artigo, organizado pelos passos I.01–I.37, com derivações de estrutura, oscilações, PSD, verosimilhança e propagação de covariâncias, exemplos identificados como ilustrativos e questões de treino.

**Resultado e limitações:** MANUAL_FASE_I.md criado; não foram executadas novas simulações nem extraídas frequências GOLF.

**Impacto no artigo:** Documento de estudo; não constitui novo resultado científico nem texto a integrar diretamente no artigo.

**Ficheiros no momento do registo:**

- `MANUAL_FASE_I.md` — SHA-256 `accca66b5593fd958b80092779428f8201c1b67a07d4ff255c34a846dbd9f210`

- `GUIDE.md` — SHA-256 `601803da836f2edb871a015ab2855dc9eea71d7cbc661d5ac97f9a6b4d37c600`

- `report/data/summary.json` — SHA-256 `e6257887f687a418d29795924411dc84fe3d4e375084639d2286936671706668`

## AST-20261129T190140-e5076a — Edição PDF e fonte LaTeX do manual de Fase I

**Registo:** 2026-11-29T19:01:40+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Pedido de formato de leitura PDF, com fonte LaTeX e equações compostas, independente do relatório.

**Método e parâmetros:** Conversão mecânica para fonte LaTeX autónoma; geração alternativa de PDF de leitura com composição MathText, índice, paginação, tabelas e 28 equações de destaque.

**Resultado e limitações:** PDF de leitura de 22 páginas gerado e inspecionado com PDFKit; fonte LaTeX verificada estaticamente. Compilador integrado indisponível e nenhum motor TeX local; PDF não é produto de compilação LaTeX. Nenhum resultado científico alterado.

**Impacto no artigo:** Documento pessoal separado do artigo científico; apenas alteração editorial de material de estudo.

**Ficheiros no momento do registo:**

- `MANUAL_FASE_I.md` — SHA-256 `accca66b5593fd958b80092779428f8201c1b67a07d4ff255c34a846dbd9f210`

- `manual_fase_I/main.tex` — SHA-256 `cfa778da913177c70c70ed3f1a329f5cf7f9f7a052c5edfe4d32df772ee2ebaf`

- `manual_fase_I/convert_manual.py` — SHA-256 `331a30681d377a8b2b2f92639557456418438320f0a72ce7a04517c1cc466b5b`

- `manual_fase_I/render_reading_pdf.py` — SHA-256 `148a2b13e3a2d9bfac2246671e7b1c61eb5a42d1826a6532268cd8946fb0b595`

- `manual_fase_I/Manual_Fase_I_leitura.pdf` — SHA-256 `512a20dd9549a5ad8879c6f89afda74649ba1899af183685877f1eaf355ba3bf`

## AST-20261129T194631-79a98e — Implementações MESA e GYRE de referência

**Registo:** 2026-11-29T19:46:31+00:00 · **Tipo:** bibliography · **Estado:** completed

**Motivo:** Documentar precedentes reproduzíveis para estrutura e sismologia.

**Método e parâmetros:** Seleção de trabalhos A&A, depósitos Zenodo e dois testes oficiais da versão instalada, conferidos por comparação recursiva.

**Resultado e limitações:** Índice em refs, dois casos completos e seis ligações locais a artigos. Sem execução dos testes.

**Impacto no artigo:** Fundamenta futuras escolhas de calibração e comparação modal.

**Ficheiros no momento do registo:**

- `refs/README.md` — SHA-256 `47e19be51f042a1b589ef343758cace8bb2cfb0f00f3ebf8840c156f3bd30373`

- `refs/mesa-24.08.1/simplex_solar_calibration/inlist_simplex_search_controls_solar` — SHA-256 `013ea629d6d9deebc9f06500f9924570755d6e21c60a5a22db1a1c7be6e7c8bf`

- `refs/mesa-24.08.1/gyre_in_mesa_ms/gyre.in` — SHA-256 `963b2979794286098caf0707367f34a2639aeb3d075ec5e628c5835a5b8d9a7a`

## AST-20261129T211909-0ede0e — Atualização da bibliografia citada

**Registo:** 2026-11-29T21:19:09+00:00 · **Tipo:** bibliography · **Estado:** completed

**Motivo:** Manter a bibliografia do artigo coerente com a base partilhada e as citações.

**Método e parâmetros:** Seleção das chaves citadas e normalização de entidades HTML e traços Unicode.

**Resultado e limitações:** 30 referências: Appourchaux1998, Asplund2009, Badnell2005, Ball2014, Basu2009, BasuAntia2008, Broomhall2009, Choi2016, ChristensenDalsgaard2002, ChristensenDalsgaard2021, Ferguson2005, Garcia2005, Grevesse1998, Jermyn2023, JimenezReyes2008, Lazrek1997, Metcalfe2023, Paxton2011, Paxton2013, Paxton2015, Paxton2018, Paxton2019, Prsa2016, Roxburgh2003, Roxburgh2013, Serenelli2009, Tassoul1980, Townsend2013, Townsend2018, Vinyoles2017

**Impacto no artigo:** A bibliografia citada foi sincronizada com a base do projeto (30 entradas).

**Ficheiros no momento do registo:**

- `baseres/sun/referencias.bib` — SHA-256 `5dcc0763cd2bc4e842620c11088343e1d41e648f19dbf43612ff42e064d85b36`

- `report/references.bib` — SHA-256 `ab1296c25ac80a5433a087a086708203006eb198f3f2b276f0df9fbc2a685a55`

## AST-20261129T212304-77daeb — Revisão da abertura científica do artigo (objetivo de duas páginas)

**Registo:** 2026-11-29T21:23:04+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Redigir uma fundamentação física e metodológica concisa, dedutiva e sustentada nas fontes primárias, com título e resumo a toda a largura.

**Método e parâmetros:** Unificação de problema, estrutura/composição, evolução MESA e oscilações GYRE numa secção com três subsecções; equações de conservação, composição e opacidade, calibração ponderada proposta, valores próprios e separações acústicas; identificação da banda GOLF e do critério de escolha do modelo; tabelas de configuração e B16 transferidas para o apêndice. Bibliografia sincronizada com os seis artigos MESA, artigos GYRE, fontes de opacidade, calibração MIST, AMP e constantes IAU.

**Resultado e limitações:** Abertura de duas colunas condensada e resumo atualizado com os resultados GS98 efetivamente disponíveis. Verificação estática de grupos, ambientes, referências cruzadas, citações e includes concluída. Nenhuma simulação ou inferência nova foi executada. A compilação local falhou por ausência de motor TeX e o compilador integrado devolveu erro; o limite real de duas páginas permanece por verificar. Incluído aviso na fonte caso a abertura exceda duas páginas após compilação.

**Impacto no artigo:** A secção inicial estabelece o problema físico e explicita a distinção entre o contraste inicial e a calibração proposta; as escolhas de microfísica e os diagnósticos são fundamentados por referências primárias, sem antecipar resultados AGSS09 ou GOLF.

**Ficheiros no momento do registo:**

- `report/main.tex` — SHA-256 `e3e5a0e208c80d4943951981ffe1256adb25853d6d2fbd625056b44b35ff38cf`

- `report/sections/01_problem.tex` — SHA-256 `4e98b9d2fe51a5a8bb6959ad0588c1240567c7896032b35dc093c940e3475097`

- `report/sections/02_physics.tex` — SHA-256 `ab0d8d716e9f98e700fbe1138ca0885d8c7cab7a026f426347cdacd7155963ea`

- `report/sections/03_modelling.tex` — SHA-256 `32d4f618d6f673fcfb2e755ca74435c28b11e0faed178ac154f752d9f0977676`

- `report/sections/07_reproducibility.tex` — SHA-256 `1ae29db22ffa4b7ef2b53f653cc10cc0bcbe76214f29d1db4831c244c75d5d77`

- `report/README.md` — SHA-256 `e28208c7831bc046cc52de45b9dc45a4625eaf190982820875667f97a43614b0`

- `baseres/sun/referencias.bib` — SHA-256 `5dcc0763cd2bc4e842620c11088343e1d41e648f19dbf43612ff42e064d85b36`

- `baseres/sun/README.md` — SHA-256 `23355cae73dbd42fe78546e827ed9299092a97fe26bccd45aa2f74a6b0b913ad`

- `report/references.bib` — SHA-256 `ab1296c25ac80a5433a087a086708203006eb198f3f2b276f0df9fbc2a685a55`

- `report/data/summary.json` — SHA-256 `e6257887f687a418d29795924411dc84fe3d4e375084639d2286936671706668`

- `report/data/inlist_project_GS98` — SHA-256 `da68b0ddd92f42cfc446287b4703983d831d932a901a1eac0edb7d81567d36e6`

- `report/data/gyre.in` — SHA-256 `63fc1448fbeaa60846b2c7069a3ae8000c30c6ddf530f9a2fa834f7bd4b6bc03`

- `.local/mesa-24.08.1/CITATIONS.bib` — SHA-256 `2ca405c98c8331a144cd9020606f5ae61b6fe39777d5310a41d4269020f44fa4`

- `.local/mesa-24.08.1/docs/source/using_mesa/tools.bib` — SHA-256 `b605333050bcd59679512d041a5dd8b026d765f7124c635d1cced26611b33e20`

## AST-20261202T095800-cebfa6 — Diagnóstico inicial das quatro séries GOLF

**Registo:** 2026-12-02T09:58:00+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Fundamentar a seleção da série e a metodologia observacional do artigo.

**Método e parâmetros:** Leitura ASCII em ordem original; média removida; PSD unilateral com Parseval; potência integrada nas bandas [0,200), [2000,3500), [8000,10000) µHz; teste de sensibilidade excluindo zeros coincidentes de C1 sem alterar a grelha.

**Resultado e limitações:** 790560 amostras finitas em cada série; 109 zeros coincidentes em C1; escolha exploratória C1–PM2 pelo menor D. Não há ajuste de frequências nem identificação confirmada de lacunas ou unidade absoluta da velocidade.

**Impacto no artigo:** A calibração 2 tem maior contribuição de potência lenta; C1–PM2 é a série provisória para inferência, a validar quanto à robustez do ajuste às calibrações. Os perfis espectrais e a tabela são resultados próprios do diagnóstico.

**Ficheiros no momento do registo:**

- `student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `student_project-package_26-27/DataSeries/readme_data_golf.txt` — SHA-256 `058a064bbb988c9a584e9160237cb83d8d5b9267141796e914660dd0f8d9aa7d`

- `report/generate_golf_diagnostics.py` — SHA-256 `0f609edf33d1255ebf73921af5b6140ff16be0a1bbb917bf1ff9be9c70fe28fa`

- `report/data/golf_diagnostics.json` — SHA-256 `28f5ead01566c28d44418de007331779b3e65f12a177343b462004168aae7828`

- `report/data/golf_diagnostics.csv` — SHA-256 `30466c2248d53edc4f57dcc1eb0d0a15c8dbb41da45bed74d1bbbcf2fafd87f6`

- `report/generated/golf_table.tex` — SHA-256 `835205ecd8591363dee1e25e64a1328d5deeed7825ba38d30625665153b42329`

- `report/figures/golf_diagnostics.pdf` — SHA-256 `34766b94298abbdcc6252d2c161b88997c5e05dffe0019924c98e579178202c4`

## AST-20261202T095815-4440c9 — Diagnóstico inicial das quatro séries GOLF

**Registo:** 2026-12-02T09:58:15+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Fundamentar a seleção da série e a metodologia observacional do artigo.

**Método e parâmetros:** Leitura ASCII em ordem original; média removida; PSD unilateral com Parseval; potência integrada nas bandas [0,200), [2000,3500), [8000,10000) µHz; teste de sensibilidade excluindo zeros coincidentes de C1 sem alterar a grelha.

**Resultado e limitações:** 790560 amostras finitas em cada série; 109 zeros coincidentes em C1; escolha exploratória C1–PM2 pelo menor D. Não há ajuste de frequências nem identificação confirmada de lacunas ou unidade absoluta da velocidade.

**Impacto no artigo:** A calibração 2 tem maior contribuição de potência lenta; C1–PM2 é a série provisória para inferência, a validar quanto à robustez do ajuste às calibrações. Os perfis espectrais e a tabela são resultados próprios do diagnóstico.

**Ficheiros no momento do registo:**

- `student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `student_project-package_26-27/DataSeries/readme_data_golf.txt` — SHA-256 `058a064bbb988c9a584e9160237cb83d8d5b9267141796e914660dd0f8d9aa7d`

- `report/generate_golf_diagnostics.py` — SHA-256 `8ff5a81cb0c7e83d8ac497761da51270aa60bb62de1ee3c34118f547c9c5f825`

- `report/data/golf_diagnostics.json` — SHA-256 `b73846ec9d736a1d7aeb756db35b4a9d0080b689bf1306dbbf340caff317eded`

- `report/data/golf_diagnostics.csv` — SHA-256 `8fa6a77dde0b33f2f5e1128c6e3012e07a6d5b7826cb24d38033f66c6d7672c7`

- `report/generated/golf_table.tex` — SHA-256 `835205ecd8591363dee1e25e64a1328d5deeed7825ba38d30625665153b42329`

- `report/figures/golf_diagnostics.pdf` — SHA-256 `b514442b7f886207963ce489f4c75e8c29ecc13149e7db5aadd21d03ef0fd997`

## AST-20261202T095838-fe3488 — Diagnóstico inicial das quatro séries GOLF

**Registo:** 2026-12-02T09:58:38+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Fundamentar a seleção da série e a metodologia observacional do artigo.

**Método e parâmetros:** Leitura ASCII em ordem original; média removida; PSD unilateral com Parseval; potência integrada nas bandas [0,200), [2000,3500), [8000,10000) µHz; teste de sensibilidade excluindo zeros coincidentes de C1 sem alterar a grelha.

**Resultado e limitações:** 790560 amostras finitas em cada série; 109 zeros coincidentes em C1; escolha exploratória C1–PM2 pelo menor D. Não há ajuste de frequências nem identificação confirmada de lacunas ou unidade absoluta da velocidade.

**Impacto no artigo:** A calibração 2 tem maior contribuição de potência lenta; C1–PM2 é a série provisória para inferência, a validar quanto à robustez do ajuste às calibrações. Os perfis espectrais e a tabela são resultados próprios do diagnóstico.

**Ficheiros no momento do registo:**

- `student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `student_project-package_26-27/DataSeries/readme_data_golf.txt` — SHA-256 `058a064bbb988c9a584e9160237cb83d8d5b9267141796e914660dd0f8d9aa7d`

- `report/generate_golf_diagnostics.py` — SHA-256 `cf08ff2ec1a8261f599187e113c607294d478d56e5f5fc3d929cdb4173f025cb`

- `report/data/golf_diagnostics.json` — SHA-256 `b73846ec9d736a1d7aeb756db35b4a9d0080b689bf1306dbbf340caff317eded`

- `report/data/golf_diagnostics.csv` — SHA-256 `8fa6a77dde0b33f2f5e1128c6e3012e07a6d5b7826cb24d38033f66c6d7672c7`

- `report/generated/golf_table.tex` — SHA-256 `835205ecd8591363dee1e25e64a1328d5deeed7825ba38d30625665153b42329`

- `report/figures/golf_diagnostics.pdf` — SHA-256 `8ab72341391409508aa392addbb6605eb6d1039659ab449312427f55e4f978f4`

## AST-20261202T100136-98bba4 — Diagnóstico inicial das quatro séries GOLF

**Registo:** 2026-12-02T10:01:36+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Fundamentar a seleção da série e a metodologia observacional do artigo.

**Método e parâmetros:** Leitura ASCII em ordem original; média removida; PSD unilateral com Parseval; potência integrada nas bandas [0,200), [2000,3500), [8000,10000) µHz; teste de sensibilidade excluindo zeros coincidentes de C1 sem alterar a grelha.

**Resultado e limitações:** 790560 amostras finitas em cada série; 109 zeros coincidentes em C1; escolha exploratória C1–PM2 pelo menor D. Não há ajuste de frequências nem identificação confirmada de lacunas ou unidade absoluta da velocidade.

**Impacto no artigo:** A calibração 2 tem maior contribuição de potência lenta; C1–PM2 é a série provisória para inferência, a validar quanto à robustez do ajuste às calibrações. Os perfis espectrais e a tabela são resultados próprios do diagnóstico.

**Ficheiros no momento do registo:**

- `student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `student_project-package_26-27/DataSeries/readme_data_golf.txt` — SHA-256 `058a064bbb988c9a584e9160237cb83d8d5b9267141796e914660dd0f8d9aa7d`

- `report/generate_golf_diagnostics.py` — SHA-256 `228a57f1380c6c9a72b452e4f886fabfc063a2986db0fcbfb37887d79271790e`

- `report/data/golf_diagnostics.json` — SHA-256 `b73846ec9d736a1d7aeb756db35b4a9d0080b689bf1306dbbf340caff317eded`

- `report/data/golf_diagnostics.csv` — SHA-256 `8fa6a77dde0b33f2f5e1128c6e3012e07a6d5b7826cb24d38033f66c6d7672c7`

- `report/generated/golf_table.tex` — SHA-256 `a78d091ed8fddfbe0c1b17a35882a9c04a34cb70b19acfa4bbaf4880403b4213`

- `report/figures/golf_diagnostics.pdf` — SHA-256 `d2c7e1123a1670f2ab23ab9defaf9e323539f32ec5632e220e5a485b192a39e3`

## AST-20261202T100136-f6c3be — Atualização da bibliografia citada

**Registo:** 2026-12-02T10:01:36+00:00 · **Tipo:** bibliography · **Estado:** completed

**Motivo:** Manter a bibliografia do artigo coerente com a base partilhada e as citações.

**Método e parâmetros:** Seleção das chaves citadas e normalização de entidades HTML e traços Unicode.

**Resultado e limitações:** 33 referências: Appourchaux1998, Asplund2009, Badnell2005, Ball2014, Basu2009, BasuAntia2008, Breton2022, Broomhall2009, Choi2016, ChristensenDalsgaard2002, ChristensenDalsgaard2021, Ferguson2005, Gabriel1997, Garcia2005, Grevesse1998, Jermyn2023, JimenezReyes2008, Lazrek1997, Metcalfe2023, Paxton2011, Paxton2013, Paxton2015, Paxton2018, Paxton2019, Prsa2016, Roxburgh2003, Roxburgh2013, Salabert2011, Serenelli2009, Tassoul1980, Townsend2013, Townsend2018, Vinyoles2017

**Impacto no artigo:** A bibliografia citada foi sincronizada com a base do projeto (33 entradas).

**Ficheiros no momento do registo:**

- `baseres/sun/referencias.bib` — SHA-256 `a9d0e6d68ab6608bca227d0add9a02347a88e8a4f0dc97f59706a910d73c8016`

- `report/references.bib` — SHA-256 `8873d6aca60a8b42f34258973693ae926c91a30c1b33246cbc80a62fbff2b8d9`

## AST-20261202T100217-4ce53a — Secção observacional GOLF e metodologia de inferência

**Registo:** 2026-12-02T10:02:17+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Prosseguir a redação científica após a fundamentação MESA/GYRE, com uma seleção sustentada por dados efetivos.

**Método e parâmetros:** Diagnóstico das quatro séries, PSD unilateral e comparação por bandas; dedução lorentziana a partir do oscilador amortecido, verosimilhança exponencial, multipletos, identificação e covariância. Acrescentadas as referências Gabriel, Salabert e Breton; atualizado o resumo, discussão e proveniência. O primeiro cálculo do diagnóstico emitiu avisos de matmul na norma de pesos; substituiu-se o produto interno por soma explícita dos quadrados e reexecutou-se com RuntimeWarning como erro, mantendo os valores.

**Resultado e limitações:** 790560 amostras finitas por série, 109 zeros comuns de C1, Parseval relativo inferior a 1e-12 e D de 0,182/0,176/11,117/14,948. Seleção provisória C1–PM2 independente da proximidade a frequências teóricas. Figura inspecionada e fontes verificadas estaticamente; motor TeX ausente e compilador integrado indisponível. Ajustes modais ainda por realizar.

**Impacto no artigo:** Secção 2 inclui resultados reais da comparação das calibrações e explicita a metodologia para o futuro catálogo, sem antecipar frequências nem conclusões sobre composição. As incertezas e a robustez da seleção aos ajustes ainda são questões abertas.

**Ficheiros no momento do registo:**

- `report/main.tex` — SHA-256 `2975b56a323db211ac42a619655080de84a66376b20d984650ea1a83196e289c`

- `report/sections/04_observations.tex` — SHA-256 `594b502c48467a846f87050e2f7bee310be17a3d3870344d0abf38107bceb35e`

- `report/sections/06_discussion.tex` — SHA-256 `705417d0ed8d8749511cb01719fea2c2d43d6c3c190ffa4414f24d8706774869`

- `report/sections/07_reproducibility.tex` — SHA-256 `051c45207c8610bceeeb379e3e3e7df778a4f24b4fdca28438e5190edbc480c7`

- `report/README.md` — SHA-256 `2804aeba3bf97b745fd83a6956feeaaae3576821e7fed698837c87d9c0e9abc6`

- `report/generate_golf_diagnostics.py` — SHA-256 `228a57f1380c6c9a72b452e4f886fabfc063a2986db0fcbfb37887d79271790e`

- `report/data/golf_diagnostics.json` — SHA-256 `b73846ec9d736a1d7aeb756db35b4a9d0080b689bf1306dbbf340caff317eded`

- `report/data/golf_diagnostics.csv` — SHA-256 `8fa6a77dde0b33f2f5e1128c6e3012e07a6d5b7826cb24d38033f66c6d7672c7`

- `report/generated/golf_table.tex` — SHA-256 `a78d091ed8fddfbe0c1b17a35882a9c04a34cb70b19acfa4bbaf4880403b4213`

- `report/figures/golf_diagnostics.pdf` — SHA-256 `d2c7e1123a1670f2ab23ab9defaf9e323539f32ec5632e220e5a485b192a39e3`

- `report/package_source.py` — SHA-256 `592f23bde279ef4d6f85fd0feb557966ad90ac586dc19cb613c47b34fb7b703d`

- `baseres/sun/referencias.bib` — SHA-256 `a9d0e6d68ab6608bca227d0add9a02347a88e8a4f0dc97f59706a910d73c8016`

- `report/references.bib` — SHA-256 `8873d6aca60a8b42f34258973693ae926c91a30c1b33246cbc80a62fbff2b8d9`

- `baseres/sun/README.md` — SHA-256 `f654a9030d38204635cb23249fa716317b754003ed054544a7bb0b57ec3b10d5`

## AST-20261202T163726-8ef373 — Fase I autónoma: cinco modelos solares em labastro

**Registo:** 2026-12-02T16:37:26+00:00 · **Tipo:** method · **Estado:** completed

**Motivo:** Recomeçar faseadamente o projeto de entrega sem alterar os resultados exploratórios existentes.

**Método e parâmetros:** MESA r24.08.1; cinco inlists independentes a 1 Msun e 4,57 Gyr desde a pré-sequência principal; AGSS09 e GS98 sem/com difusão, quinto GS98 com parâmetros iniciais da calibração Paxton et al. (2011), tabela 10 e malha mais fina. Misturas/opacidades verificadas nos dados instalados; MLT Cox, atmosfera Eddington e rede pp_and_cno_extras comuns.

**Resultado e limitações:** Inlists e infraestrutura mínima autónoma criados. As escolhas AGSS09 seguem Asplund et al. (2009), tabela 4; GS98 de controlo segue Verma et al. (2014), secção 3. As execuções estão em curso; o quinto não é ainda uma calibração própria nem se pressupõe ordem monótona de concordância.

**Impacto no artigo:** A nova pasta labastro isola a etapa evolutiva. Dois pares controlados testam a difusão em ambas as misturas; um quinto modelo usa a calibração publicada como ponto de partida. Os resultados antigos permanecem preservados.

**Ficheiros no momento do registo:**

- `GUIDE.md` — SHA-256 `601803da836f2edb871a015ab2855dc9eea71d7cbc661d5ac97f9a6b4d37c600`

- `labastro/run.sh` — SHA-256 `73a309ab6ec08a7216a1d0c2aa5f76c0f8363efa1fac34d03a289c425ec52b97`

- `labastro/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `labastro/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `labastro/models/01_agss09/inlist` — SHA-256 `2854b1636b797ac82b4808c9246e60502006262930641f29438e139f1b17a0f7`

- `labastro/models/02_gs98/inlist` — SHA-256 `970f99e24cfc1e56946f71685c3a3c72697779fea99ff45584602361c832dfe1`

- `labastro/models/03_agss09_diff/inlist` — SHA-256 `5d14f41d76479ef6d0b943b7e86940c9136ed9e132c1a36a82c78a57244f4739`

- `labastro/models/04_gs98_diff/inlist` — SHA-256 `ad677ca0c94e5b2086b8bfd52be938a42aaa75703fd7298edd5a28ed86d2b91c`

- `labastro/models/05_gs98_ref/inlist` — SHA-256 `c80057c31ce1e12214bfff414f18f4ada0083673ad1fc1ea80fe72b4f90226a3`

- `labastro/src/run.f90` — SHA-256 `d8b483c547cc56c5017fc60c10341c02e4ffa9b4942dc88175fb5968d2a2fe45`

- `labastro/src/run_star_extras.f90` — SHA-256 `e57dcd4ba55ac0c52722614bbfdc6848fe5f05426f60251e42d892c0df5c2583`

- `labastro/make/makefile` — SHA-256 `23f0b6d245a3f23eca560175d70a9280e9235ad0b8c9d54d3483bcca3954bcfe`

## AST-20261202T164355-952f03 — Labastro: modelo 01 AGSS09 sem difusão

**Registo:** 2026-12-02T16:43:55+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Executar o controlo inicial de baixa metalicidade até à idade solar.

**Método e parâmetros:** MESA r24.08.1, OMP_NUM_THREADS=4, Y0=0,2703; Z0=0,0142; alpha=1,91; sem difusão; paragem max_age.

**Resultado e limitações:** {"model": "01_agss09", "run": "run_20261202T163639Z_41550", "status": "PASS", "age_yr": 4570000000.0, "mass_Msun": 1.0, "steps": 219, "zones": 776, "L_Lsun": 1.1165904142253449, "R_Rsun": 1.0341643339668933, "Teff_K": 5834.521926732939, "Y_surface": 0.2703, "Z_surface": 0.01419999999999999, "ZX_surface": 0.019846261355695304, "Rcz_over_R": 0.7564003923895783, "T_center_K": 15949284.802684357, "rho_center_g_cm3": 161.22259478928257, "X_center": 0.33252798991286214, "log_rel_run_E_err": -7.26916547678766, "retries": 0}

**Impacto no artigo:** O controlo AGSS09 sem difusão atingiu 4,57 Gyr e passou a validação das saídas. As discrepâncias globais são medidas, não uma calibração.

**Ficheiros no momento do registo:**

- `labastro/models/01_agss09/inlist` — SHA-256 `2854b1636b797ac82b4808c9246e60502006262930641f29438e139f1b17a0f7`

- `labastro/models/01_agss09/run_20261202T163639Z_41550/inlist` — SHA-256 `2854b1636b797ac82b4808c9246e60502006262930641f29438e139f1b17a0f7`

- `labastro/models/01_agss09/run_20261202T163639Z_41550/run.log` — SHA-256 `7bef5bdb3209f2ddf79056f414c99e6e8508c1a2eec7588d49af16ff45724363`

- `labastro/models/01_agss09/run_20261202T163639Z_41550/LOGS/history.data` — SHA-256 `a5aac67f0aeebb8df33fb8bc78b3ae07feaf6c6df9cdb3a83d3a31638b7e49ac`

- `labastro/models/01_agss09/run_20261202T163639Z_41550/solar.mod` — SHA-256 `cc59bfe02ca0f38c5acc5ebc6bb4a4b7b009064f9e8e10a44052d6124e7f24a1`

- `labastro/models/01_agss09/run_20261202T163639Z_41550/solar.profile` — SHA-256 `cba881f9536b1858b3eb4c9dd6d9823adbe98716fa8b3af2b9826cf7b7aff426`

- `labastro/models/01_agss09/run_20261202T163639Z_41550/solar.mesa` — SHA-256 `7cba86c0365f5f4980b19841c16b5a7945a730d236411fb25ba1507e44461bac`

## AST-20261202T165000-714550 — Labastro: modelo 02 GS98 sem difusão

**Registo:** 2026-12-02T16:50:00+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Construir o controlo de alta metalicidade com os parâmetros de partida de Verma et al. (2014).

**Método e parâmetros:** MESA r24.08.1, OMP_NUM_THREADS=4, Y0=0,28; Z0=0,02; alpha=1,91; sem difusão; paragem max_age.

**Resultado e limitações:** {"model": "02_gs98", "run": "run_20261202T164329Z_41550", "status": "PASS", "age_yr": 4570000000.0, "mass_Msun": 1.0, "steps": 215, "zones": 778, "elapsed_seconds": 378.2, "L_Lsun": 1.0053580117831973, "R_Rsun": 1.015112882642352, "Teff_K": 5736.534324765651, "Y_surface": 0.28, "Z_surface": 0.020000000000000018, "ZX_surface": 0.0285714285714286, "Rcz_over_R": 0.7285409983367257, "T_center_K": 15697126.014530402, "rho_center_g_cm3": 151.42111918990156, "X_center": 0.3451213066347693, "log_rel_run_E_err": -7.1015491026184865, "retries": 0}

**Impacto no artigo:** O controlo GS98 sem difusão atingiu 4,57 Gyr e passou a validação. Reproduz L e R mais próximos dos valores solares do que o controlo AGSS09 nestes parâmetros; isso não basta para selecionar a abundância.

**Ficheiros no momento do registo:**

- `labastro/models/02_gs98/inlist` — SHA-256 `970f99e24cfc1e56946f71685c3a3c72697779fea99ff45584602361c832dfe1`

- `labastro/models/02_gs98/run_20261202T164329Z_41550/inlist` — SHA-256 `970f99e24cfc1e56946f71685c3a3c72697779fea99ff45584602361c832dfe1`

- `labastro/models/02_gs98/run_20261202T164329Z_41550/run.log` — SHA-256 `896d02cd3791cef1c59e0086b22e9337b6dccc548992f15faca28ada45b34529`

- `labastro/models/02_gs98/run_20261202T164329Z_41550/LOGS/history.data` — SHA-256 `a7ff48a4fee762b3b4b65ab25f3e6559ddc99d0dff2b6679ea97d5f89456299e`

- `labastro/models/02_gs98/run_20261202T164329Z_41550/solar.mod` — SHA-256 `518387e204b148f5a4783ad7f20e665d6c1693b4bd58a3712ed1141c150c2dfb`

- `labastro/models/02_gs98/run_20261202T164329Z_41550/solar.profile` — SHA-256 `7308d55f3025b118d520bc6ebd1a9dc0429fa3fcd3f492ca5213d36096ef71e4`

- `labastro/models/02_gs98/run_20261202T164329Z_41550/solar.mesa` — SHA-256 `af02dd5e97cc26ac773c591d970211f3f66b2b27c4bf35dcef873fe68596d470`

## AST-20261202T170410-c1f95a — Labastro: interrupção da primeira execução do modelo 03

**Registo:** 2026-12-02T17:04:10+00:00 · **Tipo:** execution · **Estado:** failed

**Motivo:** A ligação ao ambiente de execução perdeu-se durante a terceira simulação.

**Método e parâmetros:** MESA r24.08.1; AGSS09 com difusão; quatro threads; sequência originalmente lançada em 02-12-2026.

**Resultado e limitações:** O log termina durante o relaxamento pré-sequência principal, às 16:51, sem perfil final nem terminação max_age. A sessão de execução anterior deixou de estar disponível. A configuração e o log parcial são preservados; será feita uma nova execução.

**Impacto no artigo:** A primeira tentativa AGSS09 com difusão foi interrompida pela perda de ligação. Não constitui resultado científico.

**Ficheiros no momento do registo:**

- `labastro/models/03_agss09_diff/inlist` — SHA-256 `5d14f41d76479ef6d0b943b7e86940c9136ed9e132c1a36a82c78a57244f4739`

- `labastro/models/03_agss09_diff/run_20261202T164947Z_41550/inlist` — SHA-256 `5d14f41d76479ef6d0b943b7e86940c9136ed9e132c1a36a82c78a57244f4739`

- `labastro/models/03_agss09_diff/run_20261202T164947Z_41550/run.log` — SHA-256 `68b63c29be7333e33f10edad87c3d4b1618b78f8f024fc425f86ffd0ae84a57f`

## AST-20261202T172905-94f15a — Labastro: segunda interrupção dos modelos com difusão

**Registo:** 2026-12-02T17:29:05+00:00 · **Tipo:** execution · **Estado:** failed

**Motivo:** As três execuções paralelas anteriores deixaram de produzir saídas durante uma nova perda de ligação ao ambiente.

**Método e parâmetros:** MESA r24.08.1; modelos 03, 04 e 05; duas threads por execução em paralelo; inlists preservados.

**Resultado e limitações:** Os três logs terminam às 17:17 durante a preparação pré-sequência principal. Não existem perfis finais nem max_age. Registos parciais preservados; relançamento sequencial a quatro threads para reduzir contenção.

**Impacto no artigo:** As tentativas interrompidas não permitem avaliar o efeito da difusão; apenas os modelos com terminação válida serão comparados.

**Ficheiros no momento do registo:**

- `labastro/models/03_agss09_diff/run_20261202T170410Z_45977/inlist` — SHA-256 `5d14f41d76479ef6d0b943b7e86940c9136ed9e132c1a36a82c78a57244f4739`

- `labastro/models/03_agss09_diff/run_20261202T170410Z_45977/run.log` — SHA-256 `db3b85670ba6b4da686573f8f19d49cbe6093c2d9a9b0a5e1103cfdcb839fc9c`

- `labastro/models/04_gs98_diff/run_20261202T170410Z_45978/inlist` — SHA-256 `ad677ca0c94e5b2086b8bfd52be938a42aaa75703fd7298edd5a28ed86d2b91c`

- `labastro/models/04_gs98_diff/run_20261202T170410Z_45978/run.log` — SHA-256 `b4ba4e5cfb8aecf40cb35cffb22d33d8416d681cac16fdd6c481b627c92d302f`

- `labastro/models/05_gs98_ref/run_20261202T170410Z_45979/inlist` — SHA-256 `c80057c31ce1e12214bfff414f18f4ada0083673ad1fc1ea80fe72b4f90226a3`

- `labastro/models/05_gs98_ref/run_20261202T170410Z_45979/run.log` — SHA-256 `69a1eae581cd51aa4c2ea37618d4171b7f88ecb3ac6531ebc219739e6ac530c2`

## AST-20261202T173050-076ee6 — Labastro: comparação evolutiva e radial dos cinco modelos

**Registo:** 2026-12-02T17:30:50+00:00 · **Tipo:** method · **Estado:** completed

**Motivo:** Completar as figuras dos pontos 2.3.3–2.3.4 do guião oficial, antes da seleção sísmica do modelo.

**Método e parâmetros:** Trajetórias HR e luminosidade temporal, perfis X,Y,Z,T em r/R de cada modelo; marcador de entrada na sequência principal quando L_nuc/L >= 0,99 durante três estados consecutivos. Teste de ZAMS integrado no verificador. Figuras a gerar apenas a partir de execuções completas.

**Resultado e limitações:** Código de comparação e renderização preparado; os três últimos casos estão a correr, de modo que os resultados conjuntos ainda não estão disponíveis.

**Impacto no artigo:** A comparação evolutiva antecede a seleção por velocidade do som. A entrada na sequência principal é uma definição operacional explicitada no relatório.

**Ficheiros no momento do registo:**

- `student_project-package_26-27/Astrophysics_Laboratory_Project_Guide_2026-2027.pdf` — SHA-256 `145020e9f441ae7e0fa5588d390d7655ee7f73f20f20330d48619c54756d50f3`

- `labastro/plot_models.py` — SHA-256 `54b07ba0d523833f1cf3d6fb8061cf5cdfb463547bf8f5efdf662956ce5a5795`

- `labastro/verify.py` — SHA-256 `88ea59e8c293e526d68e5e6bc05bed241188dca14aa6760aabf8a57ce6323d37`

- `labastro/README.md` — SHA-256 `7a51f6ac5dbe23423b515ecc29c2bfea8cabc908dd85ad2833067343450dad25`

- `scripts/render_labastro_pdf.py` — SHA-256 `537df157f307ea2e853106d11583a0127c057a52cad35ceb596cf12e76800c21`

## AST-20261202T173636-f9a1ad — Labastro: modelo 03 AGSS09 com difusão

**Registo:** 2026-12-02T17:36:36+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Isolar o efeito da difusão microscópica no modelo AGSS09.

**Método e parâmetros:** MESA r24.08.1, OMP_NUM_THREADS=4, Y0=0,2703; Z0=0,0142; alpha=1,91; difusão ativa; paragem max_age.

**Resultado e limitações:** {"model": "03_agss09_diff", "run": "run_20261202T172905Z_46920", "status": "PASS", "age_yr": 4570000000.0, "mass_Msun": 1.0, "steps": 219, "zones": 776, "elapsed_seconds": 441.6, "zams_age_Myr": 40.48785951436739, "L_Lsun": 1.1340915071882267, "R_Rsun": 1.053215196988463, "Teff_K": 5804.0353179976755, "Y_surface": 0.23298399221409188, "Z_surface": 0.012280361428855802, "ZX_surface": 0.016271076486357155, "Rcz_over_R": 0.7521577166889167, "T_center_K": 16121074.217775853, "rho_center_g_cm3": 166.22135035276082, "X_center": 0.316257501311872, "log_rel_run_E_err": -7.225866162964662, "retries": 0}

**Impacto no artigo:** A evolução de 4,57 Gyr passou a verificação numérica. A difusão reduz a abundância superficial de hélio relativamente ao controlo 01, mas não constitui calibração.

**Ficheiros no momento do registo:**

- `labastro/models/03_agss09_diff/inlist` — SHA-256 `5d14f41d76479ef6d0b943b7e86940c9136ed9e132c1a36a82c78a57244f4739`

- `labastro/models/03_agss09_diff/run_20261202T172905Z_46920/inlist` — SHA-256 `5d14f41d76479ef6d0b943b7e86940c9136ed9e132c1a36a82c78a57244f4739`

- `labastro/models/03_agss09_diff/run_20261202T172905Z_46920/run.log` — SHA-256 `6ba140d665be8065bbab8f94f5ac591c377f5067ff66a289d92f54a02ecffa8d`

- `labastro/models/03_agss09_diff/run_20261202T172905Z_46920/LOGS/history.data` — SHA-256 `39ad91d2dabda8c65345361b37f5a291227567eda076f08384ec6ae9052d57be`

- `labastro/models/03_agss09_diff/run_20261202T172905Z_46920/solar.mod` — SHA-256 `44ed63b9d08bea0c5cd409f443fad55c95ce09746e70ebdd87be1fc6a8ac364d`

- `labastro/models/03_agss09_diff/run_20261202T172905Z_46920/solar.profile` — SHA-256 `7cc6324d3b866f586084c9a0cb7d314030fe2367570cd522cce309d77f1a84fd`

- `labastro/models/03_agss09_diff/run_20261202T172905Z_46920/solar.mesa` — SHA-256 `30a41ead9e718711e044cbb9f0714d9ccd7b3457df3673d269626b4be9cae3c7`

## AST-20261202T173747-93dad4 — Labastro: definição da abundância superficial

**Registo:** 2026-12-02T17:37:47+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** A quantidade da primeira zona difere da média superficial que MESA reporta e que se usa na calibração. Corrige a interpretação da entrada AST-20261202T173636-f9a1ad, sem alterar a evolução.

**Método e parâmetros:** Reconstituir o esquema surface_avg_x de MESA: ponderar X,Y,Z pelo dq de cada camada, acumulando camadas completas até soma dq >= 1e-8 (default surface_avg_abundance_dq). Confirmar Y com surface_he3+surface_he4 do histórico.

**Resultado e limitações:** Modelo 03: Y da zona exterior=0.232983992; média superficial=0.234747907; Z/X=0.016535838. Mantêm-se ambos os valores no CSV; nenhuma simulação foi alterada.

**Impacto no artigo:** A tabela compara abundâncias superficiais na convenção MESA, não a primeira zona atmosférica. As diferenças de difusão mantêm-se, mas os valores são agora consistentes com a saída de histórico.

**Ficheiros no momento do registo:**

- `labastro/verify.py` — SHA-256 `9e122db210ac82f0783fd81d9c251e27388f67fcb68c54851e6b7c83690a5cfe`

- `scripts/render_labastro_pdf.py` — SHA-256 `a4af3b4ac1d090c564813f21272eff9f2585df18ecae73f11abe0ed8e159ee5d`

- `labastro/models/03_agss09_diff/run_20261202T172905Z_46920/solar.profile` — SHA-256 `7cc6324d3b866f586084c9a0cb7d314030fe2367570cd522cce309d77f1a84fd`

- `labastro/models/03_agss09_diff/run_20261202T172905Z_46920/LOGS/history.data` — SHA-256 `39ad91d2dabda8c65345361b37f5a291227567eda076f08384ec6ae9052d57be`

- `.local/mesa-24.08.1/star/defaults/controls.defaults` — SHA-256 `17bf71e95489ce8840d828b3d298f38a93c74e275e55d16850630b27175ea805`

- `.local/mesa-24.08.1/star/private/star_utils.f90` — SHA-256 `ad28cd48b6ff3b16d10533f551fb37f05e3fdfd48f9aaeac4cd8ee1ef5fbc7c4`

## AST-20261202T174124-38f1d2 — Arquivo das tentativas interrompidas de labastro

**Registo:** 2026-12-02T17:41:24+00:00 · **Tipo:** software · **Estado:** completed

**Motivo:** Manter a pasta de entrega limitada a modelos e resultados científicos completos, sem perder as evidências das falhas anteriores.

**Método e parâmetros:** Mover os quatro diretórios de execução interrompida dos modelos 03, 04 e 05 para results/labastro/interrupted, preservando todos os ficheiros sem modificação.

**Resultado e limitações:** As tentativas de 16:49 e 17:04 estão arquivadas por modelo; as execuções completadas e a sequência ativa permanecem em labastro. Nenhum resultado foi apagado.

**Impacto no artigo:** Os logs parciais continuam disponíveis para auditoria, mas não entram na comparação final nem na pasta de entrega.

**Ficheiros no momento do registo:**

- `results/labastro/interrupted/03_agss09_diff/run_20261202T164947Z_41550/inlist` — SHA-256 `5d14f41d76479ef6d0b943b7e86940c9136ed9e132c1a36a82c78a57244f4739`

- `results/labastro/interrupted/03_agss09_diff/run_20261202T164947Z_41550/run.log` — SHA-256 `68b63c29be7333e33f10edad87c3d4b1618b78f8f024fc425f86ffd0ae84a57f`

- `results/labastro/interrupted/03_agss09_diff/run_20261202T170410Z_45977/inlist` — SHA-256 `5d14f41d76479ef6d0b943b7e86940c9136ed9e132c1a36a82c78a57244f4739`

- `results/labastro/interrupted/03_agss09_diff/run_20261202T170410Z_45977/run.log` — SHA-256 `db3b85670ba6b4da686573f8f19d49cbe6093c2d9a9b0a5e1103cfdcb839fc9c`

- `results/labastro/interrupted/04_gs98_diff/run_20261202T170410Z_45978/inlist` — SHA-256 `ad677ca0c94e5b2086b8bfd52be938a42aaa75703fd7298edd5a28ed86d2b91c`

- `results/labastro/interrupted/04_gs98_diff/run_20261202T170410Z_45978/run.log` — SHA-256 `b4ba4e5cfb8aecf40cb35cffb22d33d8416d681cac16fdd6c481b627c92d302f`

- `results/labastro/interrupted/05_gs98_ref/run_20261202T170410Z_45979/inlist` — SHA-256 `c80057c31ce1e12214bfff414f18f4ada0083673ad1fc1ea80fe72b4f90226a3`

- `results/labastro/interrupted/05_gs98_ref/run_20261202T170410Z_45979/run.log` — SHA-256 `69a1eae581cd51aa4c2ea37618d4171b7f88ecb3ac6531ebc219739e6ac530c2`

## AST-20261202T174354-c81b5f — Labastro: modelo 04 GS98 com difusão

**Registo:** 2026-12-02T17:43:54+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Isolar o efeito da difusão microscópica no modelo GS98.

**Método e parâmetros:** MESA r24.08.1, OMP_NUM_THREADS=4, Y0=0,28; Z0=0,02; alpha=1,91; difusão ativa; paragem max_age.

**Resultado e limitações:** {"model": "04_gs98_diff", "run": "run_20261202T173626Z_46920", "status": "PASS", "age_yr": 4570000000.0, "mass_Msun": 1.0, "steps": 217, "zones": 773, "elapsed_seconds": 437.1, "zams_age_Myr": 44.3071158451972, "L_Lsun": 1.0229216046145406, "R_Rsun": 1.0325738475049395, "Teff_K": 5712.505189422856, "Y_surface": 0.25005743139227893, "Z_surface": 0.018099352516180715, "ZX_surface": 0.024731188481655356, "Y_outermost": 0.24968041195272447, "Z_outermost": 0.018053977583452507, "Rcz_over_R": 0.727652594614335, "T_center_K": 15877293.480538642, "rho_center_g_cm3": 156.22716723314562, "X_center": 0.32850104147409687, "log_rel_run_E_err": -7.130360584799721, "retries": 0}

**Impacto no artigo:** O modelo GS98 com difusão atingiu a idade solar e passou a verificação numérica. A comparação 02–04 permite medir a sedimentação na composição superficial e o efeito sobre a zona convectiva.

**Ficheiros no momento do registo:**

- `labastro/models/04_gs98_diff/inlist` — SHA-256 `ad677ca0c94e5b2086b8bfd52be938a42aaa75703fd7298edd5a28ed86d2b91c`

- `labastro/models/04_gs98_diff/run_20261202T173626Z_46920/inlist` — SHA-256 `ad677ca0c94e5b2086b8bfd52be938a42aaa75703fd7298edd5a28ed86d2b91c`

- `labastro/models/04_gs98_diff/run_20261202T173626Z_46920/run.log` — SHA-256 `e59d12eb7aeaab465f8ad2fbf37036fd1511577129af3c8bed599c358d461a0d`

- `labastro/models/04_gs98_diff/run_20261202T173626Z_46920/LOGS/history.data` — SHA-256 `847d3013c9c31156281a155d59262a58bcee1f60d641068e9ef35801d2b58f21`

- `labastro/models/04_gs98_diff/run_20261202T173626Z_46920/solar.mod` — SHA-256 `466a842b1b74ca568f422f9767dfe1c3142853bc01ab1cdae26d04308af271cb`

- `labastro/models/04_gs98_diff/run_20261202T173626Z_46920/solar.profile` — SHA-256 `e3fa38aac0464edddbd19be133a1bb1119df015945f7bbd9fb3d16501a148e61`

- `labastro/models/04_gs98_diff/run_20261202T173626Z_46920/solar.mesa` — SHA-256 `1063a407520d71f2469b6e3d69b0ab85a1a911da6ae144cef496acc5bb345555`

## AST-20261202T175732-05da4e — Labastro: modelo 05 GS98 de referência

**Registo:** 2026-12-02T17:57:32+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Testar os parâmetros da calibração publicada por Paxton et al. (2011) com a física atual e a resolução refinada.

**Método e parâmetros:** MESA r24.08.1; quatro threads; Y0=0,2744267987; Z0=0,0191292323; alpha=1,9179113764; difusão ativa; mesh_delta_coeff=0,5; timestep <=5e7 anos; paragem max_age.

**Resultado e limitações:** {"model": "05_gs98_ref", "run": "run_20261202T174343Z_46920", "status": "PASS", "age_yr": 4570000000.0, "mass_Msun": 1.0, "steps": 266, "zones": 1518, "elapsed_seconds": 818.2, "zams_age_Myr": 44.05006734237493, "L_Lsun": 1.0155873128171364, "R_Rsun": 1.0270641146178154, "Teff_K": 5717.512456671522, "Y_surface": 0.2448503693022905, "Z_surface": 0.01727694157781437, "ZX_surface": 0.02341452913567191, "Y_outermost": 0.24442256281842678, "Z_outermost": 0.01722678147039136, "Rcz_over_R": 0.7272745335414449, "T_center_K": 15758124.0717319, "rho_center_g_cm3": 153.89503189785688, "X_center": 0.33939134345824745, "log_rel_run_E_err": -7.112044309665533, "retries": 0}

**Impacto no artigo:** A quinta evolução atingiu a idade solar com resolução espacial e temporal refinada. Os parâmetros provêm de uma calibração anterior, não de uma otimização própria; a comparação com Basu permanece por executar.

**Ficheiros no momento do registo:**

- `labastro/models/05_gs98_ref/inlist` — SHA-256 `c80057c31ce1e12214bfff414f18f4ada0083673ad1fc1ea80fe72b4f90226a3`

- `labastro/models/05_gs98_ref/run_20261202T174343Z_46920/inlist` — SHA-256 `c80057c31ce1e12214bfff414f18f4ada0083673ad1fc1ea80fe72b4f90226a3`

- `labastro/models/05_gs98_ref/run_20261202T174343Z_46920/run.log` — SHA-256 `c4e5fdef322a14d137eae2be1e5da4d185726d976f59d5badc2ed555b6c31667`

- `labastro/models/05_gs98_ref/run_20261202T174343Z_46920/LOGS/history.data` — SHA-256 `b01ffb407826b1a586e1a4729449caf03daa876f7456f51daf43f3b872b4a258`

- `labastro/models/05_gs98_ref/run_20261202T174343Z_46920/solar.mod` — SHA-256 `740c057e4a4ec46a8438c8a14de924a2232df7c248dbdae2b2192d304bf3483b`

- `labastro/models/05_gs98_ref/run_20261202T174343Z_46920/solar.profile` — SHA-256 `e07f8239e850edee24751023accfeb8fc1300e80c15d9416ed5088b29cd568e2`

- `labastro/models/05_gs98_ref/run_20261202T174343Z_46920/solar.mesa` — SHA-256 `eb9031bd4eddcaf42c55319a1ac4ce64516739dbe81c42a432fc29dc9a19a092`

- `labastro/test_results.csv` — SHA-256 `ffded80f4f5e6f5aab5c2411dd50837217af58bfd62e3cf82149b865d74b1f49`

## AST-20261202T175844-852388 — Labastro: comparação e relatório dos cinco modelos solares

**Registo:** 2026-12-02T17:58:44+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Fechar os pontos 2.3.2–2.3.4 do guião, antes da seleção estrutural e GYRE.

**Método e parâmetros:** Verificação de max_age, massa, idade, histórico, perfil, normalização da composição e c_s positiva; média superficial por dq >= 1e-8; ZAMS aproximada a L_nuc/L >= 0,99 durante três estados; diagramas HR, L(t), X(r), Y(r), Z(r) e T(r) gerados das saídas. Relatório direto em PDF a duas colunas, 5 páginas, 12 referências.

**Resultado e limitações:** Cinco execuções PASS a 4,57 Gyr; 05 com 1518 zonas e 266 passos, L=1,015587 Lsun, R=1,027064 Rsun, Ys=0,244850, Z/X=0,023415, Rcz/R=0,727275. 04 com difusão melhora Ys relativamente ao controlo 02, mas o raio permanece discrepante; AGSS09 com difusão não reproduz o Z/X atual às frações iniciais escolhidas. PDF gerado diretamente por Matplotlib, sem compilação LaTeX; as cinco páginas de pré-visualização do mesmo renderizador foram inspecionadas. Auxiliares de compilação, caches e fotos finais arquivados em results/labastro/auxiliary, não apagados.

**Impacto no artigo:** Os cinco modelos disponíveis permitem o confronto independente de velocidade do som na etapa seguinte. A referência publicada usada no modelo 05 não é uma nova calibração nem um teste de convergência; o modelo 02 está mais próximo em L,R, pelo que a seleção não deve depender apenas destas grandezas.

**Ficheiros no momento do registo:**

- `labastro/test_results.csv` — SHA-256 `ffded80f4f5e6f5aab5c2411dd50837217af58bfd62e3cf82149b865d74b1f49`

- `labastro/Modelos_Solares.pdf` — SHA-256 `976e711f48a6ad5fbbda3bc8793ac19dcb817ac2ebf5816549a47d2111239cc1`

- `labastro/plot_models.py` — SHA-256 `54b07ba0d523833f1cf3d6fb8061cf5cdfb463547bf8f5efdf662956ce5a5795`

- `labastro/verify.py` — SHA-256 `9e122db210ac82f0783fd81d9c251e27388f67fcb68c54851e6b7c83690a5cfe`

- `labastro/README.md` — SHA-256 `7a51f6ac5dbe23423b515ecc29c2bfea8cabc908dd85ad2833067343450dad25`

- `scripts/render_labastro_pdf.py` — SHA-256 `13c4460621c68fa61bb81045e341f58601098c871d2f1f34957c6cc9a2406f32`

- `labastro/models/01_agss09/inlist` — SHA-256 `2854b1636b797ac82b4808c9246e60502006262930641f29438e139f1b17a0f7`

- `labastro/models/02_gs98/inlist` — SHA-256 `970f99e24cfc1e56946f71685c3a3c72697779fea99ff45584602361c832dfe1`

- `labastro/models/03_agss09_diff/inlist` — SHA-256 `5d14f41d76479ef6d0b943b7e86940c9136ed9e132c1a36a82c78a57244f4739`

- `labastro/models/04_gs98_diff/inlist` — SHA-256 `ad677ca0c94e5b2086b8bfd52be938a42aaa75703fd7298edd5a28ed86d2b91c`

- `labastro/models/05_gs98_ref/inlist` — SHA-256 `c80057c31ce1e12214bfff414f18f4ada0083673ad1fc1ea80fe72b4f90226a3`

- `labastro/models/01_agss09/run_20261202T163639Z_41550/LOGS/history.data` — SHA-256 `a5aac67f0aeebb8df33fb8bc78b3ae07feaf6c6df9cdb3a83d3a31638b7e49ac`

- `labastro/models/02_gs98/run_20261202T164329Z_41550/LOGS/history.data` — SHA-256 `a7ff48a4fee762b3b4b65ab25f3e6559ddc99d0dff2b6679ea97d5f89456299e`

- `labastro/models/03_agss09_diff/run_20261202T172905Z_46920/LOGS/history.data` — SHA-256 `39ad91d2dabda8c65345361b37f5a291227567eda076f08384ec6ae9052d57be`

- `labastro/models/04_gs98_diff/run_20261202T173626Z_46920/LOGS/history.data` — SHA-256 `847d3013c9c31156281a155d59262a58bcee1f60d641068e9ef35801d2b58f21`

- `labastro/models/05_gs98_ref/run_20261202T174343Z_46920/LOGS/history.data` — SHA-256 `b01ffb407826b1a586e1a4729449caf03daa876f7456f51daf43f3b872b4a258`

- `labastro/models/01_agss09/run_20261202T163639Z_41550/solar.profile` — SHA-256 `cba881f9536b1858b3eb4c9dd6d9823adbe98716fa8b3af2b9826cf7b7aff426`

- `labastro/models/02_gs98/run_20261202T164329Z_41550/solar.profile` — SHA-256 `7308d55f3025b118d520bc6ebd1a9dc0429fa3fcd3f492ca5213d36096ef71e4`

- `labastro/models/03_agss09_diff/run_20261202T172905Z_46920/solar.profile` — SHA-256 `7cc6324d3b866f586084c9a0cb7d314030fe2367570cd522cce309d77f1a84fd`

- `labastro/models/04_gs98_diff/run_20261202T173626Z_46920/solar.profile` — SHA-256 `e3fa38aac0464edddbd19be133a1bb1119df015945f7bbd9fb3d16501a148e61`

- `labastro/models/05_gs98_ref/run_20261202T174343Z_46920/solar.profile` — SHA-256 `e07f8239e850edee24751023accfeb8fc1300e80c15d9416ed5088b29cd568e2`

## AST-20261203T101600-59bcce — Guia teórico de preparação: estrutura estelar e heliossismologia

**Registo:** 2026-12-03T10:16:00+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Relacionar os parâmetros dos cinco modelos com as equações de estrutura estelar e preparar a leitura do relatório Modelos_Solares antes das etapas seguintes.

**Método e parâmetros:** Leitura dos capítulos relevantes de Aerts et al. (2010), dos inlists e das saídas existentes; descrição dos problemas de equilíbrio e valores próprios, identificação das cavidades, quadratura acústica ilustrativa e comparação pontual com Basu usando o perfil 05.

**Resultado e limitações:** Guia de 21 páginas com equações, tabelas, exemplos e figuras. Todas as páginas renderizadas e verificadas. A quadratura acústica e o exemplo Basu são diagnósticos didáticos, não uma seleção estrutural nem resultados GYRE; nenhuma nova evolução MESA ou alteração de labastro.

**Impacto no artigo:** Foi preparado um documento de estudo complementar, fora da pasta de entrega, que explicita a relação entre a microfísica, os parâmetros numéricos e os modos de oscilação. Não altera os cinco modelos nem antecipa a sua seleção.

**Ficheiros no momento do registo:**

- `INTRODUCAO_ASTROLAB.md` — SHA-256 `c1002e0219c6406e16db31e8f68a106f9d77a85f69e1bd54cbf8e754cd949a31`

- `Introducao_Astrolab.pdf` — SHA-256 `1c540b10fdab29b869d328aea1decc077064a46f4f5d5f4d1abf19b870caae6a`

- `scripts/render_intro_astrolab.py` — SHA-256 `fa4659029fa957f1adcf4eca368aa39a5ab6fd536cdbd0c74524ba10ea485a58`

- `Asteroseismology_Aerts et al..pdf` — SHA-256 `64ee1ac7bdab61cd6f0de2dcb10a5c5801128cf12dca498ad9932ec7b3300b08`

- `labastro/test_results.csv` — SHA-256 `ffded80f4f5e6f5aab5c2411dd50837217af58bfd62e3cf82149b865d74b1f49`

- `labastro/models/05_gs98_ref/run_20261202T174343Z_46920/solar.profile` — SHA-256 `e07f8239e850edee24751023accfeb8fc1300e80c15d9416ed5088b29cd568e2`

- `labastro/models/05_gs98_ref/run_20261202T174343Z_46920/LOGS/history.data` — SHA-256 `b01ffb407826b1a586e1a4729449caf03daa876f7456f51daf43f3b872b4a258`

- `student_project-package_26-27/SoundSpeed/basu_09.txt` — SHA-256 `accb9f0df84adf868b139f4a2f746e10bd02cd56290f42b60fec7e270c30cb78`

- `student_project-package_26-27/solar-mesa-24.08.1/gyre.in` — SHA-256 `63fc1448fbeaa60846b2c7069a3ae8000c30c6ddf530f9a2fa834f7bd4b6bc03`

- `student_project-package_26-27/DataSeries/readme_data_golf.txt` — SHA-256 `058a064bbb988c9a584e9160237cb83d8d5b9267141796e914660dd0f8d9aa7d`

## AST-20261204T161955-a28714 — Extensão física dos modelos solares: calibração, rotação e transporte magnético

**Registo:** 2026-12-04T16:19:55+00:00 · **Tipo:** method · **Estado:** completed

**Motivo:** Evitar confundir coincidência em L e R com validade da estrutura; construir dois controlos calibrados e um par rotativo isolando o transporte magnético.

**Método e parâmetros:** Seleção inicial GS98 por confronto Basu dos cinco perfis. Calibração independente sem e com difusão por diferenças finitas de log L, log R, log(Z/X), alvo GS98 0,0231. Para o par rotativo, prescrição hidrodinâmica de Heger et al. e dínamo Spruit–Tayler no modelo magnético, travagem Kawaler/Bouvier idêntica no envelope.

**Resultado e limitações:** Sete testes de calibração lançados. Hook Fortran compilado. Smoke em modelo solar guardado: primeiro erro de nome do parâmetro, segundo aviso das callbacks padrão, terceiro execução válida mas torque numa zona superficial demasiado fina; correção para região convectiva superficial de maior massa testada num quarto smoke, 4,57–4,60 Gyr, torque até r/R=0,727 e J decrescente. Não é uma simulação MHD do ciclo solar.

**Impacto no artigo:** Os novos ensaios devem separar calibração de validação: raio, luminosidade e Z/X são vínculos de ajuste, enquanto c(r), Y_s, Rcz e rotação são testes independentes. Os cinco modelos originais continuam preservados.

**Ficheiros no momento do registo:**

- `scripts/solar_calibration.py` — SHA-256 `688f8bf59d33cf21569f691e601d7cd2507c1f55dfbcfb63129a52f7ca144d38`

- `labastro/experiments/src/run_star_extras.f90` — SHA-256 `21928ab29ba748ce3b0c2a3418fea3b60faf05b40f1db23add1f403213f880cf`

- `labastro/experiments/run.py` — SHA-256 `cc9db9e63b77ecd927be6540191855e63007c0304e3833740b6079111ff0ff52`

- `labastro/experiments/history_columns.list` — SHA-256 `cfd4de82388e7e95b82d4281de862e23ce0873fd1c3998564259397cae7b4958`

- `labastro/experiments/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `labastro/experiments/gyre.in` — SHA-256 `455a7e2cbca3ed85104586b6b773d8a5f8befc899516acc9c2d960dc433bd1f3`

- `results/solar_experiments/rotation_smoke_4/solar.profile` — SHA-256 `493075f5e5623060a8c6981c4bba4e6a08b58fdffd2e63a446f5cacc00af105f`

- `results/solar_experiments/rotation_smoke_4/LOGS/history.data` — SHA-256 `557ff6f45f406a7e81c4c9c75c59e5482ede4d0cd91ac75e2e4b21abf3e30c51`

- `results/solar_experiments/rotation_smoke/run.log` — SHA-256 `63ad3e4f29427035ee37a92b9f3af249552b13e94fb09103571b717ae7ddc73f`

- `results/solar_experiments/rotation_smoke_2/run.log` — SHA-256 `7d8414f22cff433c7a47249472ec4b247aeb3e9a130358f01d1426d04f46162c`

- `results/solar_experiments/rotation_smoke_3/run.log` — SHA-256 `c3f966916223f43f7789bf7c1c04a38bbb2b4a4adc6277dc74e5b2c7a57eec5f`

- `results/solar_experiments/rotation_smoke_4/run.log` — SHA-256 `cf5fecda8c148ab3fcdcc66575c89e3ad3512926725d6550454e636a422d9f8e`

## AST-20261204T163857-6ccf46 — Sete evoluções de calibração GS98 e solução de Newton local

**Registo:** 2026-12-04T16:38:57+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Calibrar os melhores controlos anteriores com L, R e Z/X de referência; não ajustar o perfil acústico.

**Método e parâmetros:** N0/NY/NA: Y e α, com Z(X,Y) para Z/X=0,0231; D0/DY/DZ/DA: Y, Z e α independentes. MESA r24.08.1, mesh_delta_coeff=1, max dt=100 Myr, 1 thread por execução, sete em paralelo. Derivadas por diferenças finitas, correção de Newton em resíduos logarítmicos.

**Resultado e limitações:** 7/7 pararam em max_age aos 4,57 Gyr. N: Y0=0,260370273911, Z0=0,016699683973, α=1,972771121091. D: Y0=0,269904678987, Z0=0,018757226637, α=2,150515144765. DZ teve RMS acústico 0,1806%, mas L=0,957755 e Z/X=0,024826, portanto não é uma calibração válida. Tempos individuais 1612–1704 s sob concorrência.

**Impacto no artigo:** Os parâmetros locais substituem a simples adoção de uma calibração publicada; c(r) continua independente. Foram iniciados os controlos e a evolução comum para as experiências R/M.

**Ficheiros no momento do registo:**

- `results/solar_experiments/calibration_trials.csv` — SHA-256 `1979042b92981c8614cf82f61c5b94ae44009d2eb6d126d2c6aa767669c340f5`

- `results/solar_experiments/trials/N_jacobian.json` — SHA-256 `4017622a88ece2f5abcf2c20a923df08fa82f49882c11d46a0adcafe47e9260d`

- `results/solar_experiments/trials/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `scripts/solar_calibration.py` — SHA-256 `6238059b57331b2800e8d8af72b225f346a3ba4ed21059ef723fd608d88939d3`

- `scripts/prepare_solar_experiments.py` — SHA-256 `544e04d81a9142c44f6d47f7c5892cb9dc471585c000dc1b35dba8f4b4604173`

- `labastro/experiments/calibration_parameters.json` — SHA-256 `fbd45b53e8c4faef9cda820f6bc8b77764e557f73ba97e6a9325ccc4db0609ec`

- `labastro/experiments/models/01_no_diffusion/inlist` — SHA-256 `5d5aa6cb821d560f6894c48bf287d1288fb84665efec066a6e811f805660b5c4`

- `labastro/experiments/models/02_diffusion/inlist` — SHA-256 `f920fdffd54ba8f58815274ac44fe40f7c29b5da4409fbeefd95faba7bf9a9bd`

- `labastro/experiments/models/03_rotation/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `labastro/experiments/models/04_magnetic/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `labastro/experiments/prelude/inlist` — SHA-256 `91752c63d6125dc485f1cb6db062cf2307c87c4e6dc0d1404a3373c9e2307dd9`

- `labastro/experiments/convergence/D_fine/inlist` — SHA-256 `14655da11046e7fd6999443cd4ea75b7dd03904365a67a5ed1e86fba9b3cebca`

## AST-20261204T170000-2d51d1 — Primeira execução dos quatro modelos e correção adicional do controlo N

**Registo:** 2026-12-04T17:00:00+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Testar a calibração na malha de produção e confrontar efeitos reais de rotação e transporte magnético.

**Método e parâmetros:** N de PMS a 4,57 Gyr; precursor D comum até 44,226 Myr; D/R/M a partir do mesmo solar.mod, malha 0,75 e max dt 25 Myr, 2 threads por run. GYRE 7.2.1, modos p de graus 0–3, m=0, 1–5 mHz; splittings perturbativos. Nova comparação BiSON Howe et al. 2023, correção sinódica de +31,7 nHz.

**Resultado e limitações:** Primeira evolução dos quatro modelos PASS. D L=0,9999099115, R=0,9999430695, Z/X=0,0230897650 e RMS c=0,257137%. N primeira iteração L=1,0017285473, R=1,0017282603, acima do alvo de 0,1%, por isso nova correção Newton Y0=0,260172364076, Z0=0,016704152468, α=1,986375723962 lançada; resultados prévios conservados. R P=51,1476 d, RMS Ω a 430 nHz=888,67 nHz; M P=26,9436 d e RMS=34,67 nHz. Em ambos R/M o Z/X aumenta sem recalibrar, devido ao transporte adicional. Ensaio D de resolução superior em curso.

**Impacto no artigo:** O HR praticamente coincidente não implica um perfil de rotação aceitável. O modelo magnético melhora o momento angular e splittings previstos, mas não garante melhor estrutura, química ou lítio; a análise final depende da convergência e do segundo N.

**Ficheiros no momento do registo:**

- `labastro/experiments/data/N_iteration1.json` — SHA-256 `c990188798abf83a6f8ad8f1d83e1033f89fa8a5eb43e62abf63dfc9f92ea23f`

- `labastro/experiments/calibration_parameters.json` — SHA-256 `a3c429620cf00aba3b7c943100eabbe2ab3aea648d664be97f1920bad0f894de`

- `labastro/experiments/models/01_no_diffusion/inlist` — SHA-256 `df7b189c1629251b5f4d7d2a0e271b79d482b0fabb5000c4f8c45ba33d90104c`

- `labastro/experiments/prelude/run_20261204T163838Z_72786/solar.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `labastro/experiments/prelude/run_20261204T163838Z_72786/LOGS/history.data` — SHA-256 `423dc400c556190fae97fa8a58838069cefb65cf2d4d9867bf8a56c8f235bc5a`

- `labastro/experiments/models/02_diffusion/run_20261204T164908Z_72786/solar.profile` — SHA-256 `7971621ff52a37d861d0bf0f4233ca59f179d509a89111ea773342b4a95122be`

- `labastro/experiments/models/03_rotation/run_20261204T164908Z_72786/solar.profile` — SHA-256 `9df49580d6ba7bca966a140f77c23bfe693e7953dcb041e1d61b47f08780281e`

- `labastro/experiments/models/04_magnetic/run_20261204T164908Z_72786/solar.profile` — SHA-256 `3f407180d9c931e674546447f75792188b49b1f2b6cf16b3a0ef0bc1c8783fb6`

- `labastro/experiments/models/02_diffusion/run_20261204T164908Z_72786/freqs_summary.txt` — SHA-256 `9ae4cbf5ced41ff663a410e2de5044d811099b6ca0257d1561488e29574f55de`

- `labastro/experiments/models/03_rotation/run_20261204T164908Z_72786/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `labastro/experiments/models/04_magnetic/run_20261204T164908Z_72786/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `labastro/experiments/data/howe_splitting.csv` — SHA-256 `548556bb0add9d7e26c20ea2e661087fefe7c46059bc1b027e6322c5e62f84c1`

- `baseres/sun/artigos/Howe2023.pdf` — SHA-256 `2686c0b12e6f55e587b41f4e8c74034b0ecd566750fa7570022bb6060c364715`

## AST-20261205T113748-21f49d — Validação final das experiências N, D, R e M

**Registo:** 2026-12-05T11:37:48+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Fechar a comparação após a segunda calibração de N, o teste de discretização D e a verificação de pesquisa GYRE.

**Método e parâmetros:** Segunda evolução N, Y0=0,260172364076, Z0=0,016704152468 e alpha=1,986375723962. D fina parte do mesmo precursor, mesh_delta_coeff=0,5 e max dt=12,5 Myr. Comparação dos mesmos 37 raios Basu e dos modos p comuns; teste GYRE D com n_freq=1000 e w_osc=7. Reexecutou-se a análise após arquivar os binários e fotos, sem alterar os resultados originais.

**Resultado e limitações:** 13 evoluções até 4,57 Gyr e um precursor, seis catálogos GYRE e um teste de grelha (62,5 min de tempo de parede). Os quatro modelos finais e D fina passaram validação numérica. N erros L=+0,012649%, R=+0,004554%, RMS c=0,586355%; D RMS c=0,257137%; R=0,257231%; M=0,272066%. D fina RMS c=0,198559%; diferença entre perfis D=0,101919%, maior que R-D=0,018883% e M-D=0,055117%, não há evidência resolvida de melhoria estrutural por magnetismo. Frequências D fina-D RMS=1,420473 µHz; grelha GYRE refinada recupera os 116 modos idênticos a 1,82e-12 µHz. R P=51,1476 dias e M=26,9436 dias, RMS de rotação radiativa a 430 nHz 888,67 e 34,67 nHz. M tem melhor compromisso dinâmico, mas Li permanece cerca de dez vezes acima do observado; não demonstrada convergência da rotação. D é a referência de estrutura, não vencedor estatisticamente distinto de R/M. N/D cumprem a tolerância clássica; R/M não cumprem Z/X devido a transporte com parâmetros iniciais fixos. Relatório de 11 páginas gerado a partir dos dados.

**Impacto no artigo:** A comparação independente de acústica, composição, frequência e rotação evita escolher com base no HR ou nas frequências absolutas apenas. A preferência M para dinâmica não justifica uma deteção sísmica do dínamo. Conservar D como referência da fase estrutural; o quinto modelo continua por definir.

**Ficheiros no momento do registo:**

- `labastro/experiments/Modelos_Solares_Extensao.pdf` — SHA-256 `da7d17ff2c15b9b324f7c6b361ef8315422e3ba38cddf11c923321d52166b9ca`

- `labastro/experiments/render_report.py` — SHA-256 `07830d16caf2aaefac76edcdb682a1c8b91ddf8b2e0ff133e38094bb9627d7e8`

- `labastro/experiments/discussion.md` — SHA-256 `dbbecde926772872f65459760bf0ca93f79841813e64cebc39d846dc20458d06`

- `labastro/experiments/results.csv` — SHA-256 `4ac98d25b85e760c8f0f64649f8758b2a5e465bba66c4b974a9a7d76295384f9`

- `labastro/experiments/convergence.csv` — SHA-256 `29d90d224faf28f2c146bb1e4a0518dbb6534c008ddbf9bd2a574814c2bad4d1`

- `labastro/experiments/sound_speed.csv` — SHA-256 `1e653b1ff66daddb22ac31cd95bcad3cf33ca12f42d6c5e4d3050105c8fd6e67`

- `labastro/experiments/p_modes.csv` — SHA-256 `49b031cd339492890c1a057d52614aaf07fdabd65a8e0194d1204187e9ac4b89`

- `labastro/experiments/initial_comparison.csv` — SHA-256 `24378aedb019bdcb4acf9d3ee9aef83cc207a53d3b762b3fef49edc6258ecfc6`

- `labastro/experiments/analyze.py` — SHA-256 `50b480d542218afc9c7237a594fb59b79d7f64d6071dd3b05df23a568ed6962e`

- `labastro/experiments/run.py` — SHA-256 `49c73cc8c34be249a0d579011ea4434bd3d32a0bec263e580d76a3977c96cf6b`

- `labastro/experiments/src/run_star_extras.f90` — SHA-256 `21928ab29ba748ce3b0c2a3418fea3b60faf05b40f1db23add1f403213f880cf`

- `labastro/experiments/data/gyre_scan_check.json` — SHA-256 `482e618d1fe2ccfb04d7de33d13daeada49a5b5f9f43d17d1bbd8750111fac3c`

- `labastro/experiments/data/campaign.json` — SHA-256 `dcdce97903e38879e56cc4237d0f44a0071b6cb687c6b07f791af8548ac698fb`

- `labastro/experiments/models/01_no_diffusion/run_20261204T165736Z_85002/solar.profile` — SHA-256 `e87b7a70bab45f7b72afec04f2bb84cf44b700e030dfad3e8528ceb44ecedc19`

- `labastro/experiments/models/01_no_diffusion/run_20261204T165736Z_85002/freqs_summary.txt` — SHA-256 `ac101a2a273f8993ee44a6442ec2ba5e26c8fea51275144ffdf57824f8e7f50d`

- `labastro/experiments/convergence/D_fine/run_20261204T165705Z_72786/solar.profile` — SHA-256 `161a0d303407e7019c590e6e197eaf7f738da27594fd69fe622277567ff926d7`

- `labastro/experiments/convergence/D_fine/run_20261204T165705Z_72786/freqs_summary.txt` — SHA-256 `ac1a40a536b4c669947a73f83da5d2fdf1a366c580698e5d6922f989479606d8`

- `labastro/experiments/README.md` — SHA-256 `f2d138d8767661b017f298dbddb1e63895430b3c8b8ebfe5ed01125fb0bba396`

- `labastro/test_results.csv` — SHA-256 `ffded80f4f5e6f5aab5c2411dd50837217af58bfd62e3cf82149b865d74b1f49`

- `labastro/Modelos_Solares.pdf` — SHA-256 `976e711f48a6ad5fbbda3bc8793ac19dcb817ac2ebf5816549a47d2111239cc1`

## AST-20261205T122823-bb8533 — Extensão solar: relatório didático e progressivo dos quatro modelos

**Registo:** 2026-12-05T12:28:23+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Explicitar a origem concreta dos parâmetros e a motivação física de cada experiência em relação ao objetivo do guião: prever modos p e a grande separação antes da observação GOLF.

**Método e parâmetros:** Reorganização integral N→D→R→M, com as sete experiências de diferenças finitas, matrizes jacobianas, primeira correção de N, calibração final, hipóteses e valores da literatura (Vinyoles, Paxton, Verma, Gallet–Bouvier, Heger e Spruit). Explicação do vínculo entre c(r), composição, separações acústicas e kernels rotacionais; quatro gráficos individuais novos derivados das execuções existentes, comparação apenas no final. Preservada a versão anterior em results/solar_experiments/archive_report_v1.

**Resultado e limitações:** PDF de 21 páginas gerado e verificado por extração de texto e inspeção visual das páginas. Cópias no root e labastro idênticas. Verificados hashes anteriores de 12 ficheiros de resultados/configuração. Não foram efetuadas novas evoluções MESA, buscas GYRE nem ajustados parâmetros de rotação e campo. D continua a referência recomendada para a estrutura e Δν, M para o teste do desdobramento; convergência do transporte magnético permanece por demonstrar.

**Impacto no artigo:** A narrativa distingue os valores de partida exploratórios da calibração por Newton e das prescrições físicas publicadas; a conclusão sobre o transporte magnético é restrita ao acoplamento angular e não a uma melhoria sísmica demonstrada da estrutura.

**Ficheiros no momento do registo:**

- `labastro/experiments/relatorio_didatico.md` — SHA-256 `64aa2574523ebe43d7c481b4c699144ffa00ec094e053ada1c0d50751d922002`

- `labastro/experiments/render_report.py` — SHA-256 `2d9cf3a1b5a0bf8b793a548b308515d4b638c98da0d4d9ec8fc59907b39a274a`

- `labastro/experiments/README.md` — SHA-256 `8dca97915dcba0df4c08d7783370fdbfcd754b7f029a083018ad7bbb93b2b553`

- `labastro/experiments/Modelos_Solares_Extensao.pdf` — SHA-256 `b3a44a46a16ae87c4442d70b13f9429a036d12b4a442618458b76ade1f25aafb`

- `Modelos_Solares_Extensao.pdf` — SHA-256 `b3a44a46a16ae87c4442d70b13f9429a036d12b4a442618458b76ade1f25aafb`

- `labastro/experiments/figures/modelo_N.png` — SHA-256 `9bf5fdcbc63fbdc904f482253b135eaea3b033a1cfadcdf4992dbdc27f1cdc30`

- `labastro/experiments/figures/modelo_D.png` — SHA-256 `847b5934ec05e497461626b4b68076a00a170a00147dc933af9c0866b0f72c44`

- `labastro/experiments/figures/modelo_R.png` — SHA-256 `3d9eeb7235fa3a05a6491b32ba1714b935ec0d275bb952c933665c9528925286`

- `labastro/experiments/figures/modelo_M.png` — SHA-256 `b9fd2fec03574e5af8d0fa9d85034f2af1853416ce94ed7a0efe5032c5e9e736`

- `labastro/experiments/data/calibration_trials.csv` — SHA-256 `1979042b92981c8614cf82f61c5b94ae44009d2eb6d126d2c6aa767669c340f5`

- `labastro/experiments/data/N_jacobian.json` — SHA-256 `4017622a88ece2f5abcf2c20a923df08fa82f49882c11d46a0adcafe47e9260d`

- `labastro/experiments/data/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `labastro/experiments/results.csv` — SHA-256 `4ac98d25b85e760c8f0f64649f8758b2a5e465bba66c4b974a9a7d76295384f9`

- `labastro/experiments/convergence.csv` — SHA-256 `29d90d224faf28f2c146bb1e4a0518dbb6534c008ddbf9bd2a574814c2bad4d1`

- `labastro/experiments/p_modes.csv` — SHA-256 `49b031cd339492890c1a057d52614aaf07fdabd65a8e0194d1204187e9ac4b89`

- `results/solar_experiments/archive_report_v1/Modelos_Solares_Extensao.pdf` — SHA-256 `da7d17ff2c15b9b324f7c6b361ef8315422e3ba38cddf11c923321d52166b9ca`

## AST-20261206T154116-f86f8e — Auditoria científica prévia à seleção de extensões heliossísmicas

**Registo:** 2026-12-06T15:41:16+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Distinguir calibração, seleção de modelo, previsões e validação independente antes de aprovar experiências adicionais.

**Método e parâmetros:** Inspeção sem novas evoluções MESA ou buscas GYRE: guião, inlists e defaults r24.08.1, resultados arquivados dos cinco ensaios e N/D/R/M, calibração Newton, relatório, GUIDE, catálogos BiSON com MD5 verificado, artigos originais. Verificação de contraste r02 entre D e D fina nos 11 pontos BiSON existentes, interpolando à frequência observada.

**Resultado e limitações:** N/D satisfazem as tolerâncias clássicas, R/M não satisfazem Z/X; falta AGSS09 calibrado. D fina vs D: RMS r02=7,75e-5, RMS de frequências=1,42 µHz e de c=0,102%; rotação/magnetismo não resolvidos em estrutura. Basu foi usado na seleção GS98, não no objetivo Newton; não é validação cega da seleção. GOLF ainda sem catálogo de ajustes próprio. Estratégia proposta, pendente de aprovação: fatorial composição/difusão calibrado, razões de separação como teste do núcleo, glitch da base convectiva condicionado a testes sintéticos e convergência. Idade exige família com idade livre; Y por glitch exige calibração independente e EOS; densidade invertida exige tabela de dados com proveniência; neutrinos exigem taxas por ramo verificadas. Não se implementou nenhuma extensão.

**Impacto no artigo:** Manter a Fase I GOLF e distinguir modelos exploratórios dos calibrados. Atualizar artigo apenas após aprovação da estratégia e novos resultados; nenhum teste adicional pode ser apresentado como concluído. Não tratar os diagnósticos derivados das mesmas frequências como observações independentes.

**Ficheiros no momento do registo:**

- `student_project-package_26-27/Astrophysics_Laboratory_Project_Guide_2026-2027.pdf` — SHA-256 `145020e9f441ae7e0fa5588d390d7655ee7f73f20f20330d48619c54756d50f3`

- `GUIDE.md` — SHA-256 `601803da836f2edb871a015ab2855dc9eea71d7cbc661d5ac97f9a6b4d37c600`

- `report/main.tex` — SHA-256 `2975b56a323db211ac42a619655080de84a66376b20d984650ea1a83196e289c`

- `labastro/test_results.csv` — SHA-256 `ffded80f4f5e6f5aab5c2411dd50837217af58bfd62e3cf82149b865d74b1f49`

- `labastro/experiments/initial_comparison.csv` — SHA-256 `24378aedb019bdcb4acf9d3ee9aef83cc207a53d3b762b3fef49edc6258ecfc6`

- `labastro/experiments/results.csv` — SHA-256 `4ac98d25b85e760c8f0f64649f8758b2a5e465bba66c4b974a9a7d76295384f9`

- `labastro/experiments/convergence.csv` — SHA-256 `29d90d224faf28f2c146bb1e4a0518dbb6534c008ddbf9bd2a574814c2bad4d1`

- `labastro/experiments/models/02_diffusion/run_20261204T164908Z_72786/freqs_summary.txt` — SHA-256 `9ae4cbf5ced41ff663a410e2de5044d811099b6ca0257d1561488e29574f55de`

- `labastro/experiments/convergence/D_fine/run_20261204T165705Z_72786/freqs_summary.txt` — SHA-256 `ac1a40a536b4c669947a73f83da5d2fdf1a366c580698e5d6922f989479606d8`

- `labastro/experiments/data/bison_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `scripts/solar_calibration.py` — SHA-256 `6238059b57331b2800e8d8af72b225f346a3ba4ed21059ef723fd608d88939d3`

- `labastro/experiments/analyze.py` — SHA-256 `50b480d542218afc9c7237a594fb59b79d7f64d6071dd3b05df23a568ed6962e`

- `labastro/experiments/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `baseres/sun/dados/README.md` — SHA-256 `cb82bd9e68effe649a19af94edb89efd71b734ce41347519e3ee19cd9808a11e`

- `report/data/golf_diagnostics.json` — SHA-256 `b73846ec9d736a1d7aeb756db35b4a9d0080b689bf1306dbbf340caff317eded`

## AST-20261206T160307-b9da7b — Checklist incremental de execução científica

**Registo:** 2026-12-06T16:03:07+00:00 · **Tipo:** method · **Estado:** completed

**Motivo:** Converter o plano inicial e a auditoria de 6 de dezembro numa sequência de tarefas executáveis, com o enunciado completo antes das extensões.

**Método e parâmetros:** Revisão do GUIDE, do guião da cadeira, dos cinco modelos exploratórios, campanha N/D/R/M, diagnósticos GOLF, referências e artigo. Criação do TODO.md com tarefas numeradas, estados comprovados, dependências, critérios de aceitação e decisões condicionais; GUIDE preservado como referência metodológica.

**Resultado e limitações:** Roteiro em seis secções: trabalho obrigatório, calibração fatorial e convergência, razões e superfície, glitches ou opacidade, rotação e neutrinos condicionados, fecho e entrega. A inferência autónoma de idade ou hélio não é requisito do desenho principal. Não foram efetuadas novas evoluções ou ajustes.

**Impacto no artigo:** A primeira versão completa deve cumprir o enunciado; integrar os resultados de cada iteração nas secções científicas, com observáveis de calibração e validação explicitamente separados.

**Ficheiros no momento do registo:**

- `TODO.md` — SHA-256 `b985afd8783d69580f153d4d185880642b08dfda6a1417a42fdc6cc473c2ed9e`

- `GUIDE.md` — SHA-256 `163056c054901191a39d6d7338d788c19a8cb6d504b41270bfc2f65555ee89c5`

- `student_project-package_26-27/Astrophysics_Laboratory_Project_Guide_2026-2027.pdf` — SHA-256 `145020e9f441ae7e0fa5588d390d7655ee7f73f20f20330d48619c54756d50f3`

- `labastro/test_results.csv` — SHA-256 `ffded80f4f5e6f5aab5c2411dd50837217af58bfd62e3cf82149b865d74b1f49`

- `labastro/experiments/results.csv` — SHA-256 `4ac98d25b85e760c8f0f64649f8758b2a5e465bba66c4b974a9a7d76295384f9`

- `labastro/experiments/convergence.csv` — SHA-256 `29d90d224faf28f2c146bb1e4a0518dbb6534c008ddbf9bd2a574814c2bad4d1`

- `report/data/golf_diagnostics.json` — SHA-256 `b73846ec9d736a1d7aeb756db35b4a9d0080b689bf1306dbbf340caff317eded`

- `report/main.tex` — SHA-256 `2975b56a323db211ac42a619655080de84a66376b20d984650ea1a83196e289c`

## AST-20261206T163336-b7236d — Separação de Astrolab em meta, exp e sism; teste inicial de Sism

**Registo:** 2026-12-06T16:33:36+00:00 · **Tipo:** software · **Estado:** completed

**Motivo:** Manter o desenvolvimento experimental separado da versão de entrega editada manualmente pelo utilizador, preservando todos os resultados e documentação anteriores.

**Método e parâmetros:** Migração de código, modelos e resultados para exp; guias, regras dos agentes, bibliografia, dados originais, logs e artigo para meta. Instalação MESA e venv deslocadas fisicamente para meta com atalhos para preservar os caminhos de ligação dos binários. Atualização dos caminhos dos scripts e da regra Git, que exclui tudo exceto sism. Sism criado exclusivamente a partir do exemplo solar original da cadeira: GS98, M=1, Y0=0,28, Z0=0,02, idade 4,57 Gyr; sem calibração nem novas prescrições. Teste isolado de 20 modelos, 4 threads, inlists originais e GYRE 50–8000 µHz.

**Resultado e limitações:** Teste concluído com código zero: terminação MESA max_model_number, modelo final 20, exportação solar.mesa, GYRE 146 frequências (l=0:36, l=1:37, l=2:36, l=3:37). Resultados do teste arquivados em meta/logs/sism-smoke-20261206. Exp status confirma instalação funcional e resultados anteriores; hashes de seis tabelas científicas inalterados. A configuração principal de Sism conserva a evolução integral para 4,57 Gyr, que não foi novamente executada neste teste. Só os ficheiros de sism são elegíveis para Git; não houve commit nem publicação. Não sincronizar sism automaticamente.

**Impacto no artigo:** Reorganização de ficheiros e verificação de ambiente, sem novos resultados científicos nem alteração dos modelos anteriores. Relatório separado em meta/report, referências de proveniência atualizadas. O teste Sism não representa o Sol atual.

**Ficheiros no momento do registo:**

- `meta/AGENTS.md` — SHA-256 `922424daf664305de80406801e30e16a05f35520198439897db3a3d5fcfb7bd8`

- `meta/README.md` — SHA-256 `b52afc2643bb65220abcd5b7ad9ce79a139608df4ae03d7f96e61d55efcbd110`

- `meta/TODO.md` — SHA-256 `be4636f635d44877d52e863caf6d403ba234a1d6f3ae89ef4a949f716f203ffd`

- `meta/GUIDE.md` — SHA-256 `1a65b679c20d7558edfb61acf268fe1e2a711ae6a484d90db609c2d780b8dbc0`

- `exp/scripts/project_log.py` — SHA-256 `aba617dedb47c3fc4f33fce7435bf96447fc79ff0e9e8be18a5490e2aea36cbe`

- `exp/scripts/setup-mesa.sh` — SHA-256 `23363051a9e0ce2f59db1ad24e36a03e5c3d7b559419bd15f037075d63b7c8a8`

- `exp/scripts/solar_calibration.py` — SHA-256 `9a9124bcc12f74d165b04ea17606a2b0578e17f63f5daa26b86b3a520e550c0d`

- `exp/scripts/render_intro_astrolab.py` — SHA-256 `717460c93f6b0ddf1e9e122019e8fb974b5e568bcde5c6d5e74c8f10d37444fb`

- `meta/report/generate_results.py` — SHA-256 `3a6fa7d2516d0ca4dbb96b81908906ae59462a56b230647e98fe120cc4a17f93`

- `meta/report/generate_golf_diagnostics.py` — SHA-256 `d7c9db53613c37a1a0471b6fa51639b1e37aa643032859cb24f2805907fb9897`

- `meta/report/package_source.py` — SHA-256 `a387520026d9b5fde593ae4072cf0b099f008b0f21c836aaba082ab3d22d87c7`

- `sism/inlist_project` — SHA-256 `e5cb56d682ee8abd0fd858a22b311b92bc6c87b04e16706fb5214b577672a942`

- `sism/gyre.in` — SHA-256 `63fc1448fbeaa60846b2c7069a3ae8000c30c6ddf530f9a2fa834f7bd4b6bc03`

- `sism/src/run_star_extras.f90` — SHA-256 `e57dcd4ba55ac0c52722614bbfdc6848fe5f05426f60251e42d892c0df5c2583`

- `sism/test.sh` — SHA-256 `a3727834aa2e4d500336ad0cf2c582ef878cf9c343a49237ca78bf7cbcf1f133`

- `sism/mesa-env.sh` — SHA-256 `2dfd1971b560c9b7c7aa2c263fd2de040cfc6225aae596239031457083197385`

- `sism/README.md` — SHA-256 `bc6f786b0570f5c409733b7f8bcaa0d346e75b7c6f16abf12a2f1269b76d60d0`

- `.gitignore` — SHA-256 `be6b5432620979889b9535e17806f43889951c26a441a1caeca31a51a3278242`

- `meta/logs/sism-smoke-20261206/inlist_project` — SHA-256 `336a20277145991b7fdeee98c417707333a400bd09986b8fc2ff02dc25b4698a`

- `meta/logs/sism-smoke-20261206/run.log` — SHA-256 `03aaabd3996f3d1b08ca3c8055abad7901de4b71d58f321281f991a932de1a83`

- `meta/logs/sism-smoke-20261206/LOGS/history.data` — SHA-256 `e3fecf2adbd37160e332f1cb932affe5d70a0151926edf96a8b64abefc3703a6`

- `meta/logs/sism-smoke-20261206/gyre.log` — SHA-256 `72007a9b9fc87829485ffcfb72eec4ce1af4ecf9c092977ee218b36c0194ffc1`

- `meta/logs/sism-smoke-20261206/freqs_summary.txt` — SHA-256 `053b28625f217a73056b42161abb45d653cfba5a67dc684931592ab8d4d8279b`

- `exp/labastro/test_results.csv` — SHA-256 `ffded80f4f5e6f5aab5c2411dd50837217af58bfd62e3cf82149b865d74b1f49`

- `exp/labastro/experiments/results.csv` — SHA-256 `4ac98d25b85e760c8f0f64649f8758b2a5e465bba66c4b974a9a7d76295384f9`

- `exp/labastro/experiments/convergence.csv` — SHA-256 `29d90d224faf28f2c146bb1e4a0518dbb6534c008ddbf9bd2a574814c2bad4d1`

## AST-20261207T102916-24c7ae — Verificação da qualidade e da atualidade dos dados GOLF e Basu

**Registo:** 2026-12-07T10:29:16+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Validar as observações do guião antes de comparar os modelos solares com as frequências e a estrutura sísmica.

**Método e parâmetros:** Confronto dos 183 dias GOLF (11-04 a 10-10-1996, 20 s) com a cronologia oficial do instrumento (https://www.ias.universite-paris-saclay.fr/golf/templates/operation/ope_chrone.html), o mínimo SILSO (https://www.sidc.be/SILSO/cyclesminmax) e Kosovichev e Zharkova (1998, doi:10.1038/30629). Inspeção das quatro séries: integridade, zeros, medianas e dispersão robusta diárias; FFT diária com remoção da média, razão de potência 0 < ν ≤ 200 / 2000 ≤ ν ≤ 3500 µHz; comparação de potência acústica da FFT integral normalizada pelo número de amostras válidas, excluindo dias com máscara na grelha temporal original. Consulta da recalibração GOLF de Appourchaux et al. (2018, doi:10.1051/0004-6361/201833535), catálogos BiSON de Broomhall et al. (2009, https://edata.bham.ac.uk/1569/) e Davies et al. (2014, https://edata.bham.ac.uk/1570/), e inversões de Basu et al. (2009, doi:10.1088/0004-637X/699/2/1403).

**Resultado e limitações:** A janela inclui o mínimo solar de agosto de 1996 (SILSO: 11,2 manchas em média suavizada), favorável a modos de Sol quieto. Em 09-07 ocorreu uma erupção associada ao primeiro sismo solar identificado por MDI; a exclusão experimental desse dia altera a potência na banda p em cerca de +0,22% na calib1-PM2, sem estabelecer desvio das frequências ou causalidade. Em 11-09 o GOLF sofreu um reset com desligamento da célula de sódio e perturbação térmica; a equipa aconselha rejeitar os 2–3 dias seguintes em trabalhos críticos. Na calib1 há 109 zeros comuns (8 a 11-09); na calib2-PM2 a razão diária de potência baixa/acústica atinge 3,438 a 12-09 contra mediana de 0,303. A exclusão de 11–14/09 aumenta a potência acústica normalizada da calib1-PM2 em 1,66%; a 15-09 também se deteta excesso de potência baixa, a investigar separadamente. A análise anterior já favorecia a calib1-PM2 pela menor contaminação de baixa frequência. Todos os ficheiros têm 790560 valores finitos; os zeros não demonstram por si só o duty cycle. Recomendação: manter os dados do guião, comparar ajuste de modos com e sem máscara de 11–14/09 (sem comprimir o tempo), testar 15/09 separadamente, e usar recalibração GOLF de 2018 para a mesma época, se acessível, e BiSON para validação instrumental independente. Não foram efetuados ajustes novos de frequências. Basu é uma inversão BiSON/MDI, não uma medição direta: a tabela local tem 37 raios entre 0,061949 e 0,95661 R_sun, erros relativos formais de 4,14e-5 a 1,80e-4, sem kernels ou covariâncias nem identificação inequívoca da inversão específica. Não se confirmou uma tabela moderna diretamente substituível; HMI/GONG oferecem frequências adicionais, mas exigem uma nova inversão para obter um perfil radial equivalente.

**Impacto no artigo:** Na metodologia, mencionar a verificação de proveniência e atividade solar: GOLF junto do mínimo de 1996, erupção/sismo solar de 9 de julho e perturbação térmica documentada de 11 de setembro, com evidência desta última nas séries. Documentar o tratamento e a sensibilidade das frequências a essas janelas apenas depois de executar os ajustes; confrontar o GOLF com BiSON e, se possível, a recalibração de 2018. Manter Basu (2009) para validar c(r), explicitando as limitações de resolução e covariância e distinguindo precisão formal de exatidão. BiSON e Basu partilham observações e não constituem validações estatisticamente independentes entre si.

**Ficheiros no momento do registo:**

- `meta/student_project-package_26-27/DataSeries/readme_data_golf.txt` — SHA-256 `058a064bbb988c9a584e9160237cb83d8d5b9267141796e914660dd0f8d9aa7d`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `meta/student_project-package_26-27/SoundSpeed/basu_09.txt` — SHA-256 `accb9f0df84adf868b139f4a2f746e10bd02cd56290f42b60fec7e270c30cb78`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `meta/baseres/sun/dados/BiSON_Davies2014.txt` — SHA-256 `74028237315d565771058730c88a92b2227feaaf8773a89a80b5d38a7009da36`

- `meta/report/data/golf_diagnostics.json` — SHA-256 `b73846ec9d736a1d7aeb756db35b4a9d0080b689bf1306dbbf340caff317eded`

## AST-20261207T110712-5da8e3 — Auditoria aprofundada da época observacional GOLF e protocolo de validação

**Registo:** 2026-12-07T11:07:12+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Caracterizar fontes de enviesamento antes do ajuste das frequências, separando atividade solar, efeitos instrumentais e efeito da janela temporal.

**Método e parâmetros:** Cruzamento dos 183 dias com a lista de operações SOHO (https://sohowww.nascom.nasa.gov/soc/soho_events/SOHO-Spacecraft-Events.pdf, p. 2), cronologias GOLF de modos, tensão e temporização (https://www.ias.universite-paris-saclay.fr/golf/templates/operation/ope_modes.html ; detectorcorrection.html ; timing_correction_chronology.html), lista de roll (https://space.umd.edu/pm/roll.html), catálogo GOES XRS de 1996 (https://www.ngdc.noaa.gov/stp/space-weather/solar-data/solar-features/solar-flares/x-rays/goes/xrs/goes-xrs-report_1996.txt) e fluxo F10.7 ajustado a 1 UA, 20:00 UT, Penticton (https://www.spaceweather.gc.ca/solar_flux_data/daily_flux_values/F107_1996_2007.txt). FFT de blocos diários de 4320 amostras e de 6 h (1080), média de cada bloco removida; D = potência em 0 < ν ≤ 200 / potência em 2000 ≤ ν ≤ 3500 µHz; potência acústica diária relativa à mediana de toda a série; correlação acústica PM1-PM2 = parte real da soma espectral cruzada nessa banda dividida pela raiz do produto das potências. Revisão da bibliografia original: Gabriel 1997 (10.1023/A:1004911408285), García 2005 (10.1051/0004-6361:20052779), Simoniello 2008 (10.1088/1742-6596/118/1/012088), Broomhall 2009 (frequências e correções, A&A 503 L1–L4), Jiménez-Reyes 2008 (10.1111/j.1365-2966.2008.13668.x), Stahn e Gizon 2008 (10.1007/s11207-008-9181-0), Howe 2015 (10.1093/mnras/stv2210), Salabert 2011 (10.1051/0004-6361/201015946), Basu 2009 (10.1088/0004-637X/699/2/1403).

**Resultado e limitações:** F10.7 ajustado: 183 dias sem falta, média 71,9055 sfu, mediana 70,7, intervalo 67,0–86,5; máximo 09/07; referência quiet Sun BiSON 64 sfu (ver Broomhall 2009, correção dependente de grau e frequência, não aplicar coeficiente universal). GOES: 250 registos na janela, 202 B, 39 C, 3 M, 1 X, 5 sem classe XRS; M3.6 a 22/04 (pico 04:43 UT, AR7958), M1.4 a 09/07 (02:04, AR7978), X2.6 a 09/07 (09:12, AR7978), M1.0 a 10/07 (03:31, AR7978). Nenhum registo GOES XRS entre 08 e 17/09 no catálogo consultado; F10.7 11–14/09: 68,5, 68,6, 68,1, 67,9 sfu, corroborando baixa atividade durante a falha. SOHO: 13/04 16:55 passagem a modo giroscópico (D=0,645 C1-PM2 vs mediana 0,160); 20/05 23:30 rotação programada 90 graus, retorno 21/05 18:45 segundo lista roll, D 21/05=4,363 C2-PM2 vs 0,303 mediano (C1-PM2=0,344); 11/09, manutenção roda 19:59, gestão momento 20:42 e station-keeping 23:15, sem atribuir causalidade ao reset. 15/09 01:35 entrada adicional na lista roll (sem duração); D=0,420 C1-PM2. Outros ajustes OBT 19/04, 25/06, 04/10; cronologia GOLF não regista salto temporal até 16/02/1997 e não regista ajuste HV dentro da janela. Dados brutos de perdas não conseguiram ser consultados integralmente. GOLF sempre blue wing por avaria de polarizadores; Gabriel 1997 refere calibração absoluta da velocidade da ordem de 20%, mas poucas limitações para frequências. C1-PM2: potência acústica 12, 13, 14/09=10,5%, 9,6%, 22,9% da mediana; correlação C1 PM1-PM2=0,102, -0,103, 0,654 (mediana 0,980), C2 preserva correlação >0,966 mas sofre diminuição de potência e deriva. Blocos 6 h: C1 correlação recupera para 0,94 a 14/09 18–24 h. Esta evidência local sustenta máscara predeterminada 11–14/09 inclusive, não prova ainda enviesamento das frequências. 08/07: D=4,571 C2-PM2, 0,445 C1-PM2, potência acústica C1-PM2=52,8% mediana; antecede X2.6, não atribuir ao sismo. 10/10 D=0,675 C1-PM2, sem causa documentada. Não excluir estes dias a priori; testar separadamente, sem seleção a posteriori pela concordância. Basu 2009 MDI-1 abrange 09/05/1996–25/04/1997; inclui BiSON contemporâneo de 360 dias e longo de 4752 dias corrigido para nível MDI, e testes com GOLF/IRIS alternativos. A tabela fornecida não identifica a variante exata; não afirmar independência absoluta de GOLF/BiSON. Basu demonstra forte sensibilidade a modos GOLF muito baixos controversos (n=3, l=0 cerca de 535,7 µHz); evitar identificações tentativas. BiSON contemporâneo de 40 s encontra-se disponível no portal https://bison.ph.bham.ac.uk/portal/timeseries (1985–2024, versão qualidade); catálogo de alta precisão Broomhall quiet Sun já local. Não realizado novo peakbagging.

**Impacto no artigo:** Usar C1-PM2 como primária, excluir 11–14/09 sem concatenar tempo (179 dias válidos de 183, antes de outras lacunas), manter a série integral como controlo e testar 15/09, 20–21/05 e 08–10/07 separadamente. Antes de observar resultados, fixar modos comuns seguros, método de ajuste e limiar de relevância; ajustar multipletos Lorentzianos assimétricos com ruído e janela espectral, usar controles com outras lacunas de igual duração e simulações emparelhadas de modos estocásticos com e sem máscara para covariância das diferenças. Testar hipótese de alteração nas frequências e separações face à distribuição nula de perdas normais; ausência de significância não prova equivalência. BiSON contemporâneo e tabela quiet Sun são referências diferentes: mesmo Sol implica realização compartilhada; aplicar correção/propagar atividade antes da comparação de alta precisão e não escolher a máscara por minimizar resíduos com BiSON. Descrever mínimo solar, acontecimentos e limitações blue-wing, calibração absoluta e visibilidades; relatar exclusivamente conclusões sustentadas pelos ajustes. C(r) de Basu é comparação estrutural com limitações de inversão e proveniência, não validação totalmente independente das frequências BiSON.

**Ficheiros no momento do registo:**

- `meta/student_project-package_26-27/DataSeries/readme_data_golf.txt` — SHA-256 `058a064bbb988c9a584e9160237cb83d8d5b9267141796e914660dd0f8d9aa7d`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `meta/student_project-package_26-27/SoundSpeed/basu_09.txt` — SHA-256 `accb9f0df84adf868b139f4a2f746e10bd02cd56290f42b60fec7e270c30cb78`

- `meta/baseres/sun/referencias.bib` — SHA-256 `a9d0e6d68ab6608bca227d0add9a02347a88e8a4f0dc97f59706a910d73c8016`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

## AST-20261210T111704-fb0855 — Guia de leitura dos dados MESA, GYRE e GOLF

**Registo:** 2026-12-10T11:17:04+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Explicar as unidades, a organização dos ficheiros e os parâmetros de execução a partir dos modelos GS98 e AGSS09 do utilizador.

**Método e parâmetros:** Leitura dos inlists, perfis, históricos, exportações e logs das duas execuções, confronto com defaults r24.08.1, guião e documentação GYRE 7.2.1, com cinco figuras calculadas de dados existentes. Comparação de Basu por interpolação linear nos seus raios, com resíduo relativo ao modelo. Verificação por SHA-256 da igualdade da estrutura GS98 com a exportação do espectro GYRE arquivado.

**Resultado e limitações:** Guia em Markdown com tabelas de exemplos reais e figuras verificadas. O AGSS09 executado usa mistura e opacidades AGSS09, com Y0=0,28 e Z0=0,02. A unidade absoluta dos ficheiros de velocidade GOLF permanece por confirmar. Não foram efetuadas novas evoluções MESA, buscas GYRE ou ajustes modais.

**Impacto no artigo:** Antes de interpretar a diferença entre GS98 e AGSS09, distinguir mistura e tabelas de opacidade de Y0 e Z0 efetivos e guardar a variante com as frações pretendidas. Os gráficos são de diagnóstico e o RMS depende do intervalo radial avaliado. Sem alteração à análise ou ao texto científico do artigo.

**Ficheiros no momento do registo:**

- `meta/GUIA_DADOS_MESA_GYRE.md` — SHA-256 `fbb3eaf441b24dca8d46d1a8694215cc6b86399510c6c7069d6544e34c6841d1`

- `meta/figuras_dados_mesa_gyre/01_evolucao.png` — SHA-256 `eccf5f7d4bde2877cd15f7b0bc3083f5bde4ca63db068f9efe8728ea538186c2`

- `meta/figuras_dados_mesa_gyre/02_estrutura.png` — SHA-256 `839ac865a5d178d8d8fc8738dddd99386bb17b16a76c9912bb9d4efd3e238062`

- `meta/figuras_dados_mesa_gyre/03_gyre_gs98.png` — SHA-256 `62c908d78a65299d2b0053754474dfa17e180af859f798c0336075d72823dcc4`

- `meta/figuras_dados_mesa_gyre/04_golf_series.png` — SHA-256 `0a31ee5dbfc7a0aacae79bf8389699ad2dd7e052e3aa6926fc0437fe7416740a`

- `meta/figuras_dados_mesa_gyre/05_golf_espectro.png` — SHA-256 `65aef3ca9ed9d80c1a29a99340cf83de30bed1564cb1db96e0ef3e0439d33403`

- `sism/models/gs98/inlist_project` — SHA-256 `e5cb56d682ee8abd0fd858a22b311b92bc6c87b04e16706fb5214b577672a942`

- `sism/models/gs98/gyre.in` — SHA-256 `63fc1448fbeaa60846b2c7069a3ae8000c30c6ddf530f9a2fa834f7bd4b6bc03`

- `sism/models/gs98/run.log` — SHA-256 `dfc7e3db029fa3af8962d82de90202acc12ff4a021f7b4209e8ffc3913448fd8`

- `sism/models/gs98/LOGS/history.data` — SHA-256 `57cf4b0e32c8aadd2ec769525fd87d79bfce79e33086f7f438c196d6ff8398f8`

- `sism/models/gs98/LOGS/profile1.data` — SHA-256 `0d9d8d54d53854cb9b3d3e5914b47f2890bf59cde9c9ed4ed94641a0357b22bb`

- `sism/models/gs98/solar.profile` — SHA-256 `e334533a9e1e3261bf16c0fddd582515b84854b7d8e3fc1a2044b3e2c5f9aa51`

- `sism/models/gs98/solar.mesa` — SHA-256 `89b458ddc6dffabc2cee95fb4b8f001a517ad9f1d741e9989e3cff2f6d5031f1`

- `sism/models/agss09/inlist_project` — SHA-256 `84adea98e0d897cc82a2cb6e6fb03f9946ca50f3d6b62983bc698e423a30b272`

- `sism/models/agss09/gyre.in` — SHA-256 `63fc1448fbeaa60846b2c7069a3ae8000c30c6ddf530f9a2fa834f7bd4b6bc03`

- `sism/models/agss09/run.log` — SHA-256 `e5c977092a7bcf7a5875f098219013294c01bd618bbf8574c793d625ba58c7d7`

- `sism/models/agss09/LOGS/history.data` — SHA-256 `ad2c3faa7d0713e317320a02d29fa61280b0e1776793c3539cbc1384ed54253e`

- `sism/models/agss09/LOGS/profile1.data` — SHA-256 `094e96bb6a4f2e703bd1c77200da13cd3dee7802cce13a1b72f6949d9406e3c9`

- `sism/models/agss09/solar.profile` — SHA-256 `97b29ba12e1911eef5f6359592ae3a76f860c762a6845838114ebe6fc596af6e`

- `sism/models/agss09/solar.mesa` — SHA-256 `a27ed64c07277404b1130b7e96e3e49bc50515bb046963048e64b02f6cf9d374`

- `exp/work/solar/freqs_summary.txt` — SHA-256 `5f76c6b3aeda8899a806ebd04ea7cff79a75c1f297cbf26fe10e87f8001c4b02`

- `exp/work/solar/solar.mesa` — SHA-256 `89b458ddc6dffabc2cee95fb4b8f001a517ad9f1d741e9989e3cff2f6d5031f1`

- `meta/student_project-package_26-27/DataSeries/readme_data_golf.txt` — SHA-256 `058a064bbb988c9a584e9160237cb83d8d5b9267141796e914660dd0f8d9aa7d`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `meta/baseres/sun/dados/Basu2009_c.csv` — SHA-256 `a0fd14c97c8e87a3a0ab647da43649a4f6da4aee28aa6955f77c5fce04622a00`

## AST-20261210T112637-9c8fb9 — Edição PDF do guia de dados MESA e GYRE

**Registo:** 2026-12-10T11:26:37+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Disponibilizar o guia solicitado em PDF no diretório meta.

**Método e parâmetros:** Composição LaTeX a partir do guia e das figuras existentes, com fórmulas vetoriais. Compilação em Tectonic e verificação por renderização e extração de texto.

**Resultado e limitações:** PDF validado com 13 páginas, nove secções e cinco figuras. Trata-se de uma atualização de formato.

**Impacto no artigo:** O guia tem função didática. Esta edição não altera os resultados nem as escolhas científicas.

**Ficheiros no momento do registo:**

- `meta/GUIA_DADOS_MESA_GYRE.md` — SHA-256 `fbb3eaf441b24dca8d46d1a8694215cc6b86399510c6c7069d6544e34c6841d1`

- `meta/GUIA_DADOS_MESA_GYRE.pdf` — SHA-256 `f5902d42e8fb723c519a2b62c9c71990d4de2eb32d89314c24cce5012b4f4aed`

## AST-20261210T113631-41475c — Execução AGSS09 com frações iniciais revistas e atualização do guia

**Registo:** 2026-12-10T11:36:31+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** O AGSS09 anterior tinha mistura e opacidades AGSS09 e frações iniciais globais iguais à GS98.

**Método e parâmetros:** Nova evolução pré-sequência principal AGSS09 com Y0=0,2703 e Z0=0,0142, mantendo os restantes parâmetros. Execução isolada, validação pelo primeiro perfil e terminação, preservação da execução anterior, recálculo das figuras de evolução e estrutura e revisão do PDF.

**Resultado e limitações:** AGSS09 terminou em max_age aos 4,57 Gyr no passo 219, com 776 zonas. Primeiro perfil Y=0,2703 e Z=0,0142. T_eff=5834,17 K, L=1,11599 L_sun, R=1,03401 R_sun. PDF recompilado e verificado. O cálculo GYRE ilustrado continua a referir-se ao GS98.

**Impacto no artigo:** Usar apenas o AGSS09 corrigido para a comparação planeada. O modelo continua sem calibração solar. O artigo científico não foi revisto nesta intervenção.

**Ficheiros no momento do registo:**

- `meta/logs/agss09-composicao-anterior.mOdN6Q/inlist_project` — SHA-256 `84adea98e0d897cc82a2cb6e6fb03f9946ca50f3d6b62983bc698e423a30b272`

- `meta/logs/agss09-composicao-anterior.mOdN6Q/solar.profile` — SHA-256 `97b29ba12e1911eef5f6359592ae3a76f860c762a6845838114ebe6fc596af6e`

- `meta/logs/agss09-composicao-anterior.mOdN6Q/solar.mesa` — SHA-256 `a27ed64c07277404b1130b7e96e3e49bc50515bb046963048e64b02f6cf9d374`

- `sism/models/agss09/inlist_project` — SHA-256 `fe3a7b3e100415f0fd123ff8679f7788a447e12387c68e5de72ecb4cb533a982`

- `sism/models/agss09/run.log` — SHA-256 `9bada60d23102033ae6000f83f5a773c597f56d0800a7b10f14620771f7cfa6a`

- `sism/models/agss09/LOGS/history.data` — SHA-256 `581b22c20a934f2d0f21c15e1d336e27433caee5b2da0b07bacbde5a0617d5fa`

- `sism/models/agss09/LOGS/profile1.data` — SHA-256 `8c9233b5fb3e561d39738a6b974b907de9051623ea0ada950d8193b58244826f`

- `sism/models/agss09/solar.profile` — SHA-256 `093c3e00c62a095b21d88c9facd77fe8924cfe4f25eb8ce2f152ac80acf69ae1`

- `sism/models/agss09/solar.mesa` — SHA-256 `a9ad5beb9da2aff7a04b6ace78e5df20c3af06ee355bd687d88812fcc2b6430c`

- `meta/GUIA_DADOS_MESA_GYRE.pdf` — SHA-256 `18f55fcad593590235b6982c0138673a5c5897fbff5838cea409e791d0fb4bd3`

- `meta/figuras_dados_mesa_gyre/01_evolucao.png` — SHA-256 `7f59ee1638c1efa5a79d548b07a60199000344c2235c1ed967b3ef78995ea980`

- `meta/figuras_dados_mesa_gyre/02_estrutura.png` — SHA-256 `00a09f9ed70555deaad6d099f3c110d2a56a5998a15302a1ad8bbed46273188e`

## AST-20261211T233826-222267 — Um passo de calibração e duas continuações solares

**Registo:** 2026-12-11T23:38:26+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Separar a proximidade aos alvos solares do teste de rotação.

**Método e parâmetros:** MESA r24.08.1. Jacobiano local D0, DY, DZ, DA para L, R e Z/X. Em separado, reinício DA por 1 Myr, passos até 200 kyr, com e sem 430 nHz iniciais.

**Resultado e limitações:** Três terminações max_age. Newton aos 4,57 Gyr e par aos 4,571 Gyr. Um retry inicial recuperado na relaxação de Newton. O par não modela a evolução secular do momento angular.

**Impacto no artigo:** Distinguir a calibração clássica em uma iteração da experiência local de rotação.

**Ficheiros no momento do registo:**

- `exp/helio/evolve.py` — SHA-256 `9669d96d9be1a8f3cf0b61114642e2c24ce022eab1bb62bcdbf91c2e7f3580f6`

- `exp/scripts/solar_calibration.py` — SHA-256 `9a9124bcc12f74d165b04ea17606a2b0578e17f63f5daa26b86b3a520e550c0d`

- `exp/results/solar_experiments/calibration_trials.csv` — SHA-256 `1979042b92981c8614cf82f61c5b94ae44009d2eb6d126d2c6aa767669c340f5`

- `exp/results/solar_experiments/trials/DA/inlist` — SHA-256 `56a92592179662b1f444e78f314ac2e02e1204de2e66b2494b92412457699a97`

- `exp/results/solar_experiments/trials/DA/solar.mod` — SHA-256 `24b30d4313a79baf7ce73ab0f97de055f11346d95cfdb9e14a724dfa0b4a9be3`

- `exp/labastro/models/05_gs98_ref/inlist` — SHA-256 `c80057c31ce1e12214bfff414f18f4ada0083673ad1fc1ea80fe72b4f90226a3`

- `exp/results/labastro/auxiliary/build/star` — SHA-256 `1f0fd7732531a63c5deea7ea9d5ed9e1ca30510128472399828e85fb6532618c`

- `exp/helio/runs/Newton/inlist` — SHA-256 `1c620c93c1056ce10fe624372f79f6de301d8f719e3af8922decaa63786232e7`

- `exp/helio/runs/Newton/solar.mesa` — SHA-256 `ec94e513114e62792dc047dd710910918a8a61b8a0770b6618a1556777eda0dd`

- `exp/helio/runs/Newton/solar.mod` — SHA-256 `cae5f2ae089ceb2643e9039501a1265efed1ce26f17fa6cd63fc0d91ad4d36fd`

- `exp/helio/runs/Newton/solar.profile` — SHA-256 `6bb87b671ec0d0616a1c8ec1b49da48aeaff89687ccc4d28f6cbaffa1109c4cc`

- `exp/helio/runs/Newton/run.log` — SHA-256 `b22f813a223023ded110f91fae56a6e48a0e9c3d5fbc8249b11668cb3e8099aa`

- `exp/helio/runs/Newton/LOGS/history.data` — SHA-256 `40f59de5e95ed40d1f0c5a04f92c8a127427a65070c3722e099d9e0466deca92`

- `exp/helio/runs/static/inlist` — SHA-256 `cd11a55e4d86d46ce111c3ac4d41b8889049aee4313c1de122faef0ef45b2485`

- `exp/helio/runs/static/solar.mesa` — SHA-256 `021c5ad982d7dce19612da55b55f660af3dd53dff566984541c4327dc9a447ea`

- `exp/helio/runs/static/solar.mod` — SHA-256 `1ab4f99ee834f07134fbc4658102a37c3be8a492129bd1a4e8926c66931bacb5`

- `exp/helio/runs/static/solar.profile` — SHA-256 `a07ed9e62599161bfc97b51a5f6e41a948aaf40848fbc710176b750ab5faa317`

- `exp/helio/runs/static/run.log` — SHA-256 `a49474617fb942de428eaa97822a8092266aff7b0bbf4fcd6384f2973997298e`

- `exp/helio/runs/static/LOGS/history.data` — SHA-256 `82dfd08783a9bd4bbcab3dcea7ee19aa39373f2141ae99fc7502c182d73e3432`

- `exp/helio/runs/spin/inlist` — SHA-256 `abb834a2e9f9632c246da86018848bd4bc48e8bc896ee2732438f2d8e10b321a`

- `exp/helio/runs/spin/solar.mesa` — SHA-256 `b2e72474bf75d1f6985377dfcd17337fa1e0be13d7b31a2052ca4c2efff05b32`

- `exp/helio/runs/spin/solar.mod` — SHA-256 `1f593394b81194a51f0ebfcea78d4aba10d21c2cf894b90f6111694f7dbeba72`

- `exp/helio/runs/spin/solar.profile` — SHA-256 `27603a2a9c9effd2ba6833d37c71731cb0c4b700989b8863de701980cbf2e802`

- `exp/helio/runs/spin/run.log` — SHA-256 `f1a307850fc09f09d315fd08d83bae23afb6a76df782cb31a10d38f84dd966b8`

- `exp/helio/runs/spin/LOGS/history.data` — SHA-256 `0cf3de57cbcccb225128d2e35d506602034a8f5b6ba80b5e168b1afac4ac3e2c`

## AST-20261211T233826-f73816 — Verificação inicial da ordem dipolar

**Registo:** 2026-12-11T23:38:26+00:00 · **Tipo:** software · **Estado:** failed

**Motivo:** Evitar trocas de ordens entre teoria e dados.

**Método e parâmetros:** Comparação das colunas n_p, n_g e n_pg no primeiro espectro estático.

**Resultado e limitações:** A asserção de igualdade universal n_p=n_pg falhou. Para grau 1 nesta banda n_pg=n_p+1. A execução GYRE terminou.

**Impacto no artigo:** Emparelhar pelo n_pg e verificar a continuidade das cristas.

**Ficheiros no momento do registo:**

- `exp/helio/runs/first_check/modes.py` — SHA-256 `9e412f90855c8a88f4df7de8fce8ed998eb206e8d3cabef59f7c988b7d2e9874`

- `exp/helio/runs/first_check/static/freqs_summary.txt` — SHA-256 `50782468c061f6628f08fb65816a20631ce73d774790d463d6ac97c26eaf28e7`

- `exp/helio/runs/first_check/static/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/runs/first_check/static/gyre.log` — SHA-256 `4f7cd9cef2891114a652473afa9ecfe9820d21525143bbed40cc3c14c88e51f5`

- `exp/helio/runs/first_check/static/solar.mesa` — SHA-256 `021c5ad982d7dce19612da55b55f660af3dd53dff566984541c4327dc9a447ea`

## AST-20261211T234132-0fdf99 — Espectros GS98, AGSS09 e rotação a estrutura fixa

**Registo:** 2026-12-11T23:41:32+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Distinguir as frequências centrais dos termos ímpares em m e testar a sensibilidade ao interior.

**Método e parâmetros:** GYRE 7.2.1, JCD, GL6, 1550 a 4100 microHz, 500 pontos e repetição a 1000 no controlo. Multipletos pela integral dfreq_rot. Perfil uniforme de 430 nHz e contraste adicional de 430 abaixo de 0,2R.

**Resultado e limitações:** 74 modos no par, sem falhas de ordem. Verificação de n_pg para dipolos corrigida após AST-20261211T233826-f73816. Modelo spin prevê 426,2 a 428,4 nHz siderais nos não radiais selecionados.

**Impacto no artigo:** Apresentar a rotação interna rápida como hipótese de sensibilidade. Diferenciar períodos sinódicos e siderais.

**Ficheiros no momento do registo:**

- `exp/helio/modes.py` — SHA-256 `58994de3ca9fb5feea87628117353759be77c23d5e30b4f2b85036a6d88ac370`

- `exp/results/solar_experiments/rotation_smoke_4/gyre.in` — SHA-256 `455a7e2cbca3ed85104586b6b773d8a5f8befc899516acc9c2d960dc433bd1f3`

- `exp/helio/runs/modes/A/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/runs/modes/DA/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/runs/modes/G/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/runs/modes/Newton/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/runs/modes/core/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/runs/modes/fine/gyre.in` — SHA-256 `7bc8fecc3ded3deae82ac9c2396c8a832a697ae54feede4a0c7a1b07cb1135a5`

- `exp/helio/runs/modes/rigid/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/runs/modes/spin/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/runs/modes/static/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/runs/modes/A/solar.mesa` — SHA-256 `7cba86c0365f5f4980b19841c16b5a7945a730d236411fb25ba1507e44461bac`

- `exp/helio/runs/modes/DA/solar.mesa` — SHA-256 `4eccb9735d5cac6785b0ad54335402206993c5b43d5af9612db1ced48bfc82ae`

- `exp/helio/runs/modes/G/solar.mesa` — SHA-256 `af02dd5e97cc26ac773c591d970211f3f66b2b27c4bf35dcef873fe68596d470`

- `exp/helio/runs/modes/Newton/solar.mesa` — SHA-256 `ec94e513114e62792dc047dd710910918a8a61b8a0770b6618a1556777eda0dd`

- `exp/helio/runs/modes/core/solar.mesa` — SHA-256 `394ba857d93b615ea228ab2ab85eff914ec40ac2fe838aace66ef701c349fa21`

- `exp/helio/runs/modes/fine/solar.mesa` — SHA-256 `021c5ad982d7dce19612da55b55f660af3dd53dff566984541c4327dc9a447ea`

- `exp/helio/runs/modes/rigid/solar.mesa` — SHA-256 `e347f653a14e1677a34e80526d3813be05d38adfab894b5f6a552d269029934e`

- `exp/helio/runs/modes/spin/solar.mesa` — SHA-256 `b2e72474bf75d1f6985377dfcd17337fa1e0be13d7b31a2052ca4c2efff05b32`

- `exp/helio/runs/modes/static/solar.mesa` — SHA-256 `021c5ad982d7dce19612da55b55f660af3dd53dff566984541c4327dc9a447ea`

- `exp/helio/runs/modes/A/freqs_summary.txt` — SHA-256 `019020e02277f5f2d12b80a8d1ae90710c901bd221aa1217f3c0c45d18ad2daa`

- `exp/helio/runs/modes/DA/freqs_summary.txt` — SHA-256 `c770fce9148206ece33265ebf5d24e710db6d19f6399aaa9534ba59201de7a47`

- `exp/helio/runs/modes/G/freqs_summary.txt` — SHA-256 `9788e47e82f60b64dbe156b9213e1ea47accbf038396045c43249a690b80b75e`

- `exp/helio/runs/modes/Newton/freqs_summary.txt` — SHA-256 `8a7c98d26090ab69b9ec09fc604031c03d8c26a835220b614b9d0c1434e82a77`

- `exp/helio/runs/modes/core/freqs_summary.txt` — SHA-256 `4272d6adb63cc9141d0acb03b2a207ab9d4624daa87c0733ad160c32ba26077a`

- `exp/helio/runs/modes/fine/freqs_summary.txt` — SHA-256 `d9f942f3e205d85cca10454f119e5c841394eb217da1d98908b260f9e52364fd`

- `exp/helio/runs/modes/rigid/freqs_summary.txt` — SHA-256 `b074a36377f7ffedd9ddac1e7cc4c7fb036b45b509032335e55d42d4f6a8f67c`

- `exp/helio/runs/modes/spin/freqs_summary.txt` — SHA-256 `792e29908b7312a9efbc51f5ef65d7c6e6c76add117a8e9f2062042539580455`

- `exp/helio/runs/modes/static/freqs_summary.txt` — SHA-256 `50782468c061f6628f08fb65816a20631ce73d774790d463d6ac97c26eaf28e7`

- `exp/helio/runs/modes/A/gyre.log` — SHA-256 `6e2a7084a942b61e96a1c2f0fed11acb15be8b4564a88b01dc1c4ef4111f09b2`

- `exp/helio/runs/modes/DA/gyre.log` — SHA-256 `017e48a35a5965c2835159347008f10dcf935e1d4b638d46c99b817f55b57508`

- `exp/helio/runs/modes/G/gyre.log` — SHA-256 `b2796323eddce9611f75f575eaf6e2e1d0bb603d8d29cc57a534b429ab196b10`

- `exp/helio/runs/modes/Newton/gyre.log` — SHA-256 `a7f5453c05433b43c8319cce19448f11f91c7ccfaa3918a4757812f1e70aa3f7`

- `exp/helio/runs/modes/core/gyre.log` — SHA-256 `7a1185475ae247f8ed1406993c7c6b56f1e1c92a68c43336f68a88a895a140d7`

- `exp/helio/runs/modes/fine/gyre.log` — SHA-256 `ff6c826b9697f57927475debf84f28f1d601f20512365802f1d2d2c89e637121`

- `exp/helio/runs/modes/rigid/gyre.log` — SHA-256 `033f7e0a909e949c17b782f5441861fb842d919710712b9a101986be31f4157a`

- `exp/helio/runs/modes/spin/gyre.log` — SHA-256 `2181e9e4d337e4807cd17939490a619d2f61bdffcff2ef3c2fab8ca869e13023`

- `exp/helio/runs/modes/static/gyre.log` — SHA-256 `7878250bcfb020f33ea789ca790bf4c56366099cdd3f8602d6249f21e3872fbb`

- `exp/labastro/models/01_agss09/run_20261202T163639Z_41550/inlist` — SHA-256 `2854b1636b797ac82b4808c9246e60502006262930641f29438e139f1b17a0f7`

- `exp/labastro/models/02_gs98/run_20261202T164329Z_41550/inlist` — SHA-256 `970f99e24cfc1e56946f71685c3a3c72697779fea99ff45584602361c832dfe1`

- `exp/labastro/models/01_agss09/run_20261202T163639Z_41550/solar.mesa` — SHA-256 `7cba86c0365f5f4980b19841c16b5a7945a730d236411fb25ba1507e44461bac`

- `exp/labastro/models/02_gs98/run_20261202T164329Z_41550/solar.mesa` — SHA-256 `af02dd5e97cc26ac773c591d970211f3f66b2b27c4bf35dcef873fe68596d470`

- `exp/labastro/models/01_agss09/run_20261202T163639Z_41550/solar.profile` — SHA-256 `cba881f9536b1858b3eb4c9dd6d9823adbe98716fa8b3af2b9826cf7b7aff426`

- `exp/labastro/models/02_gs98/run_20261202T164329Z_41550/solar.profile` — SHA-256 `7308d55f3025b118d520bc6ebd1a9dc0429fa3fcd3f492ca5213d36096ef71e4`

- `exp/labastro/models/01_agss09/run_20261202T163639Z_41550/LOGS/history.data` — SHA-256 `a5aac67f0aeebb8df33fb8bc78b3ae07feaf6c6df9cdb3a83d3a31638b7e49ac`

- `exp/labastro/models/02_gs98/run_20261202T164329Z_41550/LOGS/history.data` — SHA-256 `a7ff48a4fee762b3b4b65ab25f3e6559ddc99d0dff2b6679ea97d5f89456299e`

- `exp/results/solar_experiments/trials/DA/solar.mesa` — SHA-256 `4eccb9735d5cac6785b0ad54335402206993c5b43d5af9612db1ced48bfc82ae`

- `exp/results/solar_experiments/trials/DA/solar.profile` — SHA-256 `05e6f7500b30b0e05360214c09f26bbd5426fd4224056c943da9692f895b15ab`

- `exp/results/solar_experiments/trials/DA/LOGS/history.data` — SHA-256 `48735899f97140cef1c56a0f9437e500f892526bc5c1b464369daa4866edf821`

- `meta/.local/mesa-24.08.1/gyre/gyre/src/mode/wave_m.fypp` — SHA-256 `45f6a7f08ad9593c65e176ad5533267982837fbb58e86ec8a8ca515c0cfd17ef`

## AST-20261211T234132-073918 — GOLF de 1996, calibração, mascaramento e ajuste conjunto

**Registo:** 2026-12-11T23:41:32+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Testar a influência da perturbação e distinguir calibração de exclusão.

**Método e parâmetros:** Quatro séries originais, estatística de precisão decimal, correlação na banda p, FFT normalizada, 18 pares e 43 cortes de controlo. Comparar setembro completo e 11 a 14 inclusive sem comprimir o tempo.

**Resultado e limitações:** Precisão de C1 muda apenas de 11 a 15 de setembro. A origem dos valores não fica determinada. Corte de quatro dias muda o splitting em +0,346 nHz. RMS dos deslocamentos 10,89 nHz, abaixo dos 43 controlos.

**Impacto no artigo:** Distinguir sensibilidade de viés e evitar somar as quatro séries como experiências independentes.

**Ficheiros no momento do registo:**

- `exp/helio/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `meta/student_project-package_26-27/DataSeries/readme_data_golf.txt` — SHA-256 `058a064bbb988c9a584e9160237cb83d8d5b9267141796e914660dd0f8d9aa7d`

- `meta/baseres/sun/dados/GOLF_Lazrek1997.csv` — SHA-256 `3315a84fa8e1eea2cb831f3446a38d073b05dbc0405b753cfc03d17f53d1522d`

- `exp/helio/obs/audit.csv` — SHA-256 `6cb85c9cebbb637b00007092e6080243ef839a379066ec21470823b0d5c974de`

- `exp/helio/obs/catalog.csv` — SHA-256 `cdab824a89c7d6753ae27b0bb45726799d5511113b58fbb6f04cb19e2cebde93`

- `exp/helio/obs/common.csv` — SHA-256 `5e9a2519af8b4627d8b9d3f94f0099851febdb23ac65b3164e80b205aaa33394`

- `exp/helio/obs/days.csv` — SHA-256 `998d7cafa054a9557fc837b770700b0c05dd3f4c8f8e4c5640f8d8235fcf3e01`

- `exp/helio/obs/fits.csv` — SHA-256 `77147cc5ba61705d9fbed973348d10301d7c3d0ed79143db9b65076eb94514d4`

- `exp/helio/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/helio/obs/primary.npz` — SHA-256 `75666614bf55a5becae42617fb7aa3d19f45357ba8ba697e144f9f2d9222e4f5`

## AST-20261211T234132-da21f1 — Recuperação sintética e degenerescência entre rotação central e exterior

**Registo:** 2026-12-11T23:41:32+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Quantificar erros de realização e desafiar a interpretação da rotação.

**Método e parâmetros:** 300 simulações em cada hipótese de 0 e 400 nHz, semente 20261211, lacuna em bandas complexas. Testes por grau, largura e perfil em duas zonas.

**Resultado e limitações:** Dispersão de 12,3 nHz a 400 nHz. Nenhuma simulação nula atinge a melhoria observada. Larguras independentes dão 371 nHz. Contraste interno mal determinado.

**Impacto no artigo:** Não usar o erro de recuperação como erro total, nem inferir rotação do núcleo.

**Ficheiros no momento do registo:**

- `exp/helio/robust.py` — SHA-256 `81ab21f38fd44c89ecf9167f521a38d10e1be05eb8f91c49a216cb28fbd5e450`

- `exp/helio/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/helio/obs/primary.npz` — SHA-256 `75666614bf55a5becae42617fb7aa3d19f45357ba8ba697e144f9f2d9222e4f5`

- `exp/helio/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/helio/obs/mc.csv` — SHA-256 `750090a5d56612000ec2084b6fa56565c15dfd86a3ee71294b3cedfe3ee20bfb`

- `exp/helio/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/helio/obs/sensitivity.csv` — SHA-256 `2104c8a5620975b56ade4648477226702fc9154182f69475711d8c7d0ed7a9fd`

- `exp/helio/runs/modes/rigid/freqs_summary.txt` — SHA-256 `b074a36377f7ffedd9ddac1e7cc4c7fb036b45b509032335e55d42d4f6a8f67c`

- `exp/helio/runs/modes/core/freqs_summary.txt` — SHA-256 `4272d6adb63cc9141d0acb03b2a207ab9d4624daa87c0733ad160c32ba26077a`

## AST-20261211T235237-0aaa76 — Passo temporal e malha no MESA

**Registo:** 2026-12-11T23:52:37+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Testar a estabilidade do desdobramento e da grande separação.

**Método e parâmetros:** Repetir o par de continuações com passos até 100 kyr. Evoluir N com mesh_delta_coeff 0,7 e passos até 50 Myr. Voltar a calcular todos os respetivos modos.

**Resultado e limitações:** Três execuções max_age. Mudança do efeito estrutural inferior a 0,041 nHz no par. A grande separação de N muda 0,091 microHz e a malha passa de 768 para 1098 zonas. Não separa malha e tempo. Primeira agregação prematura interrompida enquanto o último GYRE decorria, parcial preservado, agregação repetida após conclusão.

**Impacto no artigo:** Secções 8 e 10. Evitar converter estabilidade de pesquisa em convergência física.

**Ficheiros no momento do registo:**

- `exp/helio/refine.py` — SHA-256 `6257b1bdf562e5f70bbc2f965cfc04da260f6973b4fdd4a52d0e27b5c8b79b5c`

- `exp/helio/modes.py` — SHA-256 `bc56e692e7b05ebc1fecf6fd18a1e761e3f841fa55ae7c48f7d74cf5ff21d9ba`

- `exp/helio/evolve.py` — SHA-256 `9669d96d9be1a8f3cf0b61114642e2c24ce022eab1bb62bcdbf91c2e7f3580f6`

- `exp/helio/runs/Newton/inlist` — SHA-256 `1c620c93c1056ce10fe624372f79f6de301d8f719e3af8922decaa63786232e7`

- `exp/helio/runs/static/inlist` — SHA-256 `cd11a55e4d86d46ce111c3ac4d41b8889049aee4313c1de122faef0ef45b2485`

- `exp/helio/runs/spin/inlist` — SHA-256 `abb834a2e9f9632c246da86018848bd4bc48e8bc896ee2732438f2d8e10b321a`

- `exp/helio/runs/first_check/partial/covariance.csv` — SHA-256 `fc89d8f39e1eabaac5d1423108aa6e47b2d38ec084e507ceb85ed951bc5a2bba`

- `exp/helio/runs/refined/static/inlist` — SHA-256 `9907c91ff3bb7eb81f2be44042a7a20b498cb698fba9d2c18e3663cdae980c06`

- `exp/helio/runs/refined/static/run.log` — SHA-256 `6fc449eb51123c0c755246ed9e81bfae12834f572bb0a14360bc5aaeb4817760`

- `exp/helio/runs/refined/static/solar.mesa` — SHA-256 `62074192e74f078c55bf13b58716c81d3d634153cd6665cd97e9fad1e6010bbe`

- `exp/helio/runs/refined/static/solar.profile` — SHA-256 `e31d44da73ba58d5465c5db9b883680d7c9315a844e35e5c49d9e85448f6d8dd`

- `exp/helio/runs/refined/static/LOGS/history.data` — SHA-256 `b31e3ba7b0b52bd197ff54e798bad927288a7b1991f4a9ef6e295f42a620e9e6`

- `exp/helio/runs/refined/static/solar.mod` — SHA-256 `dda967d1ca1177926546d70cb9d864ec19a419f0216fb1c092431e629cbcb741`

- `exp/helio/runs/refined/spin/inlist` — SHA-256 `87565347fee4b3908bbc6ce4ffc49031a2d9fcbaae7b200516623bd928c3b8cb`

- `exp/helio/runs/refined/spin/run.log` — SHA-256 `05cb600f84c0349f9b30f4a13ea8694a91ebfe976bc176bc326f5902090c8715`

- `exp/helio/runs/refined/spin/solar.mesa` — SHA-256 `5e7b4aff76c26508483a275e2d573d63b9b0baf8cd0ee96bcec7991d3fc64547`

- `exp/helio/runs/refined/spin/solar.profile` — SHA-256 `61fe7e30de517770621f0777fe3c5f6093509332e2eb0ff590d6bd6f74fd20d8`

- `exp/helio/runs/refined/spin/LOGS/history.data` — SHA-256 `85675c39d98ec59a17323ebca55d7d4ebfc0a04db2ba6806d2722d7a7c6d0fcc`

- `exp/helio/runs/refined/spin/solar.mod` — SHA-256 `29f1b42b5873ca6d4872eccaf31bae3e5c620601ffc95fe7426a2e788909c2ea`

- `exp/helio/runs/refined/Newton/inlist` — SHA-256 `67e69d55839f6a414d46e0924566da5d5e6ad97892d659ab806e0cb7d5ffa61f`

- `exp/helio/runs/refined/Newton/run.log` — SHA-256 `f8d14803a8eae2238685d6f8627972ad89ebb04e0d9d8b536ebe99fe49c70b87`

- `exp/helio/runs/refined/Newton/solar.mesa` — SHA-256 `aebfba32617e96ff89eccf900305fb99427ee616b6fef7679639d2b2bfa3e06b`

- `exp/helio/runs/refined/Newton/solar.profile` — SHA-256 `86a5cfa0b5671d8aa361608b254cc47a48487eaceb2af604229b826bbb84d1ac`

- `exp/helio/runs/refined/Newton/LOGS/history.data` — SHA-256 `0e155e956f71fff62e75302490cdaeb725a01f784bfcccb180e6cd082b9e8ada`

- `exp/helio/runs/refined/Newton/solar.mod` — SHA-256 `e264c22462529cc1b432954426b59a79ce01163d10a2125c4e32926453953715`

- `exp/helio/runs/refined/modes/Newton/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/runs/refined/modes/spin/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/runs/refined/modes/static/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/runs/refined/modes/Newton/gyre.log` — SHA-256 `6a26678c46a7438a9c24858b2f6ebcef31138b2e80d17927f474b4c66f30de99`

- `exp/helio/runs/refined/modes/spin/gyre.log` — SHA-256 `580cb85ec7422bf925f1ec5f23d9d1ab58feb0854ec96768a183979db8779eef`

- `exp/helio/runs/refined/modes/static/gyre.log` — SHA-256 `335183004f930119346b463cf131024aff6e7a874f7ce3344d5bc1ae15442c86`

- `exp/helio/runs/refined/modes/Newton/freqs_summary.txt` — SHA-256 `8d3c718588c9bb5e3069d32cd68f2a2fca3463caf598f5b5c96d905565ad2079`

- `exp/helio/runs/refined/modes/spin/freqs_summary.txt` — SHA-256 `614dc6a30541c0990a88ee277eafd045a8ca238fa67e5625cd6e8aa1b1c397d7`

- `exp/helio/runs/refined/modes/static/freqs_summary.txt` — SHA-256 `007f041683056a3b091b29441a2666dd80ead6164583e08dffb7114c676f1c30`

## AST-20261211T235237-65fd3f — Escala acústica, frequências, separações e razões à mesma frequência

**Registo:** 2026-12-11T23:52:37+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Confrontar previsões em ordens comuns e verificar se os indicadores escolhem a mesma estrutura.

**Método e parâmetros:** Basu em 37 raios, grande separação de n=15 a 23, razões interpoladas por PCHIP, comparação com BiSON e Lazrek. Testes de Parseval, máscara, gradiente, recuperação, multipletos e covariância.

**Resultado e limitações:** GOLF radial 134,305 microHz. DA 134,689 e N 134,897. Embora N melhore o RMS de frequências, piora a inclinação. A minimiza o RMS de r02 no conjunto ensaiado sem evidência suficiente para ordenar abundâncias.

**Impacto no artigo:** Secções 1, 2, 5, 6, 8, 10 e 11. Separar teste de combinação de calibração e medida independente.

**Ficheiros no momento do registo:**

- `exp/helio/check.py` — SHA-256 `219434c3647152d1c305a91ae84a902a180278ca6554e0a3570b18759441e3a7`

- `exp/helio/compare.py` — SHA-256 `aab627406ad2458dfcd36e02450b8affdfd8d639518452ff7fab208bdd717224`

- `exp/helio/robust.py` — SHA-256 `81ab21f38fd44c89ecf9167f521a38d10e1be05eb8f91c49a216cb28fbd5e450`

- `exp/helio/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/helio/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/helio/obs/acf.csv` — SHA-256 `5484ff9f2499614e7b4cced62636944bc25219828dd742ace0b287d0f12d357c`

- `meta/baseres/sun/dados/Basu2009_c.csv` — SHA-256 `a0fd14c97c8e87a3a0ab647da43649a4f6da4aee28aa6955f77c5fce04622a00`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `meta/baseres/sun/dados/GOLF_Lazrek1997.csv` — SHA-256 `3315a84fa8e1eea2cb831f3446a38d073b05dbc0405b753cfc03d17f53d1522d`

- `meta/baseres/sun/dados/B16_estrutura.csv` — SHA-256 `d17f373501277e72b251d6c0b8a1f9cf9caf77cc9cb3b3895e869e1c8e781eb5`

- `meta/student_project-package_26-27/SoundSpeed/basu_09.txt` — SHA-256 `accb9f0df84adf868b139f4a2f746e10bd02cd56290f42b60fec7e270c30cb78`

- `exp/helio/results/covariance.csv` — SHA-256 `fc89d8f39e1eabaac5d1423108aa6e47b2d38ec084e507ceb85ed951bc5a2bba`

- `exp/helio/results/cuts.csv` — SHA-256 `fd4956e8abd75d1f12f2de10307c8439bcda3a08439f2f0935b75ee63db57765`

- `exp/helio/results/large.csv` — SHA-256 `c7c451a5f159cc012fffc20d153898c47178cc1387569366d3fa66bc16d3a693`

- `exp/helio/results/models.csv` — SHA-256 `8a7c6b1efdf8057622c7b6abb877c1182bd8f4a6c39479daba11ab9aec0fa2cc`

- `exp/helio/results/modes.csv` — SHA-256 `73daee5008454dfb5bab906d0dc5934da6c9c7f399fca0b7dc83530d7c6f79c6`

- `exp/helio/results/multiplets.csv` — SHA-256 `715f544139772e57f4116600d94c0003c6e519ff75244737e1c93d9a39e3be05`

- `exp/helio/results/numerics.csv` — SHA-256 `18e27df71408ea1c31780e65d825866b71afa1806033a0380cd2b080fc94c87c`

- `exp/helio/results/r02.csv` — SHA-256 `4cfbe716a82e90d1c202c7009b18ba24dd9d9255187fc6689eaa6e64dd9f686e`

- `exp/helio/results/sound.csv` — SHA-256 `51f1e59d6f873ed6433d5350ef221cb6887049ed34ebb33eb056e454a348c08b`

## AST-20261211T235237-b46e11 — Fontes sobre a operação do GOLF e ajustamento rotacional

**Registo:** 2026-12-11T23:52:37+00:00 · **Tipo:** bibliography · **Estado:** completed

**Motivo:** Verificar a cronologia, a convenção do referencial e o tratamento de componentes de disco integrado.

**Método e parâmetros:** Consultar Aerts et al. cap. 3, guião, fontes locais e cronologia IAS em https://www.ias.universite-paris-saclay.fr/golf/templates/operation/ope_chrone.html . Verificar as razões da tabela 2 de Salabert e os limites de Howe et al. 2023.

**Resultado e limitações:** A recomendação operacional é ponderar dois ou três dias após dia 11. García refere 48 horas e dia 12. Não se estabeleceu como os ficheiros distribuídos foram preenchidos. Registam-se ambas as datas e máscaras.

**Impacto no artigo:** Referências e ligações integradas na versão experimental, preservando a bibliografia anterior.

**Ficheiros no momento do registo:**

- `meta/Asteroseismology_Aerts et al..pdf` — SHA-256 `64ee1ac7bdab61cd6f0de2dcb10a5c5801128cf12dca498ad9932ec7b3300b08`

- `meta/student_project-package_26-27/Astrophysics_Laboratory_Project_Guide_2026-2027.pdf` — SHA-256 `145020e9f441ae7e0fa5588d390d7655ee7f73f20f20330d48619c54756d50f3`

- `meta/student_project-package_26-27/Bibliography/golf_paper_97.pdf` — SHA-256 `0d51b64d47070f0a73c4a0d7e95ff2a52cf5bbbe9eafb763ef2332366f8716c0`

- `meta/baseres/sun/referencias.bib` — SHA-256 `a9d0e6d68ab6608bca227d0add9a02347a88e8a4f0dc97f59706a910d73c8016`

- `meta/baseres/sun/artigos/Gabriel1997.pdf` — SHA-256 `0d51b64d47070f0a73c4a0d7e95ff2a52cf5bbbe9eafb763ef2332366f8716c0`

- `meta/baseres/sun/artigos/Garcia2005.pdf` — SHA-256 `8223b5d0f183706f08ba336e7b6031f5a28885bec1622cee21a97a6acde09f50`

- `meta/baseres/sun/artigos/Lazrek1997.pdf` — SHA-256 `6a41fca3d286752f98c5cd1b99170a7888042b36eab01a8c141b454e4ae900c1`

- `meta/baseres/sun/artigos/Howe2023.pdf` — SHA-256 `2686c0b12e6f55e587b41f4e8c74034b0ecd566750fa7570022bb6060c364715`

- `meta/baseres/sun/artigos/Howe2025.pdf` — SHA-256 `7cdc639d95ccfb4cfb49e164d0cc0f3ba005ed61599948f9f00efdea82ffd19e`

- `meta/baseres/sun/artigos/Salabert2011.pdf` — SHA-256 `1281d8b607ad5ca2c898d4dac74fa48d4658c9e9b35bae07f33c26a75e196a68`

## AST-20261211T235341-b4d3d4 — Reprodução isolada de heliossismologia GOLF

**Registo:** 2026-12-11T23:53:41+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar a reprodução sem substituir a análise de referência.

**Método e parâmetros:** Estruturas e espectros guardados, 18 pares, janela 11–14, 600 simulações e 43 controlos.

**Resultado e limitações:** Controlos concluídos. Desdobramento comum de 395.356 nHz, condicional ao perfil.

**Impacto no artigo:** Comparar com a referência antes de rever o artigo.

**Ficheiros no momento do registo:**

- `exp/helio/catalogue.py` — SHA-256 `1fa6d7eeb76924346d0977482a3fcb2ea46dde16917072ee978a35e6922af3f5`

- `exp/helio/check.py` — SHA-256 `219434c3647152d1c305a91ae84a902a180278ca6554e0a3570b18759441e3a7`

- `exp/helio/compare.py` — SHA-256 `aab627406ad2458dfcd36e02450b8affdfd8d639518452ff7fab208bdd717224`

- `exp/helio/evolve.py` — SHA-256 `9669d96d9be1a8f3cf0b61114642e2c24ce022eab1bb62bcdbf91c2e7f3580f6`

- `exp/helio/figures.py` — SHA-256 `c719378b840ba328536ccf80f3125bfb2f27ae1611ddbf2d369ffa2a5def9300`

- `exp/helio/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/helio/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/helio/modes.py` — SHA-256 `bc56e692e7b05ebc1fecf6fd18a1e761e3f841fa55ae7c48f7d74cf5ff21d9ba`

- `exp/helio/refine.py` — SHA-256 `6257b1bdf562e5f70bbc2f965cfc04da260f6973b4fdd4a52d0e27b5c8b79b5c`

- `exp/helio/repeat-pgn3sdpb/catalogue.tex` — SHA-256 `2f90b0eaf1ce2fa5e7a68323822b1afaa449a617c5527868197118ea8936f820`

- `exp/helio/repeat-pgn3sdpb/obs/acf.csv` — SHA-256 `5484ff9f2499614e7b4cced62636944bc25219828dd742ace0b287d0f12d357c`

- `exp/helio/repeat-pgn3sdpb/obs/audit.csv` — SHA-256 `6cb85c9cebbb637b00007092e6080243ef839a379066ec21470823b0d5c974de`

- `exp/helio/repeat-pgn3sdpb/obs/catalog.csv` — SHA-256 `cdab824a89c7d6753ae27b0bb45726799d5511113b58fbb6f04cb19e2cebde93`

- `exp/helio/repeat-pgn3sdpb/obs/common.csv` — SHA-256 `5e9a2519af8b4627d8b9d3f94f0099851febdb23ac65b3164e80b205aaa33394`

- `exp/helio/repeat-pgn3sdpb/obs/days.csv` — SHA-256 `998d7cafa054a9557fc837b770700b0c05dd3f4c8f8e4c5640f8d8235fcf3e01`

- `exp/helio/repeat-pgn3sdpb/obs/fits.csv` — SHA-256 `77147cc5ba61705d9fbed973348d10301d7c3d0ed79143db9b65076eb94514d4`

- `exp/helio/repeat-pgn3sdpb/obs/mc.csv` — SHA-256 `750090a5d56612000ec2084b6fa56565c15dfd86a3ee71294b3cedfe3ee20bfb`

- `exp/helio/repeat-pgn3sdpb/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/helio/repeat-pgn3sdpb/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/helio/repeat-pgn3sdpb/obs/primary.npz` — SHA-256 `75666614bf55a5becae42617fb7aa3d19f45357ba8ba697e144f9f2d9222e4f5`

- `exp/helio/repeat-pgn3sdpb/obs/sensitivity.csv` — SHA-256 `2104c8a5620975b56ade4648477226702fc9154182f69475711d8c7d0ed7a9fd`

- `exp/helio/repeat-pgn3sdpb/plots/controls.pdf` — SHA-256 `2dcd4650548347d081ba526f3e4d50d697e8d0d5f5042daf75b42f0e1f08ae53`

- `exp/helio/repeat-pgn3sdpb/plots/eq0.pdf` — SHA-256 `bc2c0d7f99e054ae2a9eee877e9b6e0e71f0e9f183784caf940773288ef21b97`

- `exp/helio/repeat-pgn3sdpb/plots/eq1.pdf` — SHA-256 `5fe58ba27ff484509efe365b8b518eca074374368a289dc382a5c10599c22667`

- `exp/helio/repeat-pgn3sdpb/plots/eq2.pdf` — SHA-256 `170e7e952877014980a47b67cb6761c2cf731bf35ae44eaa6be9f7d210e016b3`

- `exp/helio/repeat-pgn3sdpb/plots/eq3.pdf` — SHA-256 `63136f3a0b1a9c1b97c4d7743285ab47a3414ef5861be6d0bda8ca40704f0b7d`

- `exp/helio/repeat-pgn3sdpb/plots/eq4.pdf` — SHA-256 `3639c8129f130a8adefa87970788244ff08bc3933d674aebb9bb13ed9d56ff98`

- `exp/helio/repeat-pgn3sdpb/plots/eq5.pdf` — SHA-256 `84d99d1946f3de92f1bf70851e704d44a69dae6e2caa25b89a080196b345659b`

- `exp/helio/repeat-pgn3sdpb/plots/eq6.pdf` — SHA-256 `0ded614abfda6a981ffa1aea36f806ae323f43d4fb388af625966b9e32d50ad4`

- `exp/helio/repeat-pgn3sdpb/plots/eq7.pdf` — SHA-256 `4f5a607eae867b5ca1aa9294f39c8a3a73a0cc94b332a5111f3a2d02e4b358d3`

- `exp/helio/repeat-pgn3sdpb/plots/eq8.pdf` — SHA-256 `872ef7bf480c073741205e340a675a63d2bea6f99b4f9c800b9447edd14fa850`

- `exp/helio/repeat-pgn3sdpb/plots/event.pdf` — SHA-256 `c98abdb4329d7cf771d58fbd7e23efc0dc1b43c73c133d42baaee579c1ed5361`

- `exp/helio/repeat-pgn3sdpb/plots/large.pdf` — SHA-256 `8e63c8a81306cc921c0946cb016c4b48248eea0efaaef065a4b5538481794ad7`

- `exp/helio/repeat-pgn3sdpb/plots/mc.pdf` — SHA-256 `5843d8b02e68ac1b9e54d17db33a21440901c560fa2a4a30fdfd9c0f5d1e4939`

- `exp/helio/repeat-pgn3sdpb/plots/pair.pdf` — SHA-256 `34884470a586d34ad25a3be11c20a2b4dba4414a0cd5cfd0075e8937438b990e`

- `exp/helio/repeat-pgn3sdpb/plots/rotation.pdf` — SHA-256 `7fea36da9f1983a1946e1bd23f73fd2c11d56de8d7328ea18f82cb5f15690896`

- `exp/helio/repeat-pgn3sdpb/plots/spectrum.pdf` — SHA-256 `2035a41ac46967af0982eaab790cede69d3525611f8456675e281cced6b7bb5a`

- `exp/helio/repeat-pgn3sdpb/plots/structure.pdf` — SHA-256 `02c81bb63a38285e382cfd4ec95bbde9bcc82841ae5f912e0ad1399fc700425d`

- `exp/helio/repeat-pgn3sdpb/plots/traces.pdf` — SHA-256 `c521522ee07bcf66d06eb30214d0abb00e01e1b0158142741acc0dd845592c9e`

- `exp/helio/repeat-pgn3sdpb/results/covariance.csv` — SHA-256 `fc89d8f39e1eabaac5d1423108aa6e47b2d38ec084e507ceb85ed951bc5a2bba`

- `exp/helio/repeat-pgn3sdpb/results/cuts.csv` — SHA-256 `fd4956e8abd75d1f12f2de10307c8439bcda3a08439f2f0935b75ee63db57765`

- `exp/helio/repeat-pgn3sdpb/results/large.csv` — SHA-256 `c7c451a5f159cc012fffc20d153898c47178cc1387569366d3fa66bc16d3a693`

- `exp/helio/repeat-pgn3sdpb/results/models.csv` — SHA-256 `8a7c6b1efdf8057622c7b6abb877c1182bd8f4a6c39479daba11ab9aec0fa2cc`

- `exp/helio/repeat-pgn3sdpb/results/modes.csv` — SHA-256 `73daee5008454dfb5bab906d0dc5934da6c9c7f399fca0b7dc83530d7c6f79c6`

- `exp/helio/repeat-pgn3sdpb/results/multiplets.csv` — SHA-256 `715f544139772e57f4116600d94c0003c6e519ff75244737e1c93d9a39e3be05`

- `exp/helio/repeat-pgn3sdpb/results/numerics.csv` — SHA-256 `18e27df71408ea1c31780e65d825866b71afa1806033a0380cd2b080fc94c87c`

- `exp/helio/repeat-pgn3sdpb/results/r02.csv` — SHA-256 `4cfbe716a82e90d1c202c7009b18ba24dd9d9255187fc6689eaa6e64dd9f686e`

- `exp/helio/repeat-pgn3sdpb/results/sound.csv` — SHA-256 `51f1e59d6f873ed6433d5350ef221cb6887049ed34ebb33eb056e454a348c08b`

- `exp/helio/robust.py` — SHA-256 `81ab21f38fd44c89ecf9167f521a38d10e1be05eb8f91c49a216cb28fbd5e450`

- `exp/helio/run.py` — SHA-256 `9352b66cebebdbcc227f67e5a28a5ff4f77a245af1d00a7af04bdaece21ef9d0`

- `exp/helio/runs/Newton/LOGS/history.data` — SHA-256 `40f59de5e95ed40d1f0c5a04f92c8a127427a65070c3722e099d9e0466deca92`

- `exp/helio/runs/Newton/inlist` — SHA-256 `1c620c93c1056ce10fe624372f79f6de301d8f719e3af8922decaa63786232e7`

- `exp/helio/runs/Newton/solar.mesa` — SHA-256 `ec94e513114e62792dc047dd710910918a8a61b8a0770b6618a1556777eda0dd`

- `exp/helio/runs/Newton/solar.profile` — SHA-256 `6bb87b671ec0d0616a1c8ec1b49da48aeaff89687ccc4d28f6cbaffa1109c4cc`

- `exp/helio/runs/first_check/static/freqs_summary.txt` — SHA-256 `50782468c061f6628f08fb65816a20631ce73d774790d463d6ac97c26eaf28e7`

- `exp/helio/runs/modes/A/freqs_summary.txt` — SHA-256 `019020e02277f5f2d12b80a8d1ae90710c901bd221aa1217f3c0c45d18ad2daa`

- `exp/helio/runs/modes/DA/freqs_summary.txt` — SHA-256 `c770fce9148206ece33265ebf5d24e710db6d19f6399aaa9534ba59201de7a47`

- `exp/helio/runs/modes/G/freqs_summary.txt` — SHA-256 `9788e47e82f60b64dbe156b9213e1ea47accbf038396045c43249a690b80b75e`

- `exp/helio/runs/modes/Newton/freqs_summary.txt` — SHA-256 `8a7c98d26090ab69b9ec09fc604031c03d8c26a835220b614b9d0c1434e82a77`

- `exp/helio/runs/modes/core/freqs_summary.txt` — SHA-256 `4272d6adb63cc9141d0acb03b2a207ab9d4624daa87c0733ad160c32ba26077a`

- `exp/helio/runs/modes/fine/freqs_summary.txt` — SHA-256 `d9f942f3e205d85cca10454f119e5c841394eb217da1d98908b260f9e52364fd`

- `exp/helio/runs/modes/rigid/freqs_summary.txt` — SHA-256 `b074a36377f7ffedd9ddac1e7cc4c7fb036b45b509032335e55d42d4f6a8f67c`

- `exp/helio/runs/modes/spin/freqs_summary.txt` — SHA-256 `792e29908b7312a9efbc51f5ef65d7c6e6c76add117a8e9f2062042539580455`

- `exp/helio/runs/modes/static/freqs_summary.txt` — SHA-256 `50782468c061f6628f08fb65816a20631ce73d774790d463d6ac97c26eaf28e7`

- `exp/helio/runs/refined/Newton/LOGS/history.data` — SHA-256 `0e155e956f71fff62e75302490cdaeb725a01f784bfcccb180e6cd082b9e8ada`

- `exp/helio/runs/refined/Newton/solar.mesa` — SHA-256 `aebfba32617e96ff89eccf900305fb99427ee616b6fef7679639d2b2bfa3e06b`

- `exp/helio/runs/refined/Newton/solar.profile` — SHA-256 `86a5cfa0b5671d8aa361608b254cc47a48487eaceb2af604229b826bbb84d1ac`

- `exp/helio/runs/refined/modes/Newton/freqs_summary.txt` — SHA-256 `8d3c718588c9bb5e3069d32cd68f2a2fca3463caf598f5b5c96d905565ad2079`

- `exp/helio/runs/refined/modes/spin/freqs_summary.txt` — SHA-256 `614dc6a30541c0990a88ee277eafd045a8ca238fa67e5625cd6e8aa1b1c397d7`

- `exp/helio/runs/refined/modes/static/freqs_summary.txt` — SHA-256 `007f041683056a3b091b29441a2666dd80ead6164583e08dffb7114c676f1c30`

- `exp/helio/runs/refined/spin/LOGS/history.data` — SHA-256 `85675c39d98ec59a17323ebca55d7d4ebfc0a04db2ba6806d2722d7a7c6d0fcc`

- `exp/helio/runs/refined/spin/solar.mesa` — SHA-256 `5e7b4aff76c26508483a275e2d573d63b9b0baf8cd0ee96bcec7991d3fc64547`

- `exp/helio/runs/refined/spin/solar.profile` — SHA-256 `61fe7e30de517770621f0777fe3c5f6093509332e2eb0ff590d6bd6f74fd20d8`

- `exp/helio/runs/refined/static/LOGS/history.data` — SHA-256 `b31e3ba7b0b52bd197ff54e798bad927288a7b1991f4a9ef6e295f42a620e9e6`

- `exp/helio/runs/refined/static/solar.mesa` — SHA-256 `62074192e74f078c55bf13b58716c81d3d634153cd6665cd97e9fad1e6010bbe`

- `exp/helio/runs/refined/static/solar.profile` — SHA-256 `e31d44da73ba58d5465c5db9b883680d7c9315a844e35e5c49d9e85448f6d8dd`

- `exp/helio/runs/spin/LOGS/history.data` — SHA-256 `0cf3de57cbcccb225128d2e35d506602034a8f5b6ba80b5e168b1afac4ac3e2c`

- `exp/helio/runs/spin/inlist` — SHA-256 `abb834a2e9f9632c246da86018848bd4bc48e8bc896ee2732438f2d8e10b321a`

- `exp/helio/runs/spin/solar.mesa` — SHA-256 `b2e72474bf75d1f6985377dfcd17337fa1e0be13d7b31a2052ca4c2efff05b32`

- `exp/helio/runs/spin/solar.profile` — SHA-256 `27603a2a9c9effd2ba6833d37c71731cb0c4b700989b8863de701980cbf2e802`

- `exp/helio/runs/static/LOGS/history.data` — SHA-256 `82dfd08783a9bd4bbcab3dcea7ee19aa39373f2141ae99fc7502c182d73e3432`

- `exp/helio/runs/static/inlist` — SHA-256 `cd11a55e4d86d46ce111c3ac4d41b8889049aee4313c1de122faef0ef45b2485`

- `exp/helio/runs/static/solar.mesa` — SHA-256 `021c5ad982d7dce19612da55b55f660af3dd53dff566984541c4327dc9a447ea`

- `exp/helio/runs/static/solar.profile` — SHA-256 `a07ed9e62599161bfc97b51a5f6e41a948aaf40848fbc710176b750ab5faa317`

- `exp/labastro/models/01_agss09/run_20261202T163639Z_41550/LOGS/history.data` — SHA-256 `a5aac67f0aeebb8df33fb8bc78b3ae07feaf6c6df9cdb3a83d3a31638b7e49ac`

- `exp/labastro/models/01_agss09/run_20261202T163639Z_41550/inlist` — SHA-256 `2854b1636b797ac82b4808c9246e60502006262930641f29438e139f1b17a0f7`

- `exp/labastro/models/01_agss09/run_20261202T163639Z_41550/solar.mesa` — SHA-256 `7cba86c0365f5f4980b19841c16b5a7945a730d236411fb25ba1507e44461bac`

- `exp/labastro/models/01_agss09/run_20261202T163639Z_41550/solar.profile` — SHA-256 `cba881f9536b1858b3eb4c9dd6d9823adbe98716fa8b3af2b9826cf7b7aff426`

- `exp/labastro/models/02_gs98/run_20261202T164329Z_41550/LOGS/history.data` — SHA-256 `a7ff48a4fee762b3b4b65ab25f3e6559ddc99d0dff2b6679ea97d5f89456299e`

- `exp/labastro/models/02_gs98/run_20261202T164329Z_41550/inlist` — SHA-256 `970f99e24cfc1e56946f71685c3a3c72697779fea99ff45584602361c832dfe1`

- `exp/labastro/models/02_gs98/run_20261202T164329Z_41550/solar.mesa` — SHA-256 `af02dd5e97cc26ac773c591d970211f3f66b2b27c4bf35dcef873fe68596d470`

- `exp/labastro/models/02_gs98/run_20261202T164329Z_41550/solar.profile` — SHA-256 `7308d55f3025b118d520bc6ebd1a9dc0429fa3fcd3f492ca5213d36096ef71e4`

- `exp/labastro/models/05_gs98_ref/inlist` — SHA-256 `c80057c31ce1e12214bfff414f18f4ada0083673ad1fc1ea80fe72b4f90226a3`

- `exp/results/labastro/auxiliary/build/star` — SHA-256 `1f0fd7732531a63c5deea7ea9d5ed9e1ca30510128472399828e85fb6532618c`

- `exp/results/solar_experiments/calibration_trials.csv` — SHA-256 `1979042b92981c8614cf82f61c5b94ae44009d2eb6d126d2c6aa767669c340f5`

- `exp/results/solar_experiments/rotation_smoke_4/gyre.in` — SHA-256 `455a7e2cbca3ed85104586b6b773d8a5f8befc899516acc9c2d960dc433bd1f3`

- `exp/results/solar_experiments/trials/DA/LOGS/history.data` — SHA-256 `48735899f97140cef1c56a0f9437e500f892526bc5c1b464369daa4866edf821`

- `exp/results/solar_experiments/trials/DA/inlist` — SHA-256 `56a92592179662b1f444e78f314ac2e02e1204de2e66b2494b92412457699a97`

- `exp/results/solar_experiments/trials/DA/solar.mesa` — SHA-256 `4eccb9735d5cac6785b0ad54335402206993c5b43d5af9612db1ced48bfc82ae`

- `exp/results/solar_experiments/trials/DA/solar.mod` — SHA-256 `24b30d4313a79baf7ce73ab0f97de055f11346d95cfdb9e14a724dfa0b4a9be3`

- `exp/results/solar_experiments/trials/DA/solar.profile` — SHA-256 `05e6f7500b30b0e05360214c09f26bbd5426fd4224056c943da9692f895b15ab`

- `meta/baseres/sun/dados/Basu2009_c.csv` — SHA-256 `a0fd14c97c8e87a3a0ab647da43649a4f6da4aee28aa6955f77c5fce04622a00`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `meta/baseres/sun/dados/GOLF_Lazrek1997.csv` — SHA-256 `3315a84fa8e1eea2cb831f3446a38d073b05dbc0405b753cfc03d17f53d1522d`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `meta/student_project-package_26-27/DataSeries/readme_data_golf.txt` — SHA-256 `058a064bbb988c9a584e9160237cb83d8d5b9267141796e914660dd0f8d9aa7d`

- `meta/student_project-package_26-27/SoundSpeed/basu_09.txt` — SHA-256 `accb9f0df84adf868b139f4a2f746e10bd02cd56290f42b60fec7e270c30cb78`

## AST-20261211T235347-e65527 — Lançador de reprodução e mapas de ficheiros

**Registo:** 2026-12-11T23:53:47+00:00 · **Tipo:** software · **Estado:** completed

**Motivo:** Reproduzir resultados ou verificar tabelas sem substituir produtos prévios.

**Método e parâmetros:** Ações verify, analyse e full em run.py. Fixar os dois diretórios de origem A e G, integrar geração de gráficos e documentar configuração e colunas.

**Resultado e limitações:** Verificação rápida confirmou os parâmetros dos dois ajustes desde os dados originais e a identidade das tabelas derivadas e do catálogo. O caminho full usa rotinas ensaiadas individualmente, sem nova execução integral do lançador nesse modo.

**Impacto no artigo:** Documentar a reprodução e conservar o rascunho anterior em separado.

**Ficheiros no momento do registo:**

- `exp/helio/catalogue.py` — SHA-256 `1fa6d7eeb76924346d0977482a3fcb2ea46dde16917072ee978a35e6922af3f5`

- `exp/helio/check.py` — SHA-256 `219434c3647152d1c305a91ae84a902a180278ca6554e0a3570b18759441e3a7`

- `exp/helio/compare.py` — SHA-256 `aab627406ad2458dfcd36e02450b8affdfd8d639518452ff7fab208bdd717224`

- `exp/helio/evolve.py` — SHA-256 `9669d96d9be1a8f3cf0b61114642e2c24ce022eab1bb62bcdbf91c2e7f3580f6`

- `exp/helio/figures.py` — SHA-256 `c719378b840ba328536ccf80f3125bfb2f27ae1611ddbf2d369ffa2a5def9300`

- `exp/helio/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/helio/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/helio/modes.py` — SHA-256 `bc56e692e7b05ebc1fecf6fd18a1e761e3f841fa55ae7c48f7d74cf5ff21d9ba`

- `exp/helio/refine.py` — SHA-256 `6257b1bdf562e5f70bbc2f965cfc04da260f6973b4fdd4a52d0e27b5c8b79b5c`

- `exp/helio/robust.py` — SHA-256 `81ab21f38fd44c89ecf9167f521a38d10e1be05eb8f91c49a216cb28fbd5e450`

- `exp/helio/run.py` — SHA-256 `9352b66cebebdbcc227f67e5a28a5ff4f77a245af1d00a7af04bdaece21ef9d0`

- `exp/helio/README.md` — SHA-256 `1b2930d76c8dfb7cedb603af5a23fee807786d952f6efa8d70e523582a818337`

- `exp/README.md` — SHA-256 `46995141c1eaeab9f01d48e577ad5eec5e82d0e056240336dddf73650980fa33`

- `meta/report/README.md` — SHA-256 `e55cd0471d7483559af1b74206e6fd8b3ad12fe0592fd7b64ceedcf120092441`

## AST-20261211T235347-be8527 — Artigo experimental de heliossismologia de baixo grau

**Registo:** 2026-12-11T23:53:47+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Reunir fundamentos, testes de hipóteses, controlos numéricos, comparação observacional e limites em duas colunas.

**Método e parâmetros:** Entrada XeLaTeX heliossismologia.tex, figuras e equações vetoriais, catálogo de 36 centros, fontes STIX licenciadas. O primeiro rascunho main.tex permanece separado.

**Resultado e limitações:** Versão de onze páginas. Revisão da posição das legendas, da paginação e da distinção entre incertezas formais e efeitos da modelação. A anomalia temporal não permite identificar o preenchimento.

**Impacto no artigo:** O artigo inclui a rotação, a análise de setembro e a validação de estrutura nas secções científicas. O histórico é fornecido no pacote de fontes.

**Ficheiros no momento do registo:**

- `meta/report/heliossismologia.tex` — SHA-256 `ae2dcba300882e4e3991a3256a306a9bf9841c3ad34634445230e4b7c8076012`

- `meta/report/helio/catalogue.tex` — SHA-256 `2f90b0eaf1ce2fa5e7a68323822b1afaa449a617c5527868197118ea8936f820`

- `meta/report/helio/LICENSE_STIX` — SHA-256 `bab3d31dfef07f483624f2f65f2711e76065b8e7273278b1c071ede1041c9959`

- `meta/report/helio/STIXGeneral.ttf` — SHA-256 `167378031e2dddc6216d67819c9260e9a06ffc4c478e4e23cb98a6fd44b183c2`

- `meta/report/helio/STIXGeneralBol.ttf` — SHA-256 `e8533dc7083fa346bda1933d60ea4a83b67d0945bceaf1b3541f82b4a0e2c6a0`

- `meta/report/helio/STIXGeneralItalic.ttf` — SHA-256 `6cfcb333d22b7c3c623bdfd40174f14c85c3d6731ca6166c1edc80140eae8527`

- `meta/report/helio/plots/controls.pdf` — SHA-256 `2dcd4650548347d081ba526f3e4d50d697e8d0d5f5042daf75b42f0e1f08ae53`

- `meta/report/helio/plots/eq0.pdf` — SHA-256 `1d32e4982161c1ee97afde333613db04deedaee704f1f5ae2a4c01c820b37ba9`

- `meta/report/helio/plots/eq1.pdf` — SHA-256 `b8eb065a6b5e85213a2f484a63c4284ceacb188685dd5b214e50aa36f2947188`

- `meta/report/helio/plots/eq2.pdf` — SHA-256 `0ab5dae26d3b836bf057b633f81de8e3abc75b2d539fbd413d675518efc9d70f`

- `meta/report/helio/plots/eq3.pdf` — SHA-256 `d10d3fa9bf1dd7939d17a7c88219c76ff9436fb580d9df23c7da7d0d3e27dccb`

- `meta/report/helio/plots/eq4.pdf` — SHA-256 `88d7589f829cc9232b1274e12cbdf8d2b5d8fa0ac0fa7b79b8fcd1cd2cc2a0b6`

- `meta/report/helio/plots/eq5.pdf` — SHA-256 `b47b9d562581bc1773423bdc36a041a3083d1a9fe5db9a919204722de439f34f`

- `meta/report/helio/plots/eq6.pdf` — SHA-256 `0068371b6becb1e63b92aef882ff6418424e68e24ecef1deff02ccf390e98ed7`

- `meta/report/helio/plots/eq7.pdf` — SHA-256 `f4d78b4b9febcc56eb064fa23a200eebbf9159f0c0a60019475a5b32cb294a50`

- `meta/report/helio/plots/eq8.pdf` — SHA-256 `56f7bef59b0ee5543872e8e4512b86838977e4a3b6862ee472fa1b54ac48a44a`

- `meta/report/helio/plots/event.pdf` — SHA-256 `c98abdb4329d7cf771d58fbd7e23efc0dc1b43c73c133d42baaee579c1ed5361`

- `meta/report/helio/plots/large.pdf` — SHA-256 `8e63c8a81306cc921c0946cb016c4b48248eea0efaaef065a4b5538481794ad7`

- `meta/report/helio/plots/mc.pdf` — SHA-256 `5843d8b02e68ac1b9e54d17db33a21440901c560fa2a4a30fdfd9c0f5d1e4939`

- `meta/report/helio/plots/pair.pdf` — SHA-256 `34884470a586d34ad25a3be11c20a2b4dba4414a0cd5cfd0075e8937438b990e`

- `meta/report/helio/plots/rotation.pdf` — SHA-256 `7fea36da9f1983a1946e1bd23f73fd2c11d56de8d7328ea18f82cb5f15690896`

- `meta/report/helio/plots/spectrum.pdf` — SHA-256 `2035a41ac46967af0982eaab790cede69d3525611f8456675e281cced6b7bb5a`

- `meta/report/helio/plots/structure.pdf` — SHA-256 `02c81bb63a38285e382cfd4ec95bbde9bcc82841ae5f912e0ad1399fc700425d`

- `meta/report/helio/plots/traces.pdf` — SHA-256 `c521522ee07bcf66d06eb30214d0abb00e01e1b0158142741acc0dd845592c9e`

- `exp/helio/results/covariance.csv` — SHA-256 `fc89d8f39e1eabaac5d1423108aa6e47b2d38ec084e507ceb85ed951bc5a2bba`

- `exp/helio/results/cuts.csv` — SHA-256 `fd4956e8abd75d1f12f2de10307c8439bcda3a08439f2f0935b75ee63db57765`

- `exp/helio/results/large.csv` — SHA-256 `c7c451a5f159cc012fffc20d153898c47178cc1387569366d3fa66bc16d3a693`

- `exp/helio/results/models.csv` — SHA-256 `8a7c6b1efdf8057622c7b6abb877c1182bd8f4a6c39479daba11ab9aec0fa2cc`

- `exp/helio/results/modes.csv` — SHA-256 `73daee5008454dfb5bab906d0dc5934da6c9c7f399fca0b7dc83530d7c6f79c6`

- `exp/helio/results/multiplets.csv` — SHA-256 `715f544139772e57f4116600d94c0003c6e519ff75244737e1c93d9a39e3be05`

- `exp/helio/results/numerics.csv` — SHA-256 `18e27df71408ea1c31780e65d825866b71afa1806033a0380cd2b080fc94c87c`

- `exp/helio/results/r02.csv` — SHA-256 `4cfbe716a82e90d1c202c7009b18ba24dd9d9255187fc6689eaa6e64dd9f686e`

- `exp/helio/results/sound.csv` — SHA-256 `51f1e59d6f873ed6433d5350ef221cb6887049ed34ebb33eb056e454a348c08b`

- `exp/helio/obs/acf.csv` — SHA-256 `5484ff9f2499614e7b4cced62636944bc25219828dd742ace0b287d0f12d357c`

- `exp/helio/obs/audit.csv` — SHA-256 `6cb85c9cebbb637b00007092e6080243ef839a379066ec21470823b0d5c974de`

- `exp/helio/obs/catalog.csv` — SHA-256 `cdab824a89c7d6753ae27b0bb45726799d5511113b58fbb6f04cb19e2cebde93`

- `exp/helio/obs/common.csv` — SHA-256 `5e9a2519af8b4627d8b9d3f94f0099851febdb23ac65b3164e80b205aaa33394`

- `exp/helio/obs/days.csv` — SHA-256 `998d7cafa054a9557fc837b770700b0c05dd3f4c8f8e4c5640f8d8235fcf3e01`

- `exp/helio/obs/fits.csv` — SHA-256 `77147cc5ba61705d9fbed973348d10301d7c3d0ed79143db9b65076eb94514d4`

- `exp/helio/obs/mc.csv` — SHA-256 `750090a5d56612000ec2084b6fa56565c15dfd86a3ee71294b3cedfe3ee20bfb`

- `exp/helio/obs/sensitivity.csv` — SHA-256 `2104c8a5620975b56ade4648477226702fc9154182f69475711d8c7d0ed7a9fd`

- `exp/helio/figures.py` — SHA-256 `c719378b840ba328536ccf80f3125bfb2f27ae1611ddbf2d369ffa2a5def9300`

- `exp/helio/catalogue.py` — SHA-256 `1fa6d7eeb76924346d0977482a3fcb2ea46dde16917072ee978a35e6922af3f5`

## AST-20261211T235411-2dbfed — Validação do PDF e comparação integral da repetição

**Registo:** 2026-12-11T23:54:11+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Confirmar a consistência dos números e do artigo experimental.

**Método e parâmetros:** Tectonic 0.17, inspeção das 11 páginas e comparação pixel a pixel da renderização com a versão revista. Comparação binária com a execução AST-20261211T235341-b4d3d4 a partir das estruturas e espectros guardados.

**Resultado e limitações:** Os 11 produtos observacionais e as 9 tabelas derivadas coincidem byte a byte. As figuras e equações são visualmente idênticas. Sem extravasamento de texto ou glifos em falta. Três avisos de espaçamento entre palavras. Esta repetição não volta a evoluir as estrelas.

**Impacto no artigo:** PDF revisto e tabelas de reprodução disponíveis. A fonte independente é heliossismologia.tex.

**Ficheiros no momento do registo:**

- `exp/helio/heliossismologia.pdf` — SHA-256 `2044b9b6ef17489e0b3e0b239a42733a19a711ffae5aa2e16d3428f65bf71146`

- `meta/report/heliossismologia.tex` — SHA-256 `ae2dcba300882e4e3991a3256a306a9bf9841c3ad34634445230e4b7c8076012`

- `meta/report/helio/catalogue.tex` — SHA-256 `2f90b0eaf1ce2fa5e7a68323822b1afaa449a617c5527868197118ea8936f820`

- `exp/helio/repeat-pgn3sdpb/catalogue.tex` — SHA-256 `2f90b0eaf1ce2fa5e7a68323822b1afaa449a617c5527868197118ea8936f820`

## AST-20261212T100406-254a2f — Compressibilidade local e paridade dos modos

**Registo:** 2026-12-12T10:04:06+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Distinguir localização física e imagem acústica.

**Método e parâmetros:** Oito cálculos GYRE a partir de N, variação de Γ1 de ±0,1%, largura 35 s, atualização de N². Pesquisa de 300 a 3500 s e controlo com 28 frequências.

**Resultado e limitações:** Os quatro máximos radiais favorecem a imagem. Em graus mistos de paridades distintas a metade errada explica menos de 5%. Estrutura fixa, sem evolução química.

**Impacto no artigo:** Camadas, secções 1–2. A fase desloca a estimativa em 65–85 s.

**Ficheiros no momento do registo:**

- `exp/helio/runs/modes/Newton/solar.mesa` — SHA-256 `ec94e513114e62792dc047dd710910918a8a61b8a0770b6618a1556777eda0dd`

- `exp/helio/runs/modes/Newton/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/runs/modes/Newton/freqs_summary.txt` — SHA-256 `8a7c98d26090ab69b9ec09fc604031c03d8c26a835220b614b9d0c1434e82a77`

- `exp/helio/echoes/probe.py` — SHA-256 `1ab393079ec539894df5abc4f2f9c6bf58be86732d5ccb17f652a49f7c032328`

- `exp/helio/echoes/parity.py` — SHA-256 `74d742be0ee74465e91ad0f17a47712b4600015dab05d8ccd81351d1ca313f9d`

- `exp/helio/echoes/analyse.py` — SHA-256 `ef680dd5c965a328e654f3b5f79c2810df71f3f9d74676e475a6d87a217fca47`

- `exp/helio/echoes/scan.py` — SHA-256 `d8ca4ce51f8c34205839163d8d79a58db595262c94215dd15400841ac19f1cbd`

- `exp/helio/echoes/probes/t1450_+0.001/freqs_summary.txt` — SHA-256 `1a2cb838d5a9219ac073970a45e890f0eb9b0f170c2eaa8e5e55ba1329b7b250`

- `exp/helio/echoes/probes/t1450_+0.001/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/echoes/probes/t1450_+0.001/log` — SHA-256 `a5e27112863c48ea6e66c42640efa2a0baecf4601db96f9bbab444940e51d3e8`

- `exp/helio/echoes/probes/t1450_+0.001/solar.mesa` — SHA-256 `6ca1ab818ee413fef5718b205c24d3e2dd1c90a56488b7a62262a1ac6b731dd7`

- `exp/helio/echoes/probes/t1450_-0.001/freqs_summary.txt` — SHA-256 `ebafaf48d256db30c06feeecac0860b73817a31cb8c2141bf8c4ee369f4d245e`

- `exp/helio/echoes/probes/t1450_-0.001/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/echoes/probes/t1450_-0.001/log` — SHA-256 `e3b6b4052265ebd4d435278b05df37b615f0c74a71b01d52bc953ede312abae9`

- `exp/helio/echoes/probes/t1450_-0.001/solar.mesa` — SHA-256 `cb1e0650d6cfd6320bd508bc9950cb5a37a732c7ea2564be464322c218f4712e`

- `exp/helio/echoes/probes/t2190_+0.001/freqs_summary.txt` — SHA-256 `0043037171cd97e13428ad141e14d1df90d000bd59a96bad5686475843a4918c`

- `exp/helio/echoes/probes/t2190_+0.001/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/echoes/probes/t2190_+0.001/log` — SHA-256 `eb25f6f987338b784baaeee69dd90bc0270dcbac002324d8cfbdf7b25d4931cb`

- `exp/helio/echoes/probes/t2190_+0.001/solar.mesa` — SHA-256 `596d7a815f14ab86c446cd6d9cb394322d4367b2a42da2f865ddce8837a20cb7`

- `exp/helio/echoes/probes/t2190_-0.001/freqs_summary.txt` — SHA-256 `ba308643a621ceb33fdb099b35823b2a1db7bf8fab0da3ae74f6915430d38f0b`

- `exp/helio/echoes/probes/t2190_-0.001/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/echoes/probes/t2190_-0.001/log` — SHA-256 `b3623c469e6122ad4717c636050e37baa934acaccdd428ed8ef846b77e89e52d`

- `exp/helio/echoes/probes/t2190_-0.001/solar.mesa` — SHA-256 `42ac358adafb61dc7d0ca3060694ce45b22f56a38971cf87253c9b035848682e`

- `exp/helio/echoes/probes/t630_+0.001/freqs_summary.txt` — SHA-256 `b65d05fa34e0f37f88f09113f649fa077a8d1a56cbab28fbdf649a455975f26d`

- `exp/helio/echoes/probes/t630_+0.001/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/echoes/probes/t630_+0.001/log` — SHA-256 `df81e60cc6c00de13228e3f474307ea05009a310e976dfc531928efeece84b0f`

- `exp/helio/echoes/probes/t630_+0.001/solar.mesa` — SHA-256 `eeb910a6194a47890052b1592482292ba277067130f8d71590e1ce5ea603ecf1`

- `exp/helio/echoes/probes/t630_-0.001/freqs_summary.txt` — SHA-256 `23875dbebf4e2fc9f8e68089f57735627d549559e4ab5c35fcbf0321af1dcfd7`

- `exp/helio/echoes/probes/t630_-0.001/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/echoes/probes/t630_-0.001/log` — SHA-256 `c15ce56461e62df0dcf7480be304ca16c5e0844e1eae80663812610d47bb4c16`

- `exp/helio/echoes/probes/t630_-0.001/solar.mesa` — SHA-256 `637502de3e52e32c8c76462140d6c654af92942930d508e95a8e4f23064ce70a`

- `exp/helio/echoes/probes/t726_+0.001/freqs_summary.txt` — SHA-256 `0e255cfab3cd9baf938602fe7ccb266a1aff0a5e9c5699cc4e6c61835e55eb29`

- `exp/helio/echoes/probes/t726_+0.001/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/echoes/probes/t726_+0.001/log` — SHA-256 `8c5a27f02728b7388c3299ed18ac926ad66d68f1e64464abfe64e2a1a8fdfafc`

- `exp/helio/echoes/probes/t726_+0.001/solar.mesa` — SHA-256 `4eddfdc13adafea4d77653414e774a61c4abc47dc02b7a302cd8bdf83d371727`

- `exp/helio/echoes/probes/t726_-0.001/freqs_summary.txt` — SHA-256 `8726d4d340d7c4044750fed7639d8b1c791ae8e51931582783ddc3dae0b20153`

- `exp/helio/echoes/probes/t726_-0.001/gyre.in` — SHA-256 `0e8191162f70c4dc05e124f3122ea734f534f861511c7163989a923e6ee05ac5`

- `exp/helio/echoes/probes/t726_-0.001/log` — SHA-256 `1a1a574b98ba40915135fcd36c94aee677c7fdd68f088ca9377268c39e44956b`

- `exp/helio/echoes/probes/t726_-0.001/solar.mesa` — SHA-256 `31cbb51b0675a3f00663b49ebb972b3699db0a398321084a043e95d18a28f1a6`

- `exp/helio/echoes/results/response.csv` — SHA-256 `e517381748371538dc958bed42f8061c9a91770b0eede4fcb8ef572491590399`

- `exp/helio/echoes/results/mirrors.csv` — SHA-256 `e69f57abc85d93ac7e9307f3aa264e8ee6a75042c763b5a3858688092b7aad37`

- `exp/helio/echoes/results/parity.csv` — SHA-256 `f0ece7a704017a34d0083291c6fc1e57c9af9a0e06e26d6d824362eb16fdb46e`

## AST-20261212T100406-3756bf — Primeira recuperação de centros em 28 bandas

**Registo:** 2026-12-12T10:04:06+00:00 · **Tipo:** execution · **Estado:** failed

**Motivo:** Alargar a gama de ordens.

**Método e parâmetros:** Ajuste GOLF e simulação com um arranque por realização.

**Resultado e limitações:** Sem convergência no índice 96. Preservados os centros observados.

**Impacto no artigo:** Não usar como conjunto de simulações completo.

**Ficheiros no momento do registo:**

- `exp/helio/echoes/early/extract.py` — SHA-256 `ab7077a8ffca3d8a34492917f1ddd241e6a1d39a4aebd0f60e4f17968e31dc5f`

- `exp/helio/echoes/early/data/peaks.csv` — SHA-256 `785b1a31a0b7527dca780157544d857427226396cd93e0f835df4e24d6531fb1`

- `exp/helio/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

## AST-20261212T100406-fe088a — Hélio e convecção em 42 frequências

**Registo:** 2026-12-12T10:04:06+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Testar a interpretação da fase, sensibilidade ao corte e previsão entre graus.

**Método e parâmetros:** Repetição com dois arranques de recurso. Projeção variável e 300 simulações, semente 41196. Comparação BiSON e MESA.

**Resultado e limitações:** Centros originais reproduzidos. Hélio perto de 706 s condicionado ao ajuste. A componente convectiva piora o RMS de previsão dipolar GOLF. Testes condicionais, sem identificação única.

**Impacto no artigo:** Camadas, secções 2–3. Distinguir deteção de localização.

**Ficheiros no momento do registo:**

- `exp/helio/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/helio/echoes/analyse.py` — SHA-256 `ef680dd5c965a328e654f3b5f79c2810df71f3f9d74676e475a6d87a217fca47`

- `exp/helio/echoes/extract.py` — SHA-256 `6e74ab41c529b0e66e3186eec33e09a3b88bcdcedbefc73023149003cd35806c`

- `exp/helio/echoes/nulls.py` — SHA-256 `62405198a2c85c5ff94c9474693100b2c2d875e864b214815fbd5ee5118d755f`

- `exp/helio/echoes/parity.py` — SHA-256 `74d742be0ee74465e91ad0f17a47712b4600015dab05d8ccd81351d1ca313f9d`

- `exp/helio/echoes/plots.py` — SHA-256 `7708fc1b2a299daec1df483840195c318527eeec6b423f05eb95425a4662fc9c`

- `exp/helio/echoes/probe.py` — SHA-256 `1ab393079ec539894df5abc4f2f9c6bf58be86732d5ccb17f652a49f7c032328`

- `exp/helio/echoes/scan.py` — SHA-256 `d8ca4ce51f8c34205839163d8d79a58db595262c94215dd15400841ac19f1cbd`

- `exp/helio/echoes/data/mc.npy` — SHA-256 `84cbfa980bf2ab61bc2f1212d5bdf63db34c23a6fc7ce880b0f6bc6ce03c6c01`

- `exp/helio/echoes/data/peaks.csv` — SHA-256 `785b1a31a0b7527dca780157544d857427226396cd93e0f835df4e24d6531fb1`

- `exp/helio/echoes/fit.log` — SHA-256 `f9f1ab38ff811b979dd8dfa21c55b88bade68bfd00eeef177d921368861c8a1f`

- `exp/helio/echoes/results/fits.csv` — SHA-256 `26f61f68e05652826357c9b8f69132de3d87c58bfeb8575a86c8b2498074082c`

- `exp/helio/echoes/results/mirrors.csv` — SHA-256 `e69f57abc85d93ac7e9307f3aa264e8ee6a75042c763b5a3858688092b7aad37`

- `exp/helio/echoes/results/null.csv` — SHA-256 `0d54d7cf4f35a111acf6a2a2d11669fdac0d24e1cd055484d1d5961cf3e3eabd`

- `exp/helio/echoes/results/parity.csv` — SHA-256 `f0ece7a704017a34d0083291c6fc1e57c9af9a0e06e26d6d824362eb16fdb46e`

- `exp/helio/echoes/results/predict.csv` — SHA-256 `63270fd8692df24533fb8568641d8501d25f5d881dadf86c90c4a0771d81ec0d`

- `exp/helio/echoes/results/recovery.csv` — SHA-256 `3fd70ebaf0683bfce208058bd51a953ef286f17550935eb234b6b198ba88b059`

- `exp/helio/echoes/results/response.csv` — SHA-256 `e517381748371538dc958bed42f8061c9a91770b0eede4fcb8ef572491590399`

- `exp/helio/echoes/results/transfer.csv` — SHA-256 `9ceddb4020c254536ea4469bcc362100b5dba806b90bde768a2f6e576676d66a`

- `exp/helio/runs/modes/A/freqs_summary.txt` — SHA-256 `019020e02277f5f2d12b80a8d1ae90710c901bd221aa1217f3c0c45d18ad2daa`

- `exp/helio/runs/modes/G/freqs_summary.txt` — SHA-256 `9788e47e82f60b64dbe156b9213e1ea47accbf038396045c43249a690b80b75e`

- `exp/helio/runs/modes/DA/freqs_summary.txt` — SHA-256 `c770fce9148206ece33265ebf5d24e710db6d19f6399aaa9534ba59201de7a47`

- `exp/helio/runs/modes/Newton/freqs_summary.txt` — SHA-256 `8a7c98d26090ab69b9ec09fc604031c03d8c26a835220b614b9d0c1434e82a77`

- `exp/helio/runs/refined/modes/Newton/freqs_summary.txt` — SHA-256 `8d3c718588c9bb5e3069d32cd68f2a2fca3463caf598f5b5c96d905565ad2079`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `meta/baseres/sun/dados/GOLF_Lazrek1997.csv` — SHA-256 `3315a84fa8e1eea2cb831f3446a38d073b05dbc0405b753cfc03d17f53d1522d`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

## AST-20261212T100406-fb9740 — A profundidade ambígua das camadas solares

**Registo:** 2026-12-12T10:04:06+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Documentar a extensão e os controlos físicos.

**Método e parâmetros:** Texto em duas colunas, referências Houdek e Gough, Verma, Gupta e Broomhall, três figuras, compilação Tectonic e inspeção visual.

**Resultado e limitações:** Três páginas. Limitações do termo convectivo e da largura imposta incluídas.

**Impacto no artigo:** Complemento autónomo ao artigo sobre rotação.

**Ficheiros no momento do registo:**

- `meta/report/camadas.tex` — SHA-256 `e8b0b11ff978a99c628963291ec534bc9cddef17229181bed5c389819f356a8a`

- `meta/report/helio/echoes/helium.pdf` — SHA-256 `1a055eca124d0737d215d679bdf175d47475b5464bf5552d68fac3917dc364c4`

- `meta/report/helio/echoes/mirror.pdf` — SHA-256 `573c02d72f3ba26445317c1bd8432467ada71c1195aad6b87b294c089c93879b`

- `meta/report/helio/echoes/prediction.pdf` — SHA-256 `2f16bc87d50ef290e647b0f6711fe5c5a8dbcd042fb99c64441a84d47515a8ab`

- `exp/helio/README.md` — SHA-256 `299d63551b903813b61793c3e734b47500c2d2764e1f2022d18d928e08ae5502`

- `exp/helio/echoes/README.md` — SHA-256 `bf3c3eea29f9f7feb6cd978d1a0bda90d010398eb9cfe4fc2b6600caef42d891`

- `exp/helio/echoes/camadas.pdf` — SHA-256 `8a45f110afe2aaace9f58e21b6fa7b297ae194c26a2df89bc9d6413dd2613f84`

- `exp/helio/echoes/plots.py` — SHA-256 `7708fc1b2a299daec1df483840195c318527eeec6b423f05eb95425a4662fc9c`

## AST-20261212T110718-4cbee3 — Fluxos de neutrinos e alteração temporal da captura no azoto-14

**Registo:** 2026-12-12T11:07:18+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Testar a degenerescência térmica da velocidade do som e separar a resposta imediata da memória química.

**Método e parâmetros:** Reinícios curtos de N, N refinado e DA. Nova evolução completa com metade da taxa de captura, controlo tardio e acerto da idade final. Verificação por soma dos perfis, histórico e frequências adiabáticas.

**Resultado e limitações:** R90 do boro-8 de 0,07796 R em N. Com a taxa reduzida, o fluxo CNO é 6,77 ou 4,83 vezes 10^8 cm^-2 s^-1 para intervenção tardia ou desde a formação. A diferença na separação radial fica abaixo da mudança de resolução.

**Impacto no artigo:** Secções 19 e 20. Usar matched na comparação à mesma idade. O fator dois é um teste de sensibilidade sem recalibração.

**Ficheiros no momento do registo:**

- `exp/helio/atlas/rate/birth/inlist` — SHA-256 `bb4fb64f3e3dbf14207be4143b27a3065eae3b102627919d490be01bed9360b8`

- `exp/helio/atlas/rate/late/inlist` — SHA-256 `af94b21cb6d36c6f81ed3e9b52f7b0551a2baa5bd8d1e2cbb9a9cb3e678730da`

- `exp/helio/atlas/rate/birth/run.log` — SHA-256 `e046d10d9aeb19005baa4518a1400f6050ecbe79fbe1b244eafaba6e72024bc9`

- `exp/helio/atlas/rate/late/run.log` — SHA-256 `4e5490f5a616d6308e4cf0a52045a8e9924c05c814e715a867033b31c98bf755`

- `exp/helio/atlas/rate/birth/solar.profile` — SHA-256 `af4126d338c550244793257c7faf35996c94f34e4d0fb156506fe27686601307`

- `exp/helio/atlas/rate/late/solar.profile` — SHA-256 `2e82e1a41195f1fc89274a105f0c5aa6e87a48970eff26d8eacdfaaa1f114d9e`

- `exp/helio/atlas/rate/birth/solar.mesa` — SHA-256 `b562891fce2e5c66fd0544eabe45bbf26c54837cdee0b1084546c9d66db77d6f`

- `exp/helio/atlas/rate/late/solar.mesa` — SHA-256 `694d0a70983f03235fad4844d2a727ba4af50f264bea0e9d9c4e7cccae5aa42f`

- `exp/helio/atlas/rate/birth/LOGS/history.data` — SHA-256 `f813b094c840b2215278a34c5181f9527a0f9e9207897c6a035e2b581c51b252`

- `exp/helio/atlas/rate/late/LOGS/history.data` — SHA-256 `07d4e4fbcfa3495cdb069c23c71673b6193f72e8379ffb1158907dda29e04e41`

- `exp/helio/atlas/rate/birth/profile_columns.list` — SHA-256 `f3fc2fc9146724942da8a419ba7c39052fd10a60daca1ea87ff780465fce5225`

- `exp/helio/atlas/rate/late/profile_columns.list` — SHA-256 `f3fc2fc9146724942da8a419ba7c39052fd10a60daca1ea87ff780465fce5225`

- `exp/helio/atlas/rate/birth/history_columns.list` — SHA-256 `38e72f3b220cb9da07b579b36aae2e156d7aed0d56adcec20a084e4a6c3f0695`

- `exp/helio/atlas/rate/late/history_columns.list` — SHA-256 `38e72f3b220cb9da07b579b36aae2e156d7aed0d56adcec20a084e4a6c3f0695`

- `exp/helio/atlas/nuclear/DA/inlist` — SHA-256 `a4efe03f3c68ad8f68fe11dc6fed5a863e34219a3aff727d3b54e020d3010cda`

- `exp/helio/atlas/nuclear/N/inlist` — SHA-256 `1c8b704781ddd506eb3bbe6664cc982541e874a5bad9f38d3df394a366497ce1`

- `exp/helio/atlas/nuclear/Nshort/inlist` — SHA-256 `2915094092cefe09be253a8fe08a2d695828d670644d046ed746ce19b8b0cead`

- `exp/helio/atlas/nuclear/fine/inlist` — SHA-256 `bc44e1a4f807bec264625c159c3f3ec6ff3b08d6a1bf18c4a50c085ca96f9c23`

- `exp/helio/atlas/nuclear/DA/run.log` — SHA-256 `dcd1ce8cefa1739a2db2e1e6c7e142f772f7ecb3eab5bba590a54235f301b631`

- `exp/helio/atlas/nuclear/N/run.log` — SHA-256 `99dc6a27b353da00415e102fb6c63563d7474a32b25d70d519ab37b5805c9c42`

- `exp/helio/atlas/nuclear/Nshort/run.log` — SHA-256 `cf200ee714ec6b9b17b94cc1803e5c5efb2f72b76e2f0cbe210ed65731aac200`

- `exp/helio/atlas/nuclear/fine/run.log` — SHA-256 `1c55cd20068b3f1205d384510e3f2858b9727bda1e0f8c832bd18ebba6537ea7`

- `exp/helio/atlas/nuclear/DA/solar.profile` — SHA-256 `16dd2f8646408460d8e7f3793754c5ddf3093705f50dc69c455c6d7e8d942938`

- `exp/helio/atlas/nuclear/N/solar.profile` — SHA-256 `61dbdbb6ba09b01aee9278ff21ba6cc9fe1f41a6294466ad792b35c8552bc751`

- `exp/helio/atlas/nuclear/Nshort/solar.profile` — SHA-256 `791d5c75da28e4cc3637bdfd9f84e6fd26cfe99fc50cb534e4dec7278615854b`

- `exp/helio/atlas/nuclear/fine/solar.profile` — SHA-256 `c0101c818ed2556388b4aeecbcef75a34a4b1292317255c2c0896278f156f8c2`

- `exp/helio/atlas/nuclear/DA/solar.mesa` — SHA-256 `f32c9c43500768fa8ac314866508b5d78beb93d04f39c68f7d4fed41b3b3b9e3`

- `exp/helio/atlas/nuclear/N/solar.mesa` — SHA-256 `ab8ad941fdce9d810c2fd10085d634bdd96d6ac186fc152772b4a0468309fdbe`

- `exp/helio/atlas/nuclear/Nshort/solar.mesa` — SHA-256 `dde9623607642487f01040be533390dec630ff191fbd219a863a681321f85d45`

- `exp/helio/atlas/nuclear/fine/solar.mesa` — SHA-256 `8c7e90206cef26621a5e9c2e60cec363b9e678c4516d6a4132c8c94ccceff977`

- `exp/helio/atlas/nuclear/DA/LOGS/history.data` — SHA-256 `4d42f562415c02f5e01268183b9ff58200440a9efad921992b15da24ee58555d`

- `exp/helio/atlas/nuclear/N/LOGS/history.data` — SHA-256 `2e089196779429f7295b8ca5aa581ae9985c12cf9f856171445b6f747e3dd123`

- `exp/helio/atlas/nuclear/Nshort/LOGS/history.data` — SHA-256 `eb3c8757e5adb2842d4f2d630be4a032a05598f945ca0ee9840a87ecbbc59c2e`

- `exp/helio/atlas/nuclear/fine/LOGS/history.data` — SHA-256 `9d9f7cabc7492759c78ae15aae987346d3581d0f23a793c72864c921d5e8a4c0`

- `exp/helio/atlas/nuclear/DA/profile_columns.list` — SHA-256 `f3fc2fc9146724942da8a419ba7c39052fd10a60daca1ea87ff780465fce5225`

- `exp/helio/atlas/nuclear/N/profile_columns.list` — SHA-256 `f3fc2fc9146724942da8a419ba7c39052fd10a60daca1ea87ff780465fce5225`

- `exp/helio/atlas/nuclear/Nshort/profile_columns.list` — SHA-256 `f3fc2fc9146724942da8a419ba7c39052fd10a60daca1ea87ff780465fce5225`

- `exp/helio/atlas/nuclear/fine/profile_columns.list` — SHA-256 `f3fc2fc9146724942da8a419ba7c39052fd10a60daca1ea87ff780465fce5225`

- `exp/helio/atlas/nuclear/DA/history_columns.list` — SHA-256 `38e72f3b220cb9da07b579b36aae2e156d7aed0d56adcec20a084e4a6c3f0695`

- `exp/helio/atlas/nuclear/N/history_columns.list` — SHA-256 `38e72f3b220cb9da07b579b36aae2e156d7aed0d56adcec20a084e4a6c3f0695`

- `exp/helio/atlas/nuclear/Nshort/history_columns.list` — SHA-256 `38e72f3b220cb9da07b579b36aae2e156d7aed0d56adcec20a084e4a6c3f0695`

- `exp/helio/atlas/nuclear/fine/history_columns.list` — SHA-256 `38e72f3b220cb9da07b579b36aae2e156d7aed0d56adcec20a084e4a6c3f0695`

- `exp/helio/atlas/matched/inlist` — SHA-256 `af94b21cb6d36c6f81ed3e9b52f7b0551a2baa5bd8d1e2cbb9a9cb3e678730da`

- `exp/helio/atlas/matched/run.log` — SHA-256 `b09aeaaa6d2049e7ff88ae99c7000c35f10671414c9f194f5c38737764ca63ee`

- `exp/helio/atlas/matched/solar.profile` — SHA-256 `2f32674fe6a5816198d86c7cde2867095eabd03ec6c4f680e5efd3382e659cc3`

- `exp/helio/atlas/matched/solar.mesa` — SHA-256 `5871626d58044b2c8b54faed0fe836b8fa8250964659c4ec8b1bba80b67ebb53`

- `exp/helio/atlas/matched/LOGS/history.data` — SHA-256 `70f6b729386c8c4bab1f8bee6a2e42e8326912f103bfccda5e31fdab9674af68`

- `exp/helio/atlas/matched/profile_columns.list` — SHA-256 `64b70a950afa2f343b123d6993de3357912ea1f924ae9cc6aecd6280051dd4b9`

- `exp/helio/atlas/matched/history_columns.list` — SHA-256 `25ef4a305ea346cd628258262ccddac25bf27d5f894cc92335081e2e7718becc`

- `exp/helio/runs/Newton/solar.mod` — SHA-256 `cae5f2ae089ceb2643e9039501a1265efed1ce26f17fa6cd63fc0d91ad4d36fd`

- `exp/helio/runs/refined/Newton/solar.mod` — SHA-256 `e264c22462529cc1b432954426b59a79ce01163d10a2125c4e32926453953715`

- `exp/results/solar_experiments/trials/DA/solar.mod` — SHA-256 `24b30d4313a79baf7ce73ab0f97de055f11346d95cfdb9e14a724dfa0b4a9be3`

- `exp/helio/atlas/cycle.py` — SHA-256 `7300ef015c813e533b583d751bec32d708755899d9eee5327cc05be096bfc068`

- `exp/helio/atlas/rate.py` — SHA-256 `23e3fb49bed79b6f92f079027cbb31c294d60135dd9a10f60f4c7e442f75a02a`

- `exp/helio/atlas/match.py` — SHA-256 `e71d3c2335ef40f4804eaec583fad083728278cd1c4908551a29a58e514a1758`

- `exp/helio/atlas/nuclear.py` — SHA-256 `283efc602cfc6928d62d186504f750a204a7b6392c3c8f6d5bb8b19a3e61826a`

- `exp/helio/atlas/analyse_atlas.py` — SHA-256 `4e0c33358767891ab5ccd2bfece2c6d2f32ef798c5c88a647e5ad997dbb3aee2`

- `exp/helio/atlas/final/A_surface.csv` — SHA-256 `ee42227bd49aca87d2a96781709f32138bcd5eba007bd0678ecc15d45d4600c8`

- `exp/helio/atlas/final/DA_shells.csv` — SHA-256 `ddf11a06826b71a59796dbd8c8e24cb48f97460b2828f2f72c75b34bcac86591`

- `exp/helio/atlas/final/DA_surface.csv` — SHA-256 `c073fbe66c8e85d7c4b97c7c6fa3944ace5b001f44434ff1d95ba8c13f7e7c28`

- `exp/helio/atlas/final/G_surface.csv` — SHA-256 `c0c7b7770b83da62ee1d88d8a873e814f7590b0624d03dfda69fde033092faa3`

- `exp/helio/atlas/final/N_shells.csv` — SHA-256 `c453328ebbe92c1dccb0c8538446082886b1eca223b1bce4716dde21322bfe9e`

- `exp/helio/atlas/final/Newton_surface.csv` — SHA-256 `9ac47dfe0c196c7abc092984f6759e53930d5633351a80fa87c4a75e480171ae`

- `exp/helio/atlas/final/Nshort_shells.csv` — SHA-256 `8c292e5c6312b9c65eba894860b26e0833f3a0639a2a8363bdcc2298152c4f44`

- `exp/helio/atlas/final/birth_shells.csv` — SHA-256 `3614a8251edae168536248c7c617d271b725601ea6eea8baad30849f9fcbbb93`

- `exp/helio/atlas/final/fine_shells.csv` — SHA-256 `d9ca304bce8463837f493749fdd2f1bf2e2695e9174bb8b726975d80cc08c918`

- `exp/helio/atlas/final/flux.csv` — SHA-256 `b083f5b430ca9dcd98fefe50c00b3f7758c170a9b63955ba87c52c205c16d1e9`

- `exp/helio/atlas/final/gravity.csv` — SHA-256 `383a478b5fcd18aebcf4933cdb3f434a28b01d4d9ff5207f62dfeae856e9a8f8`

- `exp/helio/atlas/final/late_shells.csv` — SHA-256 `b525a0b8b619c1f663517ad0b7e5080cb7efa918dc60087bae2ffdbf8e08f8ba`

- `exp/helio/atlas/final/matched_shells.csv` — SHA-256 `9b82f4af62a8e97dbb5c97d84dd01cb7c6345e0bd9208411c38525e57f157aea`

- `exp/helio/atlas/final/refined_surface.csv` — SHA-256 `2f9ba6316ff1499adc4aa006962db9ed4aef5fab8ec7a1884551fcbaf8ed9366`

- `exp/helio/atlas/final/sensitivity.csv` — SHA-256 `d0cf8be8ff287787bead006541de305a778a36263822f1f6810411179bdd71e9`

- `exp/helio/atlas/final/surface.csv` — SHA-256 `d50f63e701630cc1c0b4946ef089e7bc1f8ea24c3c61d500a2f22c32199bea8c`

- `exp/helio/atlas/cycle/seismic.csv` — SHA-256 `ed170820d87e66236d180076d0c80943aa3eb4d6d5a3277871a60f755e2d5f93`

- `exp/helio/atlas/match.log` — SHA-256 `bfd3733316247fa22461965821c3571e6a59685a7188ae3855c3dce84148ba72`

- `exp/helio/atlas/final.log` — SHA-256 `feca652b7ded06b5aff5a635942530780d8a5040a86716a42f3643b4e64b056e`

## AST-20261212T110718-43275f — Desdobramento por grau, razões e interferência acima do corte acústico

**Registo:** 2026-12-12T11:07:18+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Procurar consequências observáveis dos modos de interior e das ondas que escapam.

**Método e parâmetros:** Comparar três desdobramentos em 150 simulações. Verificar transferência da correção radial, covariâncias de razões e cospectro de blocos GOLF com nova procura sobre 2000 reamostragens.

**Resultado e limitações:** 63/150 amplitudes entre graus atingem a observada. Recorrência de 69,85 microHz no cospectro de Paris. Conservados ensaios de desenvolvimento em pilot e tabelas anteriores em trial, preliminary e results.

**Impacto no artigo:** Secções 12, 16 e 17. Nem produtos simultâneos nem ajustes partilhados são observações independentes.

**Ficheiros no momento do registo:**

- `exp/helio/atlas/hips.py` — SHA-256 `c237f3e92a338fdc07fc9c6a26cfe189b83b0a9568534fbbf6dab97e849819f3`

- `exp/helio/atlas/degrees.py` — SHA-256 `7fdd1d013f0de1b7d36314be26c84b2af16cdaa07fddc7c823cf1d040462c22e`

- `exp/helio/atlas/ratios.py` — SHA-256 `c9f3827f53822d1965c13b8a59cbb15457532f5832f7aea537192653d9b6e600`

- `exp/helio/atlas/figures_atlas.py` — SHA-256 `82c5e9b2fee89e7fae24a684ca06e38a50ee90fc13bd4e43c092f0f8833468e5`

- `exp/helio/atlas/degrees.csv` — SHA-256 `ac80af9077d5abb030dba78095cdeae8e96908ed2e2ead04f8943f66dd61eb75`

- `exp/helio/atlas/ratios.csv` — SHA-256 `61388f44aa6973dff05d44176ea76005e6ba071505fa17b69ae10e09ea46faca`

- `exp/helio/atlas/ratios_cov.csv` — SHA-256 `9e7a52a60f4f53e0f9da1da3fedebd1796c4630ac47e15632d742560d6c2d456`

- `exp/helio/atlas/hips/0_PM2.csv` — SHA-256 `41297e86014e441b6cedbe4a1d14e786f94f67ba95ef9b490e564e65d969007c`

- `exp/helio/atlas/hips/0_all.csv` — SHA-256 `4120fd470671a7ff09c80ce552ab8d26a4eccd7e9fb480a634e2cc19970adb64`

- `exp/helio/atlas/hips/0_control.csv` — SHA-256 `a3e6d43d8ada06180aa8b18eb32c8747a128e4569bfdf6efb789ee3825ea7bda`

- `exp/helio/atlas/hips/0_cross.csv` — SHA-256 `589b27e72b128bd4eed29f423427b779693c71528ceaff3c469e01b879e35990`

- `exp/helio/atlas/hips/0_crosspower.csv` — SHA-256 `51e0de03a8993be6f6992a93abb6ecbd0e41ab01a6a6cfb9b5490fbd75cff0a2`

- `exp/helio/atlas/hips/0_difference.csv` — SHA-256 `93a21dafc8cb3bcf73a0fb5298bac5d963ebcabe6796c99b1232b1f5e1256a6b`

- `exp/helio/atlas/hips/0_imag.csv` — SHA-256 `772e7cf60edca3f11ce7080f3a1af3dbbdda11e6884964c669dfe243a4247ceb`

- `exp/helio/atlas/hips/2_PM2.csv` — SHA-256 `95bab7e6b06d5b935b0474beaac4629d46565f03bcf9cf710b9975f9874d50a4`

- `exp/helio/atlas/hips/2_all.csv` — SHA-256 `a79fa84965b1a7aaafd1f44f88151c6efe68022e82aea6c69546acab23c28540`

- `exp/helio/atlas/hips/2_control.csv` — SHA-256 `955fa7779a38d4202924cfb2186280c242c28c2c662d0d21dd092edffd36b89b`

- `exp/helio/atlas/hips/2_cross.csv` — SHA-256 `4f2c58cc264279c425a319b9b4672070f76a4f8cd19e324b9c6603e36a0cb479`

- `exp/helio/atlas/hips/2_crosspower.csv` — SHA-256 `aa413c172f002ac18659709ba53469f55090e9f48e17d69d48437455b3e99e2d`

- `exp/helio/atlas/hips/2_difference.csv` — SHA-256 `d9fc6c2b6366e98e5f7cdd7be9578a10d31ffe6badda023920ee7184f2998aa8`

- `exp/helio/atlas/hips/2_imag.csv` — SHA-256 `3518fa06a0312ccd2e2f85e5d3afe5902b56f9c7879a3fea929dbade301c5e75`

- `exp/helio/atlas/hips/summary.csv` — SHA-256 `57c072d9151b05688598c87125f981217fa024c416ee786b7b4622efad1fefa6`

- `exp/helio/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/helio/obs/primary.npz` — SHA-256 `75666614bf55a5becae42617fb7aa3d19f45357ba8ba697e144f9f2d9222e4f5`

- `exp/helio/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/helio/echoes/data/mc.npy` — SHA-256 `84cbfa980bf2ab61bc2f1212d5bdf63db34c23a6fc7ce880b0f6bc6ce03c6c01`

- `exp/helio/echoes/data/peaks.csv` — SHA-256 `785b1a31a0b7527dca780157544d857427226396cd93e0f835df4e24d6531fb1`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `meta/baseres/sun/dados/GOLF_Lazrek1997.csv` — SHA-256 `3315a84fa8e1eea2cb831f3446a38d073b05dbc0405b753cfc03d17f53d1522d`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `meta/baseres/sun/dados/BiSON_Davies2014.txt` — SHA-256 `74028237315d565771058730c88a92b2227feaaf8773a89a80b5d38a7009da36`

- `exp/helio/runs/modes/static/freqs_summary.txt` — SHA-256 `50782468c061f6628f08fb65816a20631ce73d774790d463d6ac97c26eaf28e7`

- `exp/helio/runs/modes/spin/freqs_summary.txt` — SHA-256 `792e29908b7312a9efbc51f5ef65d7c6e6c76add117a8e9f2062042539580455`

## AST-20261212T110718-f53a2f — O alcance dos modos p e g e a compensação no par de grau quatro

**Registo:** 2026-12-12T11:07:18+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Verificar a resposta ao núcleo emissor de boro e a robustez de dois candidatos f/g perante os modos vizinhos.

**Método e parâmetros:** Impor perfis em estruturas MESA e integrar no GYRE. Refazer a otimização espectral. Integrar deslocamentos, verificar beta, confrontar alterações na composição e na convecção. Usar ângulos entre planos e controlos de pares contíguos em duas quadraturas.

**Resultado e limitações:** Um excesso de 430 nHz abaixo de R90 altera os dipolos p em 0,76 nHz. Depois do ajuste, os dipolos g diferem 83,15 nHz. No par −5 e −4 a mediana da fração residual é 0,210, mas a retenção DY–DZ fica em 0,841. Não há deteção de modos g.

**Impacto no artigo:** Secções 18 e 21–24. O teste de compensação foi sugerido após observar o par. Apenas quatro estruturas no controlo principal. O par não é invariante.

**Ficheiros no momento do registo:**

- `exp/helio/atlas/spectra.py` — SHA-256 `8af68b53637426ec2fe1bfa409b6f3b5ae38a798c1f29ca230adfe9dd27c9082`

- `exp/helio/atlas/overlap.py` — SHA-256 `f3c8f0facdf246849e4e50ccdf477b40964381d20f6393515d8664bd92298931`

- `exp/helio/atlas/rotation.py` — SHA-256 `846f3892824a5c078c2a4e71760ae9728ac0fb739c163f0e7f0e4dee07190b30`

- `exp/helio/atlas/mixed.py` — SHA-256 `b2afebcdca6d9e085789a7cbc116de165dbd127e27c8ca2e90f4f5dfc3a40376`

- `exp/helio/atlas/branches.py` — SHA-256 `a219be5248a921d5181ccc4062f4d551193c4308ab023830d8bf8083be494589`

- `exp/helio/atlas/grid.py` — SHA-256 `636e375c885b5a6714fc2cf7225eb4eee289e47552c57e116c6bb45b624c0c96`

- `exp/helio/atlas/paired.py` — SHA-256 `17a73ec0701a6afb3ca5ac5049abca77e254ad921925481e0b5a50525c0b2e2b`

- `exp/helio/atlas/subspace.py` — SHA-256 `6fe44c9b4ce5e4e41f0753056c2cbcf74d0c9ee956e6f08d1e2a56ec05085446`

- `exp/helio/atlas/compare_pairs.py` — SHA-256 `0befce6b1993319bd91ea364caa1ace8f688616ac7bf71a8e9a52848c6d07097`

- `exp/helio/atlas/rotation.csv` — SHA-256 `5640da19c5ae741b7aa0e5d819fc371c350664e97f953859b31806787888c104`

- `exp/helio/atlas/subspace.csv` — SHA-256 `5d00742d168d211cdfed3459d61b9f2c451be38588d71f11a1c2297d74bfe890`

- `exp/helio/atlas/mixed/branches.csv` — SHA-256 `74b4f02c84beb8d817f2ae2d86eb0bba0b559c52d0df3ba67a467398078b03a7`

- `exp/helio/atlas/mixed/candidates.csv` — SHA-256 `90900da2839bba626efa3cb4b68a7a55f25c5eadfa60444caf3de654227173ea`

- `exp/helio/atlas/grid/test.csv` — SHA-256 `b4a175547699bb3d6e8eac63e82ed032c5f280abeafde17cec360971f8bf0874`

- `exp/helio/atlas/kernels/gfineouter/solar.mesa` — SHA-256 `7c487a177a8c233bc3d73ff724464ef2737e284fd8f7b59b2f940720977a6ed3`

- `exp/helio/atlas/kernels/gfineouter/freqs_summary.txt` — SHA-256 `12b7d2f8fcfcf5fd7bffa7508877efee5a62438d3fc76af10e9292439eff9f15`

- `exp/helio/atlas/kernels/gfineouter/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/helio/atlas/kernels/pNrigid/solar.mesa` — SHA-256 `8de907059ef8712c79cf5e10600b00eed0b4479c5e3d3d49133b8c52507611d5`

- `exp/helio/atlas/kernels/pNrigid/freqs_summary.txt` — SHA-256 `6ef645edb3c114e210743caa4e1f40118a02a41b5663824500071d0fc3a01d11`

- `exp/helio/atlas/kernels/pNrigid/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/helio/atlas/kernels/pNouter/solar.mesa` — SHA-256 `0e8b176e076bc1ef42f330d3ab108d2923d8dbdf5ddf0d3739e782a1ccf87450`

- `exp/helio/atlas/kernels/pNouter/freqs_summary.txt` — SHA-256 `431c7b264c2cb2e639dc637e84dd0635649608e4ce89c0bafe620590687a87b6`

- `exp/helio/atlas/kernels/pNouter/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/helio/atlas/kernels/pfineboron/solar.mesa` — SHA-256 `199257658b2b203a816b4e1ba0f292609a53e3a1aedb533cab5813b9ba032d2f`

- `exp/helio/atlas/kernels/pfineboron/freqs_summary.txt` — SHA-256 `8f8c77e7091701b2337d36bef9adb89b892df6c6fce17260029bef7151312035`

- `exp/helio/atlas/kernels/pfineboron/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/helio/atlas/kernels/gfinerigid/solar.mesa` — SHA-256 `3475314d020a20bcc78f926e1741cd14ebfb22d3c536dd243d4a4078fdf75c3f`

- `exp/helio/atlas/kernels/gfinerigid/freqs_summary.txt` — SHA-256 `f5c52d53fbbd4982229089a9a4875d5357aa31d844db55973505dba7a25071dc`

- `exp/helio/atlas/kernels/gfinerigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/helio/atlas/kernels/Nouter/solar.mesa` — SHA-256 `0e8b176e076bc1ef42f330d3ab108d2923d8dbdf5ddf0d3739e782a1ccf87450`

- `exp/helio/atlas/kernels/fineboron/solar.mesa` — SHA-256 `199257658b2b203a816b4e1ba0f292609a53e3a1aedb533cab5813b9ba032d2f`

- `exp/helio/atlas/kernels/gNboron/solar.mesa` — SHA-256 `b5b5d642f509e413df969264aad5029df6c9637acc9cc90165fd0b43a63cf862`

- `exp/helio/atlas/kernels/gNboron/freqs_summary.txt` — SHA-256 `cbea22e4696727692d933d4657bd0a3877ff61c16bf331af5382629a693a4755`

- `exp/helio/atlas/kernels/gNboron/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/helio/atlas/kernels/Nrigid/solar.mesa` — SHA-256 `8de907059ef8712c79cf5e10600b00eed0b4479c5e3d3d49133b8c52507611d5`

- `exp/helio/atlas/kernels/pNboron/solar.mesa` — SHA-256 `b5b5d642f509e413df969264aad5029df6c9637acc9cc90165fd0b43a63cf862`

- `exp/helio/atlas/kernels/pNboron/freqs_summary.txt` — SHA-256 `5883e66476aa8e7bc2c0ddc81cebc2f467a13ce874ed12442c9a70ef249fa5b5`

- `exp/helio/atlas/kernels/pNboron/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/helio/atlas/kernels/pfineouter/solar.mesa` — SHA-256 `7c487a177a8c233bc3d73ff724464ef2737e284fd8f7b59b2f940720977a6ed3`

- `exp/helio/atlas/kernels/pfineouter/freqs_summary.txt` — SHA-256 `d7869654dbe4fdb7f14d89cb72437a8fdd0661874e95b0e2ce5b94d38a98c492`

- `exp/helio/atlas/kernels/pfineouter/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/helio/atlas/kernels/pfinerigid/solar.mesa` — SHA-256 `3475314d020a20bcc78f926e1741cd14ebfb22d3c536dd243d4a4078fdf75c3f`

- `exp/helio/atlas/kernels/pfinerigid/freqs_summary.txt` — SHA-256 `a02c1338735854ecd443de98480665cfba19152320115d69d1ff6b24499e398d`

- `exp/helio/atlas/kernels/pfinerigid/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/helio/atlas/kernels/gfineboron/solar.mesa` — SHA-256 `199257658b2b203a816b4e1ba0f292609a53e3a1aedb533cab5813b9ba032d2f`

- `exp/helio/atlas/kernels/gfineboron/freqs_summary.txt` — SHA-256 `44d14cb0b31c79954c95f9e7a209c392970966c4eb50adab1ef28c31cba098ea`

- `exp/helio/atlas/kernels/gfineboron/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/helio/atlas/kernels/finerigid/solar.mesa` — SHA-256 `3475314d020a20bcc78f926e1741cd14ebfb22d3c536dd243d4a4078fdf75c3f`

- `exp/helio/atlas/kernels/gNouter/solar.mesa` — SHA-256 `0e8b176e076bc1ef42f330d3ab108d2923d8dbdf5ddf0d3739e782a1ccf87450`

- `exp/helio/atlas/kernels/gNouter/freqs_summary.txt` — SHA-256 `08c60263222ae99dffb4c72c475ae13234a2da4b2371b169a855a84387c9f4d6`

- `exp/helio/atlas/kernels/gNouter/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/helio/atlas/kernels/gNrigid/solar.mesa` — SHA-256 `8de907059ef8712c79cf5e10600b00eed0b4479c5e3d3d49133b8c52507611d5`

- `exp/helio/atlas/kernels/gNrigid/freqs_summary.txt` — SHA-256 `f6c5671277d5bc8388b9661e99f5968988d7311e631481a463f1b1cb5363eba0`

- `exp/helio/atlas/kernels/gNrigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/helio/atlas/kernels/fineouter/solar.mesa` — SHA-256 `7c487a177a8c233bc3d73ff724464ef2737e284fd8f7b59b2f940720977a6ed3`

- `exp/helio/atlas/kernels/Nboron/solar.mesa` — SHA-256 `b5b5d642f509e413df969264aad5029df6c9637acc9cc90165fd0b43a63cf862`

- `exp/helio/atlas/mixed/DA/wave--5_pg.txt` — SHA-256 `ee9170e4eb235ac8c2abe3f30e07446df6bdccd8c3048ba5c33c83841b03b371`

- `exp/helio/atlas/mixed/DA/wave--7_pg.txt` — SHA-256 `75d79c6d804241b90ba17c0563b31b4a3eace7f9919845532d0b13169c74f028`

- `exp/helio/atlas/mixed/DA/wave--3_pg.txt` — SHA-256 `76e1d63c72f9c2feb963049320caab591f0b9c838e7527019ea15c0c461adcfb`

- `exp/helio/atlas/mixed/DA/wave-+0_pg.txt` — SHA-256 `c9660affdafb76a0c0c30858f9179d2b6e85e956096ad6f3c81805fb64192f8a`

- `exp/helio/atlas/mixed/DA/wave--1_pg.txt` — SHA-256 `22323ddd9c2e284d8ab84efc2ca62af580f1dda2ad0193f2b4870a2aaca14912`

- `exp/helio/atlas/mixed/DA/solar.mesa` — SHA-256 `4eccb9735d5cac6785b0ad54335402206993c5b43d5af9612db1ced48bfc82ae`

- `exp/helio/atlas/mixed/DA/wave--8_pg.txt` — SHA-256 `f973d723ca4883b22b331da0601a4e53ac8cf1cf38f039cded40ce88a039b35e`

- `exp/helio/atlas/mixed/DA/wave--4_pg.txt` — SHA-256 `9c38b38dc56aaada63b4075dc12ede00a933eb2323bdf18d2389c0b9c170e8a1`

- `exp/helio/atlas/mixed/DA/wave--6_pg.txt` — SHA-256 `55f2c975e330a09af80497235304c118c15dc68fda55d040393ee4540dd3b8a5`

- `exp/helio/atlas/mixed/DA/freqs_summary.txt` — SHA-256 `6e083704d5738c00b3da279b9a4f6016eaeb22659140a92dde6833d16c5ea442`

- `exp/helio/atlas/mixed/DA/wave--2_pg.txt` — SHA-256 `5c39c0f4fbe070bee06eb8a6fd0b22b63f12f2991c42c1faa6703ea7967c5c87`

- `exp/helio/atlas/mixed/DA/gyre.in` — SHA-256 `e17bb4625abdfb6c2bf5422c754d2be29ca951c77ea61943d114612019745a6d`

- `exp/helio/atlas/mixed/Nouter/solar.mesa` — SHA-256 `0e8b176e076bc1ef42f330d3ab108d2923d8dbdf5ddf0d3739e782a1ccf87450`

- `exp/helio/atlas/mixed/Nouter/freqs_summary.txt` — SHA-256 `e85197a12429031431b814b3074f85f8ee41ef6342f81065465c3bfa27159696`

- `exp/helio/atlas/mixed/Nouter/gyre.in` — SHA-256 `23dda44c827d1f2c2a5fbeca0395c58e906d6dbbd9bec5ca3199748a72b8699f`

- `exp/helio/atlas/mixed/fineboron/solar.mesa` — SHA-256 `199257658b2b203a816b4e1ba0f292609a53e3a1aedb533cab5813b9ba032d2f`

- `exp/helio/atlas/mixed/fineboron/freqs_summary.txt` — SHA-256 `05393befabb044404073fa104f9c9597fb794cbe69ab11882c217fba71ed1ece`

- `exp/helio/atlas/mixed/fineboron/gyre.in` — SHA-256 `23dda44c827d1f2c2a5fbeca0395c58e906d6dbbd9bec5ca3199748a72b8699f`

- `exp/helio/atlas/mixed/G/wave--5_pg.txt` — SHA-256 `6c184a543d4227f8c7ad2615a52080ba98ebc09fa915dc4e08dc157118115f36`

- `exp/helio/atlas/mixed/G/wave--7_pg.txt` — SHA-256 `5c925956bc9604d88ad0fad09be757a99ee2cbc623bf3807897dc66f3a81f0b6`

- `exp/helio/atlas/mixed/G/wave--3_pg.txt` — SHA-256 `5e44a3453fd02db50bd73809f05f1ce9da9b972ebeb761fe6b8e53ad408eef5c`

- `exp/helio/atlas/mixed/G/wave-+0_pg.txt` — SHA-256 `2718b18cbff0196f1a5bc3131133661a94f8efded0c15e846d76492a905c5bf1`

- `exp/helio/atlas/mixed/G/wave--1_pg.txt` — SHA-256 `737d11ea2d459e427993eee302fe5dca2a38cd335e7402144f31f8fe298bc445`

- `exp/helio/atlas/mixed/G/solar.mesa` — SHA-256 `af02dd5e97cc26ac773c591d970211f3f66b2b27c4bf35dcef873fe68596d470`

- `exp/helio/atlas/mixed/G/wave--8_pg.txt` — SHA-256 `ababce071ec93d04810ebeac14c02a3baad4cf99c7561975bd148c30c4ea828b`

- `exp/helio/atlas/mixed/G/wave--4_pg.txt` — SHA-256 `589a3d0afcaf7c9698cfd589f0c61e70a9013e3daf999dffcd47d4a2611988a2`

- `exp/helio/atlas/mixed/G/wave--6_pg.txt` — SHA-256 `fc2958df65465459f76fbae685de5ba10aa30fc3dab9738f20fcfd658ac1fabe`

- `exp/helio/atlas/mixed/G/freqs_summary.txt` — SHA-256 `e4a750a186562cf39bf131ef04a9c32addab29bb07d60b9b29249c92221f0dda`

- `exp/helio/atlas/mixed/G/wave-+1_pg.txt` — SHA-256 `7ea74c7651ec215748f30f77e9c76f50e09bc00d59bc9c920669c67ef1ed44ea`

- `exp/helio/atlas/mixed/G/wave--2_pg.txt` — SHA-256 `880021f01bc8a78a0e8ba866c04c88b118e127e0bf00d4638c49a22acb13353c`

- `exp/helio/atlas/mixed/G/gyre.in` — SHA-256 `e17bb4625abdfb6c2bf5422c754d2be29ca951c77ea61943d114612019745a6d`

- `exp/helio/atlas/mixed/A/wave--5_pg.txt` — SHA-256 `35c8b309d9454e3b2fda7c7b7457486d79642bef2300b95cab11b931353dccd8`

- `exp/helio/atlas/mixed/A/wave--7_pg.txt` — SHA-256 `39ecc9267ed4aff1748ce87572250f8d51ac8e6780d2989c19a4d38a27cedaf4`

- `exp/helio/atlas/mixed/A/wave--3_pg.txt` — SHA-256 `ced4b17d4d588b22c9bce45c9bb2b6ca06cfbfe14a795a64ce4bbecb32640385`

- `exp/helio/atlas/mixed/A/wave-+0_pg.txt` — SHA-256 `639202e971e12feac12dafd78ad28f091b170f3e66520181f08a12af8d410ad7`

- `exp/helio/atlas/mixed/A/wave--1_pg.txt` — SHA-256 `7e955ac559d7329e6110e1390a532ad8e55e161171ad5135e9790afc8acec7cb`

- `exp/helio/atlas/mixed/A/solar.mesa` — SHA-256 `7cba86c0365f5f4980b19841c16b5a7945a730d236411fb25ba1507e44461bac`

- `exp/helio/atlas/mixed/A/wave--8_pg.txt` — SHA-256 `a9c3f05dafdb8b3825964002990eb54e3af420f2c76dcf242184ac1f05c84c8b`

- `exp/helio/atlas/mixed/A/wave--4_pg.txt` — SHA-256 `14552ac2885d9c5caa7afcd1bc2a4b9907413dc16e28a8bd07ff2e9badae823d`

- `exp/helio/atlas/mixed/A/wave--6_pg.txt` — SHA-256 `0acb682359166ce2de9ff3574a95223894ed4017fac5a4a12d051f78da313bd3`

- `exp/helio/atlas/mixed/A/freqs_summary.txt` — SHA-256 `4e88b8000813891506f6d9012098ab86147812969c5c099f0ca9ee68eb54b25d`

- `exp/helio/atlas/mixed/A/wave-+1_pg.txt` — SHA-256 `fa29c5ffad64d05e4ffffe984218e4ae875fae08b7e3c886574274a36124946a`

- `exp/helio/atlas/mixed/A/wave--2_pg.txt` — SHA-256 `656a2bb59a7c8fe88424febfaaa5db64730ad3f71520f88d79c175f95d93f7fe`

- `exp/helio/atlas/mixed/A/gyre.in` — SHA-256 `e17bb4625abdfb6c2bf5422c754d2be29ca951c77ea61943d114612019745a6d`

- `exp/helio/atlas/mixed/Nrigid/wave--5_pg.txt` — SHA-256 `4121fe64ffe3404e188090024026da05d8b8789f2055c5f62b3dd3af669f7608`

- `exp/helio/atlas/mixed/Nrigid/wave--7_pg.txt` — SHA-256 `9d9e52e7793ebf739f8249d21eb785ce685b7ac3dcaa4612d2507a708975bfc4`

- `exp/helio/atlas/mixed/Nrigid/wave--3_pg.txt` — SHA-256 `795236973012c16aceaa83f4eca491a3b07d614bbcd154f2412ad8d23d8eafd8`

- `exp/helio/atlas/mixed/Nrigid/wave-+0_pg.txt` — SHA-256 `82477e96ed7b2777efcecdfbb0264980d8304d473405aa6bd8ced3221d817374`

- `exp/helio/atlas/mixed/Nrigid/wave--1_pg.txt` — SHA-256 `9ed5f4d71878ce8fd4b607a8f9964603eba5e83389aef29a5bda23cb3d63ef12`

- `exp/helio/atlas/mixed/Nrigid/solar.mesa` — SHA-256 `8de907059ef8712c79cf5e10600b00eed0b4479c5e3d3d49133b8c52507611d5`

- `exp/helio/atlas/mixed/Nrigid/wave--8_pg.txt` — SHA-256 `5c8b8898c8b101cc1cbbe11909c7ed664f5afd0029981c560973cedf827d67d8`

- `exp/helio/atlas/mixed/Nrigid/wave--4_pg.txt` — SHA-256 `496e635c697ca83396655341e6adab3996b25d29fe595da7a631584d436c2458`

- `exp/helio/atlas/mixed/Nrigid/wave--6_pg.txt` — SHA-256 `0d1e5049476bad123904caae7caeb49c596e336b6600520b119a11b9b926d7bb`

- `exp/helio/atlas/mixed/Nrigid/freqs_summary.txt` — SHA-256 `dfe0bc2be1e48ced75607c4ed7efd676c1df1bfddd40ca8a3a219bbcbfe08132`

- `exp/helio/atlas/mixed/Nrigid/wave--2_pg.txt` — SHA-256 `5b238c19106359762eadbeefb49f14d58a40a108f83907227a0ae28dde376f99`

- `exp/helio/atlas/mixed/Nrigid/gyre.in` — SHA-256 `e17bb4625abdfb6c2bf5422c754d2be29ca951c77ea61943d114612019745a6d`

- `exp/helio/atlas/mixed/finerigid/wave--5_pg.txt` — SHA-256 `1be2d708c019c0f47ea4e31219d9df1cb244cf79bbc5ce9d3c1ede723c836911`

- `exp/helio/atlas/mixed/finerigid/wave--7_pg.txt` — SHA-256 `b7c1fb800d5ce3312486d125ef6bef5222552d0b261e02de5944ec9ba009fa0b`

- `exp/helio/atlas/mixed/finerigid/wave--3_pg.txt` — SHA-256 `2d6284862d8f626aa9a8f5ec59ba02e2a9188af5a6ad3bb10347017565d19bd2`

- `exp/helio/atlas/mixed/finerigid/wave-+0_pg.txt` — SHA-256 `00cf5538bfced8e54c5fed24c6895905aed104406d141ed273bfabfb0776ee39`

- `exp/helio/atlas/mixed/finerigid/wave--1_pg.txt` — SHA-256 `56ccb6224e1fe73e88a5626b3065dcca9da861784f8d57cd8128cb5f61d406f8`

- `exp/helio/atlas/mixed/finerigid/solar.mesa` — SHA-256 `3475314d020a20bcc78f926e1741cd14ebfb22d3c536dd243d4a4078fdf75c3f`

- `exp/helio/atlas/mixed/finerigid/wave--8_pg.txt` — SHA-256 `bdc597021d909d7e631ee10c9ee2fab2523180fc19d82539371e1ad8c263a115`

- `exp/helio/atlas/mixed/finerigid/wave--4_pg.txt` — SHA-256 `48644b592414830ca3426de6fd7c3d9d8038f4a1dddfbb994b7cd6527184895d`

- `exp/helio/atlas/mixed/finerigid/wave--6_pg.txt` — SHA-256 `7fa4aaf1a364cf9c95502eb8d9c204991f7a1d2c72c14db07f72d71c4c1f87f6`

- `exp/helio/atlas/mixed/finerigid/freqs_summary.txt` — SHA-256 `78346ecaa27a8954023be607fc25d8e46b5f40fb7efb36cc1907cab183c88dab`

- `exp/helio/atlas/mixed/finerigid/wave--2_pg.txt` — SHA-256 `adad0873b72a3b09472f3e820d6b4ef5626ed06884152cefaa422e06ba5a2c18`

- `exp/helio/atlas/mixed/finerigid/gyre.in` — SHA-256 `e17bb4625abdfb6c2bf5422c754d2be29ca951c77ea61943d114612019745a6d`

- `exp/helio/atlas/mixed/fineouter/solar.mesa` — SHA-256 `7c487a177a8c233bc3d73ff724464ef2737e284fd8f7b59b2f940720977a6ed3`

- `exp/helio/atlas/mixed/fineouter/freqs_summary.txt` — SHA-256 `498d83fbeec6775b3c359dd91226f959dac9fec84b369cd59cc1a265742ee9be`

- `exp/helio/atlas/mixed/fineouter/gyre.in` — SHA-256 `23dda44c827d1f2c2a5fbeca0395c58e906d6dbbd9bec5ca3199748a72b8699f`

- `exp/helio/atlas/mixed/Nboron/solar.mesa` — SHA-256 `b5b5d642f509e413df969264aad5029df6c9637acc9cc90165fd0b43a63cf862`

- `exp/helio/atlas/mixed/Nboron/freqs_summary.txt` — SHA-256 `c9120e76352241c15656f91741b77ed6af49dc00c9da5df149beaaa9a6d33698`

- `exp/helio/atlas/mixed/Nboron/gyre.in` — SHA-256 `23dda44c827d1f2c2a5fbeca0395c58e906d6dbbd9bec5ca3199748a72b8699f`

- `exp/helio/atlas/spectra/gA/solar.mesa` — SHA-256 `7cba86c0365f5f4980b19841c16b5a7945a730d236411fb25ba1507e44461bac`

- `exp/helio/atlas/spectra/gA/freqs_summary.txt` — SHA-256 `e81c2b56748ce9b6d656a79fa29a06ba877107c08a37142f778ef25cb6b5db0c`

- `exp/helio/atlas/spectra/gA/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/helio/atlas/spectra/pNewton/solar.mesa` — SHA-256 `ec94e513114e62792dc047dd710910918a8a61b8a0770b6618a1556777eda0dd`

- `exp/helio/atlas/spectra/pNewton/freqs_summary.txt` — SHA-256 `0920483c62e00f64bc1087b491bf5ff9c896600a51b0c9b38c53658a8f61e225`

- `exp/helio/atlas/spectra/pNewton/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/helio/atlas/spectra/grefined/solar.mesa` — SHA-256 `aebfba32617e96ff89eccf900305fb99427ee616b6fef7679639d2b2bfa3e06b`

- `exp/helio/atlas/spectra/grefined/freqs_summary.txt` — SHA-256 `fce8e6d9d4e1206ee7dcab2b681492b35d840b0a25d49ccb41ce8af788472406`

- `exp/helio/atlas/spectra/grefined/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/helio/atlas/spectra/gG/solar.mesa` — SHA-256 `af02dd5e97cc26ac773c591d970211f3f66b2b27c4bf35dcef873fe68596d470`

- `exp/helio/atlas/spectra/gG/freqs_summary.txt` — SHA-256 `d1f0903a6e549a615c5a874691ee4a3afd33620660d5e358723ec523962a2dac`

- `exp/helio/atlas/spectra/gG/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/helio/atlas/spectra/gstatic/solar.mesa` — SHA-256 `021c5ad982d7dce19612da55b55f660af3dd53dff566984541c4327dc9a447ea`

- `exp/helio/atlas/spectra/gstatic/freqs_summary.txt` — SHA-256 `758a7d1b285b6e95296999f67c6814547939b2029772e96feb45a99f597e77ba`

- `exp/helio/atlas/spectra/gstatic/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/helio/atlas/spectra/pDA/solar.mesa` — SHA-256 `4eccb9735d5cac6785b0ad54335402206993c5b43d5af9612db1ced48bfc82ae`

- `exp/helio/atlas/spectra/pDA/freqs_summary.txt` — SHA-256 `49ce30142c521708751f62cc1f6c03befad52335fe825bb10d63b60fdb745ddb`

- `exp/helio/atlas/spectra/pDA/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/helio/atlas/spectra/gfine/solar.mesa` — SHA-256 `e347f653a14e1677a34e80526d3813be05d38adfab894b5f6a552d269029934e`

- `exp/helio/atlas/spectra/gfine/freqs_summary.txt` — SHA-256 `8a881635eed44bad486ce35fd0cb0f0936219477845fb995035d0d9fecaaeddb`

- `exp/helio/atlas/spectra/gfine/gyre.in` — SHA-256 `00c84a0ea4212a60ca1964449af6622175e57c7b5716f6dc047cd37c677cc2fe`

- `exp/helio/atlas/spectra/gcore/solar.mesa` — SHA-256 `394ba857d93b615ea228ab2ab85eff914ec40ac2fe838aace66ef701c349fa21`

- `exp/helio/atlas/spectra/gcore/freqs_summary.txt` — SHA-256 `31ed2a84d3a5d65e02771467f91dcfc5e104201d019e5dd33c9b9fd1d8c4c514`

- `exp/helio/atlas/spectra/gcore/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/helio/atlas/spectra/pG/solar.mesa` — SHA-256 `af02dd5e97cc26ac773c591d970211f3f66b2b27c4bf35dcef873fe68596d470`

- `exp/helio/atlas/spectra/pG/freqs_summary.txt` — SHA-256 `fbaffe68573eb93d49d11ec3149ef99c5e95c9eddebf7255ac4c4e7b2526fd23`

- `exp/helio/atlas/spectra/pG/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/helio/atlas/spectra/prefined/solar.mesa` — SHA-256 `aebfba32617e96ff89eccf900305fb99427ee616b6fef7679639d2b2bfa3e06b`

- `exp/helio/atlas/spectra/prefined/freqs_summary.txt` — SHA-256 `2e36198b3876689b4e0e3c430d44c750420141ef1ca98f380cf423e6a69f15f3`

- `exp/helio/atlas/spectra/prefined/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/helio/atlas/spectra/gDA/solar.mesa` — SHA-256 `4eccb9735d5cac6785b0ad54335402206993c5b43d5af9612db1ced48bfc82ae`

- `exp/helio/atlas/spectra/gDA/freqs_summary.txt` — SHA-256 `90f59ccf2c6d50761e9e0378e249bb7a8974cbe9b027e3dec90e7d5fd2c734cf`

- `exp/helio/atlas/spectra/gDA/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/helio/atlas/spectra/pA/solar.mesa` — SHA-256 `7cba86c0365f5f4980b19841c16b5a7945a730d236411fb25ba1507e44461bac`

- `exp/helio/atlas/spectra/pA/freqs_summary.txt` — SHA-256 `830e5868aa594a91fb8bc89e59a43111f96349c664aa7f6d593c9d372ed6496d`

- `exp/helio/atlas/spectra/pA/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/helio/atlas/spectra/grigid/solar.mesa` — SHA-256 `e347f653a14e1677a34e80526d3813be05d38adfab894b5f6a552d269029934e`

- `exp/helio/atlas/spectra/grigid/freqs_summary.txt` — SHA-256 `12213f3cc7b004eb972794010906101c66a43d8455e2ffd40446e8339cf54199`

- `exp/helio/atlas/spectra/grigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/helio/atlas/spectra/gNewton/solar.mesa` — SHA-256 `ec94e513114e62792dc047dd710910918a8a61b8a0770b6618a1556777eda0dd`

- `exp/helio/atlas/spectra/gNewton/freqs_summary.txt` — SHA-256 `3a8110f73f4512ef8762859192b7a7a07093e0af44b47df0bcc0dd0419cb19ee`

- `exp/helio/atlas/spectra/gNewton/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/helio/atlas/grid/D0/wave--5_pg.txt` — SHA-256 `347fdee98e6295c5dcf7038b442b29139d39238f7fa573267453b3c51257a639`

- `exp/helio/atlas/grid/D0/wave--7_pg.txt` — SHA-256 `34f439bb986bbae9aab40db2456133df4618e8c1a359ee7d74ce30c8c0d05d1a`

- `exp/helio/atlas/grid/D0/wave--3_pg.txt` — SHA-256 `5632d40b65d636ac9f33358eb4ab50d16ec5996afc7176df8dec91209e720260`

- `exp/helio/atlas/grid/D0/wave-+0_pg.txt` — SHA-256 `8f399dc431c22337159bc705f5bb9b2d2e5b6c4342c058a958700f75cd4e4894`

- `exp/helio/atlas/grid/D0/wave--1_pg.txt` — SHA-256 `970db55e93fb45bbfca3a0741482c8f134d3337f5429a8160d44c04d8e9510db`

- `exp/helio/atlas/grid/D0/solar.mesa` — SHA-256 `7716ff3ca8f1a0ab99c580186662e04fe66c3b7b5f81b07a9556fda8793fc870`

- `exp/helio/atlas/grid/D0/wave--8_pg.txt` — SHA-256 `482092704697a46647a3b3f2b14d77d308dd7f226829d0deca8c8e3040f5c428`

- `exp/helio/atlas/grid/D0/wave--4_pg.txt` — SHA-256 `0486a0c55eccf50a84b0edba2812be2a050cb1da44602e159524cc6694bff1ba`

- `exp/helio/atlas/grid/D0/wave--6_pg.txt` — SHA-256 `5894c604c6b0e97a91d48c31142ca6574674de52e4e7428cf72b20cb993d1c65`

- `exp/helio/atlas/grid/D0/freqs_summary.txt` — SHA-256 `d609d2a7807e02beae7103d9bc293e69967f696aca1532f6053f31c8e00a0668`

- `exp/helio/atlas/grid/D0/wave-+1_pg.txt` — SHA-256 `2f4e3fe256becb1b56ceb1294bb1c1c039b94b990d8d3ed656392b06a1430710`

- `exp/helio/atlas/grid/D0/wave--2_pg.txt` — SHA-256 `3015c215f1e83d27503b2542fc4e711e403e1cec848f846f76e8278b589e0b5e`

- `exp/helio/atlas/grid/D0/gyre.in` — SHA-256 `e17bb4625abdfb6c2bf5422c754d2be29ca951c77ea61943d114612019745a6d`

- `exp/helio/atlas/grid/DA/wave--5_pg.txt` — SHA-256 `ee9170e4eb235ac8c2abe3f30e07446df6bdccd8c3048ba5c33c83841b03b371`

- `exp/helio/atlas/grid/DA/wave--7_pg.txt` — SHA-256 `75d79c6d804241b90ba17c0563b31b4a3eace7f9919845532d0b13169c74f028`

- `exp/helio/atlas/grid/DA/wave--3_pg.txt` — SHA-256 `76e1d63c72f9c2feb963049320caab591f0b9c838e7527019ea15c0c461adcfb`

- `exp/helio/atlas/grid/DA/wave-+0_pg.txt` — SHA-256 `c9660affdafb76a0c0c30858f9179d2b6e85e956096ad6f3c81805fb64192f8a`

- `exp/helio/atlas/grid/DA/wave--1_pg.txt` — SHA-256 `22323ddd9c2e284d8ab84efc2ca62af580f1dda2ad0193f2b4870a2aaca14912`

- `exp/helio/atlas/grid/DA/solar.mesa` — SHA-256 `4eccb9735d5cac6785b0ad54335402206993c5b43d5af9612db1ced48bfc82ae`

- `exp/helio/atlas/grid/DA/wave--8_pg.txt` — SHA-256 `f973d723ca4883b22b331da0601a4e53ac8cf1cf38f039cded40ce88a039b35e`

- `exp/helio/atlas/grid/DA/wave--4_pg.txt` — SHA-256 `9c38b38dc56aaada63b4075dc12ede00a933eb2323bdf18d2389c0b9c170e8a1`

- `exp/helio/atlas/grid/DA/wave--6_pg.txt` — SHA-256 `55f2c975e330a09af80497235304c118c15dc68fda55d040393ee4540dd3b8a5`

- `exp/helio/atlas/grid/DA/freqs_summary.txt` — SHA-256 `6e083704d5738c00b3da279b9a4f6016eaeb22659140a92dde6833d16c5ea442`

- `exp/helio/atlas/grid/DA/wave--2_pg.txt` — SHA-256 `5c39c0f4fbe070bee06eb8a6fd0b22b63f12f2991c42c1faa6703ea7967c5c87`

- `exp/helio/atlas/grid/DA/gyre.in` — SHA-256 `e17bb4625abdfb6c2bf5422c754d2be29ca951c77ea61943d114612019745a6d`

- `exp/helio/atlas/grid/DZ/wave--5_pg.txt` — SHA-256 `7aa660f312f34bace39c035ad0c3d96ec08e472f239c70df910c27b60df51b58`

- `exp/helio/atlas/grid/DZ/wave--7_pg.txt` — SHA-256 `7e0276d3353d81f1481d21348a9be43a23719fce3be0621c94becc5ea19d79e9`

- `exp/helio/atlas/grid/DZ/wave--3_pg.txt` — SHA-256 `9d102fc6af0b3eac417677838652d1ee7834fe6635810112180b037b13ea0e0f`

- `exp/helio/atlas/grid/DZ/wave-+0_pg.txt` — SHA-256 `1bd06d956212a72733b808c78cd1c26aa92e6794e2acfa98b9640a741f39b11e`

- `exp/helio/atlas/grid/DZ/wave--1_pg.txt` — SHA-256 `fe3cd0e3ad3c181335a7bba31c23aaa72ac2eaaa3e584ba7e35f2da0050fdb77`

- `exp/helio/atlas/grid/DZ/solar.mesa` — SHA-256 `d86a5bace7593830b591ed2a01cc4305dde75d9699a567dbc2260ad85de61d70`

- `exp/helio/atlas/grid/DZ/wave--4_pg.txt` — SHA-256 `53ab8c58a8300d1d9ac9d8062a58383c8627ec0d101e0dafd39b7c974457b9b1`

- `exp/helio/atlas/grid/DZ/wave--6_pg.txt` — SHA-256 `7070f980f048508bfc600c36642dc14359c24cad6cc250566dab0b871b056e8b`

- `exp/helio/atlas/grid/DZ/freqs_summary.txt` — SHA-256 `b373ae395e1f853a750c5da37b9b8e877ae80309ba49abf5069445eb381ab754`

- `exp/helio/atlas/grid/DZ/wave--2_pg.txt` — SHA-256 `84a922fcb8732efb560fd2c3762d6deb9d04d23fd1865e47093d5d4335a1783b`

- `exp/helio/atlas/grid/DZ/gyre.in` — SHA-256 `e17bb4625abdfb6c2bf5422c754d2be29ca951c77ea61943d114612019745a6d`

- `exp/helio/atlas/grid/half/wave--5_pg.txt` — SHA-256 `f6141fa174ac0611df51a229f593cba10ea5c2797938bb48108b33fdc98ce526`

- `exp/helio/atlas/grid/half/wave--7_pg.txt` — SHA-256 `9992ff0fa0ce1adb76379f3b1a0b981676f6180dd3c284ccb3357cec190d2311`

- `exp/helio/atlas/grid/half/wave--3_pg.txt` — SHA-256 `44fa5575d919b928b82779073883801a3416822a512936c6f50124537cc4aa21`

- `exp/helio/atlas/grid/half/wave-+0_pg.txt` — SHA-256 `3d702044d64f28bc93f3617076c65c731307451fc0cf3248d694f0a1152bbc3d`

- `exp/helio/atlas/grid/half/wave--1_pg.txt` — SHA-256 `9967b5e4d00b4f45a1c0919b79e6f868257fc91eb6831616bff3c647fb3604cd`

- `exp/helio/atlas/grid/half/solar.mesa` — SHA-256 `5871626d58044b2c8b54faed0fe836b8fa8250964659c4ec8b1bba80b67ebb53`

- `exp/helio/atlas/grid/half/wave--8_pg.txt` — SHA-256 `95124bb8ca4670f863fbe4be41c17f37625649f32b4298a8c61e22a2127083f7`

- `exp/helio/atlas/grid/half/wave--4_pg.txt` — SHA-256 `24a588277e277612cacd9be0941e5bb4ea852fcb5564aa53966f51df34fe5db7`

- `exp/helio/atlas/grid/half/wave--6_pg.txt` — SHA-256 `156d04f5ec8b0e0b6709bde3973d96679e335bb63b3538e4ea35356748cc5675`

- `exp/helio/atlas/grid/half/freqs_summary.txt` — SHA-256 `de9c7fe5dce718d3168d51148ae1b1ff5abff386d64b8e58169b8aaf5d6c3cdd`

- `exp/helio/atlas/grid/half/wave--2_pg.txt` — SHA-256 `271cb28f8a6ba6a2a9bc154eeafa4ec531193a0c2954c0c7ad335cd5494688ec`

- `exp/helio/atlas/grid/half/gyre.in` — SHA-256 `e17bb4625abdfb6c2bf5422c754d2be29ca951c77ea61943d114612019745a6d`

- `exp/helio/atlas/grid/DY/wave--5_pg.txt` — SHA-256 `0c73b74f462b862e5b6dae877b6d2d629ac750e0ef3f5017ef50215d1375db3c`

- `exp/helio/atlas/grid/DY/wave--7_pg.txt` — SHA-256 `f0e1f2c551f9eb73a9c9c1071e00ac2643fd47c48d2497b21a815d43617c9822`

- `exp/helio/atlas/grid/DY/wave--3_pg.txt` — SHA-256 `dc0d2717633e8b4251f6de09564d8441a8793b4934a349ffee253c6af52e681d`

- `exp/helio/atlas/grid/DY/wave-+0_pg.txt` — SHA-256 `fdc5147ef7b5e023d768f357e6eb25e0c9e7cd0c365f7095bb76593d839e634d`

- `exp/helio/atlas/grid/DY/wave--1_pg.txt` — SHA-256 `b003833cb04f274e9cad4031ee287111220638cff10dbc7b6cef4a63a33e19a6`

- `exp/helio/atlas/grid/DY/solar.mesa` — SHA-256 `54b1a2090b0723eb0c9d3d5a226ddf42aaf79bcd870f8250bb806a4abfd15021`

- `exp/helio/atlas/grid/DY/wave--8_pg.txt` — SHA-256 `ff269c0d7c064dee4d012a261206da14516bfb0034d56f8d06983684d120fd26`

- `exp/helio/atlas/grid/DY/wave--4_pg.txt` — SHA-256 `6e6e1906aefa1a7c0955bb76b2a4167af72618b8dd4ddd24e2287cb6cc27217e`

- `exp/helio/atlas/grid/DY/wave--6_pg.txt` — SHA-256 `e11747489af25c48f9bf4150b683c9c9490683f465cebc6435ff556a1d166a92`

- `exp/helio/atlas/grid/DY/freqs_summary.txt` — SHA-256 `980f215d53896ceec10444806d7f3ea439b388ec19e566bf16df0cfc7ff9cce3`

- `exp/helio/atlas/grid/DY/wave-+1_pg.txt` — SHA-256 `a8851717cda4b5c434400ab3e7b7b2fb906c39314ae609e587855985f2327754`

- `exp/helio/atlas/grid/DY/wave--2_pg.txt` — SHA-256 `1c3a3aa0c67730b85ad2300d544628e8ec28725c3a4d9a80d1b6e73a3d6639c4`

- `exp/helio/atlas/grid/DY/gyre.in` — SHA-256 `e17bb4625abdfb6c2bf5422c754d2be29ca951c77ea61943d114612019745a6d`

- `exp/helio/atlas/cycle/birth/solar.mesa` — SHA-256 `b562891fce2e5c66fd0544eabe45bbf26c54837cdee0b1084546c9d66db77d6f`

- `exp/helio/atlas/cycle/birth/freqs_summary.txt` — SHA-256 `eefba6f0535c5b0c116504f5f7c6d7e5505adf04785dad510f8da5bc3640074d`

- `exp/helio/atlas/cycle/birth/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/helio/atlas/cycle/N/solar.mesa` — SHA-256 `ab8ad941fdce9d810c2fd10085d634bdd96d6ac186fc152772b4a0468309fdbe`

- `exp/helio/atlas/cycle/N/freqs_summary.txt` — SHA-256 `2b8023c0fdbbbe95582bafac9661a7462f6df9c9652b8cc78939864c5c24bdf3`

- `exp/helio/atlas/cycle/N/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/helio/atlas/cycle/late/solar.mesa` — SHA-256 `694d0a70983f03235fad4844d2a727ba4af50f264bea0e9d9c4e7cccae5aa42f`

- `exp/helio/atlas/cycle/late/freqs_summary.txt` — SHA-256 `030d82d7233892710ded004717264c6e52eedd7494fb3a4f4f5dace082acbccb`

- `exp/helio/atlas/cycle/late/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/helio/atlas/cycle/matched/solar.mesa` — SHA-256 `5871626d58044b2c8b54faed0fe836b8fa8250964659c4ec8b1bba80b67ebb53`

- `exp/helio/atlas/cycle/matched/freqs_summary.txt` — SHA-256 `8f29107b076b5308b9838aaf5a149fa2a9c2825642b5b8e1b5a762e23b2ba2ae`

- `exp/helio/atlas/cycle/matched/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

## AST-20261212T111021-b666ff — Comparação física com GOLF, SNO, Borexino e modos f/g recentes

**Registo:** 2026-12-12T11:10:21+00:00 · **Tipo:** bibliography · **Estado:** completed

**Motivo:** Distinguir observações, referências experimentais e previsões teóricas.

**Método e parâmetros:** Revisão temática do guião, Aerts e artigos indicados nas secções 11, 15 e 26. Transcrição de fluxos e dos graus 3 a 8 da tabela 1 de Leclerc et al. (2026), arXiv 2607.04830. Comparação com Le Saux et al. (2025), arXiv 2506.09572, equação 3.

**Resultado e limitações:** Leclerc dá a resposta por unidade de m. Em grau 4 os valores publicados 0,40 e 0,41 correspondem a 1,60 e 1,64 na convenção setorial. Não fica explicada toda a diferença para 2,24.

**Impacto no artigo:** A existência do par de grau 4 já consta da literatura. Testar a compensação é uma exploração adicional sem reivindicação de prioridade.

**Ficheiros no momento do registo:**

- `exp/helio/atlas/benchmarks.csv` — SHA-256 `5559ad8aeac99ab611f25aff29a65a3c74e8f7ff2b2110868dc0d71f0b51916b`

- `exp/helio/atlas/leclerc.csv` — SHA-256 `f238c6bd9750b14f512191a3a1893e8c063b03d0871161bfc88cbf68e5927100`

- `meta/student_project-package_26-27/Astrophysics_Laboratory_Project_Guide_2026-2027.pdf` — SHA-256 `145020e9f441ae7e0fa5588d390d7655ee7f73f20f20330d48619c54756d50f3`

- `meta/report/atlas_estudos.tex` — SHA-256 `f4df9c70584a734d14edf9bb2e6af1c40b3576d89910dc284a410722164cdd73`

## AST-20261212T111021-1bfbef — GYRE com graus 3 a 8 em duas malhas e dois perfis

**Registo:** 2026-12-12T11:10:21+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Confrontar o par de grau 4 com o padrão publicado nos seis graus.

**Método e parâmetros:** 24 cálculos com 960 pontos de pesquisa. A seleção por inércia apenas escolheu ordens acústicas em grau 3. Registou-se também a seleção condicionada a n_p igual a zero em todos os graus.

**Resultado e limitações:** Doze frequências com RMS de 0,490 e 0,534 microHz face à tabela arredondada. RMS da resposta por unidade de m de 0,0225 e 0,0238. Conferência cruzada com a quadratura das funções próprias de grau quatro.

**Impacto no artigo:** Secção 25. O segundo critério de seleção foi adotado depois da falha inicial. A comparação é entre modelos.

**Ficheiros no momento do registo:**

- `exp/helio/atlas/multiplets.py` — SHA-256 `5ba11222e6913d450ff68f5c12f3dbf4fae7cd9e348ab73d4ee5ca6f1594aab0`

- `exp/helio/atlas/compare_degrees.py` — SHA-256 `001cfc1a6a649a4232efc9062b9a24064b4ef255769956204dd22374f6dfeb40`

- `exp/helio/atlas/multiplets/comparison.csv` — SHA-256 `6636c4c717f460c4c079690c6bf492851e4eb1946fd56bc0759de12346b4ebd8`

- `exp/helio/atlas/multiplets/scan.csv` — SHA-256 `d17c55dfeeab79908e239570ff37cb753e025094d2abe93cac15dd889e236d63`

- `exp/helio/atlas/multiplets/N3outer/gyre.in` — SHA-256 `b5fb0ad8bac7185f87606dabf8543b8e121c7c157a913d3e2dffb08fa0abcaf1`

- `exp/helio/atlas/multiplets/N3rigid/gyre.in` — SHA-256 `b5fb0ad8bac7185f87606dabf8543b8e121c7c157a913d3e2dffb08fa0abcaf1`

- `exp/helio/atlas/multiplets/N4outer/gyre.in` — SHA-256 `042eb3ce55284ed0aefc61b6cece9e50dc60575474b3330ba835fa5daeb4b278`

- `exp/helio/atlas/multiplets/N4rigid/gyre.in` — SHA-256 `042eb3ce55284ed0aefc61b6cece9e50dc60575474b3330ba835fa5daeb4b278`

- `exp/helio/atlas/multiplets/N5outer/gyre.in` — SHA-256 `daaf0641f74ac13892a9f17824919d704e2bb6b723d807f91e65bd7a34f7420c`

- `exp/helio/atlas/multiplets/N5rigid/gyre.in` — SHA-256 `daaf0641f74ac13892a9f17824919d704e2bb6b723d807f91e65bd7a34f7420c`

- `exp/helio/atlas/multiplets/N6outer/gyre.in` — SHA-256 `6a3ace0346819bdb54b8b0e6d509e4636a0195fe32603c14ebecbdabb97999f0`

- `exp/helio/atlas/multiplets/N6rigid/gyre.in` — SHA-256 `6a3ace0346819bdb54b8b0e6d509e4636a0195fe32603c14ebecbdabb97999f0`

- `exp/helio/atlas/multiplets/N7outer/gyre.in` — SHA-256 `9119c9b279c55bed3fc3420c766efc7d711081be88bc226904d8cb66c034cf4d`

- `exp/helio/atlas/multiplets/N7rigid/gyre.in` — SHA-256 `9119c9b279c55bed3fc3420c766efc7d711081be88bc226904d8cb66c034cf4d`

- `exp/helio/atlas/multiplets/N8outer/gyre.in` — SHA-256 `abc9794bbc0c9b7c1ad77be8884d72db31cbfee38ece91eee9981f54a72fd50f`

- `exp/helio/atlas/multiplets/N8rigid/gyre.in` — SHA-256 `abc9794bbc0c9b7c1ad77be8884d72db31cbfee38ece91eee9981f54a72fd50f`

- `exp/helio/atlas/multiplets/fine3outer/gyre.in` — SHA-256 `b5fb0ad8bac7185f87606dabf8543b8e121c7c157a913d3e2dffb08fa0abcaf1`

- `exp/helio/atlas/multiplets/fine3rigid/gyre.in` — SHA-256 `b5fb0ad8bac7185f87606dabf8543b8e121c7c157a913d3e2dffb08fa0abcaf1`

- `exp/helio/atlas/multiplets/fine4outer/gyre.in` — SHA-256 `042eb3ce55284ed0aefc61b6cece9e50dc60575474b3330ba835fa5daeb4b278`

- `exp/helio/atlas/multiplets/fine4rigid/gyre.in` — SHA-256 `042eb3ce55284ed0aefc61b6cece9e50dc60575474b3330ba835fa5daeb4b278`

- `exp/helio/atlas/multiplets/fine5outer/gyre.in` — SHA-256 `daaf0641f74ac13892a9f17824919d704e2bb6b723d807f91e65bd7a34f7420c`

- `exp/helio/atlas/multiplets/fine5rigid/gyre.in` — SHA-256 `daaf0641f74ac13892a9f17824919d704e2bb6b723d807f91e65bd7a34f7420c`

- `exp/helio/atlas/multiplets/fine6outer/gyre.in` — SHA-256 `6a3ace0346819bdb54b8b0e6d509e4636a0195fe32603c14ebecbdabb97999f0`

- `exp/helio/atlas/multiplets/fine6rigid/gyre.in` — SHA-256 `6a3ace0346819bdb54b8b0e6d509e4636a0195fe32603c14ebecbdabb97999f0`

- `exp/helio/atlas/multiplets/fine7outer/gyre.in` — SHA-256 `9119c9b279c55bed3fc3420c766efc7d711081be88bc226904d8cb66c034cf4d`

- `exp/helio/atlas/multiplets/fine7rigid/gyre.in` — SHA-256 `9119c9b279c55bed3fc3420c766efc7d711081be88bc226904d8cb66c034cf4d`

- `exp/helio/atlas/multiplets/fine8outer/gyre.in` — SHA-256 `abc9794bbc0c9b7c1ad77be8884d72db31cbfee38ece91eee9981f54a72fd50f`

- `exp/helio/atlas/multiplets/fine8rigid/gyre.in` — SHA-256 `abc9794bbc0c9b7c1ad77be8884d72db31cbfee38ece91eee9981f54a72fd50f`

- `exp/helio/atlas/multiplets/N3outer/freqs_summary.txt` — SHA-256 `b5cb7eef73c86c20bfdf60c2673197278152884c813d7bfba83833687c1b86e9`

- `exp/helio/atlas/multiplets/N3rigid/freqs_summary.txt` — SHA-256 `eec409f539e59d829bb5cad4f3549c28f551a3feede3ad217e631af3727ba43d`

- `exp/helio/atlas/multiplets/N4outer/freqs_summary.txt` — SHA-256 `1aaa9d395df19c5a3c71f7bedeeb9e8427497d06097a44d0e914c6f749f7986e`

- `exp/helio/atlas/multiplets/N4rigid/freqs_summary.txt` — SHA-256 `a4cf9d3c12ee5da1780d166165f50fe23f0abe86db93ab1c72e8a379b380866d`

- `exp/helio/atlas/multiplets/N5outer/freqs_summary.txt` — SHA-256 `15f4421efef9b5ed84ea07dadde8ff33d7bb6c345c929dd994ea7b8b60886114`

- `exp/helio/atlas/multiplets/N5rigid/freqs_summary.txt` — SHA-256 `0605dff82db88ae6725db328245a6cb5364ae89c05890533f74ec4afc9fbbc12`

- `exp/helio/atlas/multiplets/N6outer/freqs_summary.txt` — SHA-256 `4da2d0056ff462f2e0ec96d5a6cf128ab4ecddfd0bacbc13a3b1843b030afbda`

- `exp/helio/atlas/multiplets/N6rigid/freqs_summary.txt` — SHA-256 `d4420a6a3be9259320c454a4ee85682b66fbcc97c5a545bf94ca147bbdacbae4`

- `exp/helio/atlas/multiplets/N7outer/freqs_summary.txt` — SHA-256 `02d578e4322c078812c6006b5a50385d796c3d89bb6b97db3f2230c1cb0db9e3`

- `exp/helio/atlas/multiplets/N7rigid/freqs_summary.txt` — SHA-256 `337143f9e4f3da5498d309f431d9c95efc51d7681304d42b4e9feaffbadcb80b`

- `exp/helio/atlas/multiplets/N8outer/freqs_summary.txt` — SHA-256 `de526b3300f79e295d3955deed42251552789d5025603f08306ed6a40a943171`

- `exp/helio/atlas/multiplets/N8rigid/freqs_summary.txt` — SHA-256 `ac306dfb4bfe13ec74abb62a2a4aef1c70cf04010326ffe051d626842760abd0`

- `exp/helio/atlas/multiplets/fine3outer/freqs_summary.txt` — SHA-256 `42d78b3b01cb7e60943cd3e26ed3a93602c84c85d7da55cde6876845e8497660`

- `exp/helio/atlas/multiplets/fine3rigid/freqs_summary.txt` — SHA-256 `b1ef01df5b5d2751ef3ebca2913ff7e4c4bf8c75b761af16fe30cde2be9a1895`

- `exp/helio/atlas/multiplets/fine4outer/freqs_summary.txt` — SHA-256 `9b9ed8bbc9ebfd86be5de9954314cf82bd288fdf5623cba55d62c59d54cc11f3`

- `exp/helio/atlas/multiplets/fine4rigid/freqs_summary.txt` — SHA-256 `7184b9f243af3243d0a1604742e6282e7f76f5ed08f2820816cc04f3a0b69e8f`

- `exp/helio/atlas/multiplets/fine5outer/freqs_summary.txt` — SHA-256 `81e457b07e989c3be785a20905ef15d90a37cab1e52953aa600eae39223d2c79`

- `exp/helio/atlas/multiplets/fine5rigid/freqs_summary.txt` — SHA-256 `3e120854718924922ad1d55c44e11dcd25a260dd5a1c7a4ed21e23075017c7b3`

- `exp/helio/atlas/multiplets/fine6outer/freqs_summary.txt` — SHA-256 `cfd0cca4f9b8472876766d35294b31ab0b554b5ad3d9b29f6eb9919e80f41f9e`

- `exp/helio/atlas/multiplets/fine6rigid/freqs_summary.txt` — SHA-256 `826bf6cfc5aef724ad7a0ea0f2701fe7112ec87ae9107e4a0a420fb8e118d021`

- `exp/helio/atlas/multiplets/fine7outer/freqs_summary.txt` — SHA-256 `466ec1dd26bc1c0d67485d5046c868ff8bc78ef08303cf704ff90fc7cf0ea2f4`

- `exp/helio/atlas/multiplets/fine7rigid/freqs_summary.txt` — SHA-256 `458f8a1915145a350610777c460a6b366bd2aa435dd9a74f3eb5998dadf92022`

- `exp/helio/atlas/multiplets/fine8outer/freqs_summary.txt` — SHA-256 `8e31677dc79c7bf1abebbab7e3f9039bc8ac4cf8dab49bb94650e0e08444a65d`

- `exp/helio/atlas/multiplets/fine8rigid/freqs_summary.txt` — SHA-256 `8822a59a01d2fc3d7b4fdb0f8eddc83c99e823b1077dac5b71bff48eeb274282`

- `exp/helio/atlas/multiplets/N3outer/solar.mesa` — SHA-256 `0e8b176e076bc1ef42f330d3ab108d2923d8dbdf5ddf0d3739e782a1ccf87450`

- `exp/helio/atlas/multiplets/N3rigid/solar.mesa` — SHA-256 `8de907059ef8712c79cf5e10600b00eed0b4479c5e3d3d49133b8c52507611d5`

- `exp/helio/atlas/multiplets/N4outer/solar.mesa` — SHA-256 `0e8b176e076bc1ef42f330d3ab108d2923d8dbdf5ddf0d3739e782a1ccf87450`

- `exp/helio/atlas/multiplets/N4rigid/solar.mesa` — SHA-256 `8de907059ef8712c79cf5e10600b00eed0b4479c5e3d3d49133b8c52507611d5`

- `exp/helio/atlas/multiplets/N5outer/solar.mesa` — SHA-256 `0e8b176e076bc1ef42f330d3ab108d2923d8dbdf5ddf0d3739e782a1ccf87450`

- `exp/helio/atlas/multiplets/N5rigid/solar.mesa` — SHA-256 `8de907059ef8712c79cf5e10600b00eed0b4479c5e3d3d49133b8c52507611d5`

- `exp/helio/atlas/multiplets/N6outer/solar.mesa` — SHA-256 `0e8b176e076bc1ef42f330d3ab108d2923d8dbdf5ddf0d3739e782a1ccf87450`

- `exp/helio/atlas/multiplets/N6rigid/solar.mesa` — SHA-256 `8de907059ef8712c79cf5e10600b00eed0b4479c5e3d3d49133b8c52507611d5`

- `exp/helio/atlas/multiplets/N7outer/solar.mesa` — SHA-256 `0e8b176e076bc1ef42f330d3ab108d2923d8dbdf5ddf0d3739e782a1ccf87450`

- `exp/helio/atlas/multiplets/N7rigid/solar.mesa` — SHA-256 `8de907059ef8712c79cf5e10600b00eed0b4479c5e3d3d49133b8c52507611d5`

- `exp/helio/atlas/multiplets/N8outer/solar.mesa` — SHA-256 `0e8b176e076bc1ef42f330d3ab108d2923d8dbdf5ddf0d3739e782a1ccf87450`

- `exp/helio/atlas/multiplets/N8rigid/solar.mesa` — SHA-256 `8de907059ef8712c79cf5e10600b00eed0b4479c5e3d3d49133b8c52507611d5`

- `exp/helio/atlas/multiplets/fine3outer/solar.mesa` — SHA-256 `7c487a177a8c233bc3d73ff724464ef2737e284fd8f7b59b2f940720977a6ed3`

- `exp/helio/atlas/multiplets/fine3rigid/solar.mesa` — SHA-256 `3475314d020a20bcc78f926e1741cd14ebfb22d3c536dd243d4a4078fdf75c3f`

- `exp/helio/atlas/multiplets/fine4outer/solar.mesa` — SHA-256 `7c487a177a8c233bc3d73ff724464ef2737e284fd8f7b59b2f940720977a6ed3`

- `exp/helio/atlas/multiplets/fine4rigid/solar.mesa` — SHA-256 `3475314d020a20bcc78f926e1741cd14ebfb22d3c536dd243d4a4078fdf75c3f`

- `exp/helio/atlas/multiplets/fine5outer/solar.mesa` — SHA-256 `7c487a177a8c233bc3d73ff724464ef2737e284fd8f7b59b2f940720977a6ed3`

- `exp/helio/atlas/multiplets/fine5rigid/solar.mesa` — SHA-256 `3475314d020a20bcc78f926e1741cd14ebfb22d3c536dd243d4a4078fdf75c3f`

- `exp/helio/atlas/multiplets/fine6outer/solar.mesa` — SHA-256 `7c487a177a8c233bc3d73ff724464ef2737e284fd8f7b59b2f940720977a6ed3`

- `exp/helio/atlas/multiplets/fine6rigid/solar.mesa` — SHA-256 `3475314d020a20bcc78f926e1741cd14ebfb22d3c536dd243d4a4078fdf75c3f`

- `exp/helio/atlas/multiplets/fine7outer/solar.mesa` — SHA-256 `7c487a177a8c233bc3d73ff724464ef2737e284fd8f7b59b2f940720977a6ed3`

- `exp/helio/atlas/multiplets/fine7rigid/solar.mesa` — SHA-256 `3475314d020a20bcc78f926e1741cd14ebfb22d3c536dd243d4a4078fdf75c3f`

- `exp/helio/atlas/multiplets/fine8outer/solar.mesa` — SHA-256 `7c487a177a8c233bc3d73ff724464ef2737e284fd8f7b59b2f940720977a6ed3`

- `exp/helio/atlas/multiplets/fine8rigid/solar.mesa` — SHA-256 `3475314d020a20bcc78f926e1741cd14ebfb22d3c536dd243d4a4078fdf75c3f`

- `exp/helio/atlas/multiplets/N3outer/log` — SHA-256 `cb93f914ec4d57e135a1e867b3d4a43e96345c8491b367df828b6cbd3ab79b65`

- `exp/helio/atlas/multiplets/N3rigid/log` — SHA-256 `60fdd80b543fc47ce7c377bd1504647aa7295e51ef528ee69692e0b05dc4e1f4`

- `exp/helio/atlas/multiplets/N4outer/log` — SHA-256 `5cb2b33e8815f057b00c92006bd7001964bbd4e901f9a3186c9cb0d1400c9b39`

- `exp/helio/atlas/multiplets/N4rigid/log` — SHA-256 `d5284e290aecad960c82f355b101e20dea3d312f77b94fbb6266c89ec14e82e9`

- `exp/helio/atlas/multiplets/N5outer/log` — SHA-256 `cd1aaea2579afa5470115d219818d248e815f6900893ae9b6b58b14ee3184055`

- `exp/helio/atlas/multiplets/N5rigid/log` — SHA-256 `03f668dcc09dd6330f0ea1cd8247e1c7918b615b03363cf82f6960aaf4b9b39c`

- `exp/helio/atlas/multiplets/N6outer/log` — SHA-256 `feaff967588551f41fc2757284a4b830038fe59ad56ac07409c30884f17947b3`

- `exp/helio/atlas/multiplets/N6rigid/log` — SHA-256 `ec2d9b5019ba9758b5a156a4c0c6a463a1b2ad03fb07431343994cbfa15d0f66`

- `exp/helio/atlas/multiplets/N7outer/log` — SHA-256 `e1321ea571570d8d8c400fffeede5a22153e94f989883c4349ece6279a751b44`

- `exp/helio/atlas/multiplets/N7rigid/log` — SHA-256 `51ba2247899f554810a20e975756125eb7bc072de85c9f9007087a9bdbb78fc0`

- `exp/helio/atlas/multiplets/N8outer/log` — SHA-256 `f107c70295ff1fe927d6c00527daf3ae723ce22a472b4a9a02f01684fc33cb6a`

- `exp/helio/atlas/multiplets/N8rigid/log` — SHA-256 `11a273cbcaa73d90c9616f2eb9ef3a01b71f55338aa7f7784eb4d91dbbaa3f1c`

- `exp/helio/atlas/multiplets/fine3outer/log` — SHA-256 `8cf7cf97e17c9bab78df1495d7103155033cfe7678c7a5f0aa6425b0ae5f5363`

- `exp/helio/atlas/multiplets/fine3rigid/log` — SHA-256 `f59fd71a3a8dc3274d2607aa790f6691fcc309ea674d82b4178e9d49e5a98e60`

- `exp/helio/atlas/multiplets/fine4outer/log` — SHA-256 `9388882d257ef81c15bba62ac6762a075a0ded5065412a5a121a37e38b307418`

- `exp/helio/atlas/multiplets/fine4rigid/log` — SHA-256 `23b11e381cdc1d35f1353f15acedbcb62f39c095eefeeab20c519c16c4649d13`

- `exp/helio/atlas/multiplets/fine5outer/log` — SHA-256 `3cefa39a35cc0204ee86cf80e25d433fd3805faf1415904b3c10b25c2bd404f8`

- `exp/helio/atlas/multiplets/fine5rigid/log` — SHA-256 `64c82eee8e81b3f665cbece70519f57b3865c374d6d3eee6fd7d02ac468eb337`

- `exp/helio/atlas/multiplets/fine6outer/log` — SHA-256 `c1deb06a275c9339ab4c281ad936c7eddee88e90a35d0114665a3dfc4f00191a`

- `exp/helio/atlas/multiplets/fine6rigid/log` — SHA-256 `c399608eabe556780b67652fe6ee388d7887cad64bc6f566dcc002d72ad10041`

- `exp/helio/atlas/multiplets/fine7outer/log` — SHA-256 `2a6c4a1a61d200fa19fdf0fdff83710c01ea978128a0c7b1723e58b448198751`

- `exp/helio/atlas/multiplets/fine7rigid/log` — SHA-256 `f9a0e309e8198f70c0eede3fc57bc1b8d7e5639e79779d67a89edf7e3be9694d`

- `exp/helio/atlas/multiplets/fine8outer/log` — SHA-256 `4493eb60f66701e906e33c115dd861157f38f3b921245382e1b0e0e2b7030740`

- `exp/helio/atlas/multiplets/fine8rigid/log` — SHA-256 `3e2e223c2218f8da2fb31356edf238ecc827a9e1d454d095140da5c5eb72b297`

## AST-20261212T111021-4ac84c — Até onde se ouve o Sol? Edição consolidada

**Registo:** 2026-12-12T11:10:21+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Reunir a base do projeto e os ensaios físicos em português, com índice por pergunta.

**Método e parâmetros:** Composição XeLaTeX dos artigos anteriores com novas experiências e gráficos. Verificação dos 26 destinos, renderização das 28 páginas, regressão sobre as saídas e preparação de arquivo auditável.

**Resultado e limitações:** PDF, ficheiros editáveis, lançador para pasta nova, programa de verificação, tabelas e arquivo portátil. Os cálculos foram executados por etapas. O lançador integral foi validado sintaticamente.

**Impacto no artigo:** Separar recuperação de sinal, condicionamento pelo modelo e previsões a testar.

**Ficheiros no momento do registo:**

- `exp/helio/atlas/analyse_atlas.py` — SHA-256 `4e0c33358767891ab5ccd2bfece2c6d2f32ef798c5c88a647e5ad997dbb3aee2`

- `exp/helio/atlas/assemble.py` — SHA-256 `2f21c529b41ba148d84b5fc08170f2c720141bc39213e7030fa59956c42682fe`

- `exp/helio/atlas/branches.py` — SHA-256 `a219be5248a921d5181ccc4062f4d551193c4308ab023830d8bf8083be494589`

- `exp/helio/atlas/check_atlas.py` — SHA-256 `c1cfb7dd0b6b3298de446560fe8b4f4dbc8e65b33584e87b32fa06ccac07f1d6`

- `exp/helio/atlas/compare_degrees.py` — SHA-256 `001cfc1a6a649a4232efc9062b9a24064b4ef255769956204dd22374f6dfeb40`

- `exp/helio/atlas/compare_pairs.py` — SHA-256 `0befce6b1993319bd91ea364caa1ace8f688616ac7bf71a8e9a52848c6d07097`

- `exp/helio/atlas/cycle.py` — SHA-256 `7300ef015c813e533b583d751bec32d708755899d9eee5327cc05be096bfc068`

- `exp/helio/atlas/degrees.py` — SHA-256 `7fdd1d013f0de1b7d36314be26c84b2af16cdaa07fddc7c823cf1d040462c22e`

- `exp/helio/atlas/figures_atlas.py` — SHA-256 `82c5e9b2fee89e7fae24a684ca06e38a50ee90fc13bd4e43c092f0f8833468e5`

- `exp/helio/atlas/grid.py` — SHA-256 `636e375c885b5a6714fc2cf7225eb4eee289e47552c57e116c6bb45b624c0c96`

- `exp/helio/atlas/hips.py` — SHA-256 `c237f3e92a338fdc07fc9c6a26cfe189b83b0a9568534fbbf6dab97e849819f3`

- `exp/helio/atlas/match.py` — SHA-256 `e71d3c2335ef40f4804eaec583fad083728278cd1c4908551a29a58e514a1758`

- `exp/helio/atlas/memory_plot.py` — SHA-256 `f2c218a64dbc3b4b840fdd9155d048e301268acf396be37939304a3fdfc65e89`

- `exp/helio/atlas/mixed.py` — SHA-256 `b2afebcdca6d9e085789a7cbc116de165dbd127e27c8ca2e90f4f5dfc3a40376`

- `exp/helio/atlas/multiplets.py` — SHA-256 `5ba11222e6913d450ff68f5c12f3dbf4fae7cd9e348ab73d4ee5ca6f1594aab0`

- `exp/helio/atlas/nuclear.py` — SHA-256 `283efc602cfc6928d62d186504f750a204a7b6392c3c8f6d5bb8b19a3e61826a`

- `exp/helio/atlas/overlap.py` — SHA-256 `f3c8f0facdf246849e4e50ccdf477b40964381d20f6393515d8664bd92298931`

- `exp/helio/atlas/package_atlas.py` — SHA-256 `1cef4c6f3d1361237354dd1d4063b72dac199b32b408ac4b13cc247d36402f1d`

- `exp/helio/atlas/paired.py` — SHA-256 `17a73ec0701a6afb3ca5ac5049abca77e254ad921925481e0b5a50525c0b2e2b`

- `exp/helio/atlas/rate.py` — SHA-256 `23e3fb49bed79b6f92f079027cbb31c294d60135dd9a10f60f4c7e442f75a02a`

- `exp/helio/atlas/ratios.py` — SHA-256 `c9f3827f53822d1965c13b8a59cbb15457532f5832f7aea537192653d9b6e600`

- `exp/helio/atlas/rotation.py` — SHA-256 `846f3892824a5c078c2a4e71760ae9728ac0fb739c163f0e7f0e4dee07190b30`

- `exp/helio/atlas/spectra.py` — SHA-256 `8af68b53637426ec2fe1bfa409b6f3b5ae38a798c1f29ca230adfe9dd27c9082`

- `exp/helio/atlas/subspace.py` — SHA-256 `6fe44c9b4ce5e4e41f0753056c2cbcf74d0c9ee956e6f08d1e2a56ec05085446`

- `exp/helio/atlas/repeat.sh` — SHA-256 `83dac0fef875c8933939de7640677320fd1a8289eec8d504eb585bd1d7d2ea48`

- `exp/helio/atlas/atlas.pdf` — SHA-256 `1ad766d7dba3168cd563224b5eb307abe2edeec53d160273cfc9a94219a26e31`

- `exp/helio/atlas/evidencia.zip` — SHA-256 `e89b87787999707a79dc9491638ae028ed3d88eb5ba62835c7cf723a0eb6d9d0`

- `exp/helio/atlas/README.md` — SHA-256 `a5f4592551c0b4b252da4aa575dec240035d8e9716803f68019e5acdfbef500e`

- `exp/helio/README.md` — SHA-256 `5f56795ca78be0f127fe09ff86b8c699251a5427d3cab7fdeecf8d06ed724315`

- `meta/report/README.md` — SHA-256 `cc8cd18f0af03a5c612578031a59fb544662f6e05d0ce4e131ec22a36c138dff`

- `meta/report/atlas.tex` — SHA-256 `0874f72e6454bd29eeea13a4e4341a1db4789691541185a94aad05ebfcbb079c`

- `meta/report/atlas_estudos.tex` — SHA-256 `f4df9c70584a734d14edf9bb2e6af1c40b3576d89910dc284a410722164cdd73`

- `meta/report/atlas_inicio.tex` — SHA-256 `84a81f0cb1997b550770c2f2e1d877a2b7db0ed79aa5f2a1d672ffbc4d782afc`

- `meta/report/heliossismologia.tex` — SHA-256 `ae2dcba300882e4e3991a3256a306a9bf9841c3ad34634445230e4b7c8076012`

- `meta/report/camadas.tex` — SHA-256 `e8b0b11ff978a99c628963291ec534bc9cddef17229181bed5c389819f356a8a`

- `meta/report/helio/atlas/controls.pdf` — SHA-256 `f757bf823ed5d6b140e3c41f737fba9d13221fc035055edfbc4bf63811f5278e`

- `meta/report/helio/atlas/degrees.pdf` — SHA-256 `2dbf81d5fbe7f832899b0d895ff021e5e50c002ee924e7c1f3d4e4bcdaad88c7`

- `meta/report/helio/atlas/gravity.pdf` — SHA-256 `db99ef7a95a8ef6bd1a3e4b60427315b3eecbe62e09c335f6b639292f98d477f`

- `meta/report/helio/atlas/hips.pdf` — SHA-256 `06c352a889f645a061648387c82b09b884376aa7ef35eaaf8375ef2f67aa9001`

- `meta/report/helio/atlas/hr.pdf` — SHA-256 `947d52beb4b1168c434490268ac8aa6d05a401a7138f0280a4dbcf10b5afd691`

- `meta/report/helio/atlas/leclerc.pdf` — SHA-256 `648df9a0b3c1237a6ca1d7cec22dfc3431300f4d64d4ebc57473c135c382767e`

- `meta/report/helio/atlas/math0.pdf` — SHA-256 `694cca0dcda501ec4a841b835db31da810b6d56ee88f2c5bc97555b8464cd022`

- `meta/report/helio/atlas/math1.pdf` — SHA-256 `769056524154bc7558d79419017886e7fd346a2854791648711237aa88f24a57`

- `meta/report/helio/atlas/math2.pdf` — SHA-256 `c5e208ec940c3b03dfa5b6e330a180b17921f57a1edf2d08f3a2e6d715a178fa`

- `meta/report/helio/atlas/math3.pdf` — SHA-256 `52228a96c18c3b342d46bbe186f070a9d284e61072622c4453f646d23ef5ad61`

- `meta/report/helio/atlas/math4.pdf` — SHA-256 `3309f233738c3c8676856e270a40187971ce46da67660a617479fd0f440b8516`

- `meta/report/helio/atlas/math5.pdf` — SHA-256 `5a1022160f4bdd59fd8583bd2f2f857aed87888a98e26d116a3860264ee79127`

- `meta/report/helio/atlas/math6.pdf` — SHA-256 `f84f5092795c2ef4b53b14f6e9be25bb29e85233c27b280631f2230403f8b286`

- `meta/report/helio/atlas/math7.pdf` — SHA-256 `9bebe5a8d95349dd1bce45a610bbb50b048bef1879bb55227e9c8e11f241aba6`

- `meta/report/helio/atlas/math8.pdf` — SHA-256 `ff5c8fdd652f4254f89c1881eb6c242ddd14803dda6ab8e5b610f7f5000aec1b`

- `meta/report/helio/atlas/math9.pdf` — SHA-256 `48b47b8687c1e48d9e64fad55c1cadc962900d2eb0e02d7b8bf19a21533c577f`

- `meta/report/helio/atlas/memory.pdf` — SHA-256 `038fc19aa130983cfc392cf2a6e8d9727a4d8422064854db8001225d990c1286`

- `meta/report/helio/atlas/overlap.pdf` — SHA-256 `fc43fd1ee18ba6b59ed9b9edcd3923ca6976b720d022332763ffc6394878f6b6`

- `meta/report/helio/atlas/paired.pdf` — SHA-256 `2dc4bc026a69fc0bdcc8c680b1de8ad0665f7a6e839dfe236ece6482da87b67d`

- `meta/report/helio/atlas/production.pdf` — SHA-256 `ea731dc5b1439e213b6995fc1dc021324017b5d24d1a96406cfc4647a8cc5b71`

- `meta/report/helio/atlas/surface.pdf` — SHA-256 `26e225eb15e03de296e650db0eb47ab8a2054f6a60b1e3d033c7571710f928d9`

## AST-20261212T112422-99cf12 — Guia de trabalho por hipótese e procedimento

**Registo:** 2026-12-12T11:24:22+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Distinguir objetivos, fundamentos, critérios, resultados e conclusões de cada experiência.

**Método e parâmetros:** Releitura do enunciado e reescrita das 25 experiências com passos numerados, critérios de comparação e referência aos cálculos arquivados. Separação dos testes futuros.

**Resultado e limitações:** Guia de 30 páginas. Confirmadas as seis rubricas em cada uma das 25 páginas experimentais. Preservada a edição técnica anterior.

**Impacto no artigo:** Os critérios sistematizam a interpretação posterior dos resultados e não constituem pré-registo.

**Ficheiros no momento do registo:**

- `meta/report/guia.py` — SHA-256 `b186cfe5d1cad0c4ce08ccaa88445cfa01ec38968bf5a63e7c9302f124fb8c97`

- `meta/report/guia.tex` — SHA-256 `d015d2f50b9488b993ed9f2239362d991d1392c31343d2ecf0efe25414b8cf06`

- `meta/report/ensaios.txt` — SHA-256 `32816d10ee9c226810985b1c2724840c3f23388d5ff24d21c900b34197c12975`

- `meta/report/criterios.txt` — SHA-256 `61fd73ba73c21752ac2c8f9a26228807089663fd3924692f58981f8444a8e74e`

- `meta/report/README.md` — SHA-256 `345eac92233762ad981f84ea4fe99753210594072e86740af979a12495281867`

- `exp/helio/README.md` — SHA-256 `04cbf50a16d570ea0412af6625e5583ed702e264487bcc3cc7b8c6736ccdd06e`

- `exp/helio/atlas/README.md` — SHA-256 `184c2f5a48536d4441f4aed497840c34ec396331e608d615c13135331edc84d5`

- `exp/helio/atlas/guia.pdf` — SHA-256 `0adda0714ac48b0d0d2eccee184daffcfacea22af20e0369a7c82d01429ac071`

## AST-20261212T174823-686444 — Calibração solar controlada das duas misturas do guião e das condições de fronteira

**Registo:** 2026-12-12T17:48:23+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Comparar estruturas com o mesmo raio, luminosidade e idade, sem otimizar a média dos oito intervalos radiais.

**Método e parâmetros:** MESA r24.08.1, 13 evoluções incluindo dois controlos, 1 massa solar na PMS até 4,57 Gyr. Ajuste de Broyden de Y, Z e alfa com difusão e opacidades OP aos alvos L, R e Z/X de 0,0231 ou 0,0181. Perfil de Basu por interpolação PCHIP. Comparação Eddington e recalibrações solar_Hopf e Trampedach_solar. Refinamento de malha e controlo deliberadamente ajustado ao GOLF.

**Resultado e limitações:** As 13 evoluções atingiram max_age. E1 GS98 e A3 AGSS09 fotossférica têm RMS de velocidade do som de 0,251% e 0,528%. H1 chega a 0,236%, semelhante ao GS98 com malha fina. Sem prova de convergência ou ótimo absoluto. A composição superficial do histórico é uma média em massa.

**Impacto no artigo:** Distinguir a calibração em luminosidade, raio e abundância superficial da seleção pelo perfil do som. A mistura GS98 reproduz melhor o perfil neste par de modelos, embora a base convectiva fique demasiado acima do valor sísmico.

**Ficheiros no momento do registo:**

- `exp/helio/base/calibrate.py` — SHA-256 `6f26bdfc7f5b92d37349e653b868cd3e39cff4985b95e4cbfe78d5fe417f5274`

- `exp/helio/base/protocol.md` — SHA-256 `ba1ae144783bcfa6f01f38424211431bc32f1be6aa7a651a52a75c769688e044`

- `exp/helio/base/calibration.log` — SHA-256 `363f1df563f66599af5e158ef9eead1b4927ae9b84ef9d6c6fd604e4e7368408`

- `exp/helio/base/refine_base.py` — SHA-256 `01c5336c8e251d7d0ff1480dff4887d5b3bf4506d153b69f7475a1cdb6bbc701`

- `exp/helio/base/refine.log` — SHA-256 `75eb5b0b18fe3c0936d42c00f663cf87740deed63a9a9c5fe5923c014e350098`

- `exp/helio/base/A0/inlist` — SHA-256 `fe5b9600d84efe583048a651ddda7410ac34cc1badef6a24a61abe4d903f8703`

- `exp/helio/base/A1/inlist` — SHA-256 `41e9c89a81c63696f2631854cd43dc24d95552f12fae134c8b28745e08fedad7`

- `exp/helio/base/A2/inlist` — SHA-256 `f586dcda7f934b87112fa8a2111100309d2693cfb6c469f30a9eecac6f554be1`

- `exp/helio/base/A3/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/helio/base/E0/inlist` — SHA-256 `b41b4d7f82a841b46009c9b2701b9ba79f36708f5b11f327fec96fee979fda00`

- `exp/helio/base/E1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/helio/base/H0/inlist` — SHA-256 `dacdde42d3b29a7d418bea039a56d19ecac1ef00aa315ed11e7ab85ab20dd1aa`

- `exp/helio/base/H1/inlist` — SHA-256 `23ee0b7c225f331abc273013bffca55e8fdd4aa9f95b979db731bef8590ee1ba`

- `exp/helio/base/T0/inlist` — SHA-256 `10db8abc10da6ccdb91900965b2ee04c46314d511f8b434ec2bf109ebbfa0505`

- `exp/helio/base/T1/inlist` — SHA-256 `8bf18253238cd748950ede5fd90191896143f55cbfe45bd7d40ffdea8b0f9f38`

- `exp/helio/base/T2/inlist` — SHA-256 `fe3da4f5e154927e9e20a587a2c86b4cf79da5d6e8558a7baba75d9100b2319e`

- `exp/helio/base/A0/parameters.json` — SHA-256 `6378546a2acc877514d30e3cb712f64a16bca19bca6b473f299c92a58f661eb2`

- `exp/helio/base/A1/parameters.json` — SHA-256 `759903090b261203bef9d1f160f7516c4a3c27d89c2df574b35cd99d8b97cafd`

- `exp/helio/base/A2/parameters.json` — SHA-256 `d589b73c951512bd1249aef525b670c64fb772366aa24a4552b5dc633a3e6116`

- `exp/helio/base/A3/parameters.json` — SHA-256 `68fd73faea9d0ac77c3427500f027874a5e315e2e830a8eef71076da7bab5daf`

- `exp/helio/base/E0/parameters.json` — SHA-256 `6e2a7b077802f3e916228e32c53ffe271d834524f92b497ef4d4287bb1eb73cc`

- `exp/helio/base/E1/parameters.json` — SHA-256 `b2260a36fd9dfc32cd4ff012147cb501a4f0912c0862b27db5f827993cdb56ab`

- `exp/helio/base/H0/parameters.json` — SHA-256 `931ee88c24638d06600c67c3c07562d3017231a01ec7ed301570d87555ffdf1d`

- `exp/helio/base/H1/parameters.json` — SHA-256 `e89b5d5e28445b92f260a6b9560b26ad65db0142a1fa5e652a504da479dcbc65`

- `exp/helio/base/T0/parameters.json` — SHA-256 `8e0c6baacfd6b72246dd6dad6bd5c23bfa8078120e76f4cf0ec4e3a4b5bcc556`

- `exp/helio/base/T1/parameters.json` — SHA-256 `03ba0e7e867892a6c8b7bc2a60f96e821c835c22c4dec902e95abfa6810c7005`

- `exp/helio/base/T2/parameters.json` — SHA-256 `c22afe374739e7052b07e6450f0589cc3007977a5b3d9eb0a6d498a05fe7ff7d`

- `exp/helio/base/A0/execution.json` — SHA-256 `3d6b265214ebe116f6b7b3e1befa03123728ef9a1b8f6b5cee089edb5458a1a8`

- `exp/helio/base/A1/execution.json` — SHA-256 `048a61c0aa080a9914635de675107b8cad77ba0396febb653da3d6befea81c71`

- `exp/helio/base/A2/execution.json` — SHA-256 `3a2caea349ebb3006ebb0e82ad3c9c99d76f81773b873ac8e04623be8ee04983`

- `exp/helio/base/A3/execution.json` — SHA-256 `314c3b9a1ddb61d1373d791d5125ef5b4cfe5afa37429c8ad21d1091448c2226`

- `exp/helio/base/E0/execution.json` — SHA-256 `cd232048811b8f78209263cef326f5207884931369e6bbc5160ed64200a883fc`

- `exp/helio/base/E1/execution.json` — SHA-256 `ec5ad028abe5dbd32a804fd31b40fe36b855be59ce419176d429a2a6cbaf4959`

- `exp/helio/base/H0/execution.json` — SHA-256 `df048614d5f6a30a65d9fb9cc9fe934902e8b77eb9215608eff726b2915ded60`

- `exp/helio/base/H1/execution.json` — SHA-256 `126e11b50e47ab96088892874d607a7be3adbbe816a6e014e32c394a32f1e065`

- `exp/helio/base/T0/execution.json` — SHA-256 `7b3a22b104bc54514c0c9e26972aa57c56d8174520214e7efb08a95b1ffe9fd1`

- `exp/helio/base/T1/execution.json` — SHA-256 `0f34e40d1b3096347b5d87f007c56c15814a1e4259030e23b0cc2276ce175d24`

- `exp/helio/base/T2/execution.json` — SHA-256 `8100fde8dc812eb559333f9c69d68f929b4846ea9027b37e5e81294d086f72ba`

- `exp/helio/base/A0/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/helio/base/A1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/helio/base/A2/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/helio/base/A3/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/helio/base/E0/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/helio/base/E1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/helio/base/H0/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/helio/base/H1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/helio/base/T0/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/helio/base/T1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/helio/base/T2/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/helio/base/A0/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/helio/base/A1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/helio/base/A2/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/helio/base/A3/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/helio/base/E0/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/helio/base/E1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/helio/base/H0/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/helio/base/H1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/helio/base/T0/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/helio/base/T1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/helio/base/T2/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/helio/base/A0/run.log` — SHA-256 `5764b71ef5b780dd628e1e7380bde526de720f6da59aad84eb687caba4a8b91c`

- `exp/helio/base/A1/run.log` — SHA-256 `6a4f75acadbbf859f7ff4ebfd600f8583fd9438a1ac0403c19655beb30b804a5`

- `exp/helio/base/A2/run.log` — SHA-256 `ea09657e8784a3ffb61723924af62e98ecb647fbed3aad16a45416be154833cf`

- `exp/helio/base/A3/run.log` — SHA-256 `eb4721451b9f1a0af964d2fb1fd50c4f726476fdeeaea6808b22b8deaba06b90`

- `exp/helio/base/E0/run.log` — SHA-256 `cea04c673ccb4dfe9748eecb33ecf7a1e6c9b3734447cadb8c6da958123371a3`

- `exp/helio/base/E1/run.log` — SHA-256 `4d68d9cf6dccaed8161b9806b5da88bdb0c3c47e3ad0e8094279754c00709aea`

- `exp/helio/base/H0/run.log` — SHA-256 `b9dbe178b5a034123d48e049199399946c6fc2901627515539f8923093bd0a81`

- `exp/helio/base/H1/run.log` — SHA-256 `6215ffa3ec5aa169826dcee789b469359a8675f4067fa3dacbaabb5472909a0b`

- `exp/helio/base/T0/run.log` — SHA-256 `e4abe4f89eaa21713e7db21c68bf37a27e57abf7ae0b5d591091eaa0a28fc063`

- `exp/helio/base/T1/run.log` — SHA-256 `28441b001b9cb289f8b4adb4674700d3a3ed48e88618f476e73e573ec6669cc1`

- `exp/helio/base/T2/run.log` — SHA-256 `f64b92157bd406a1ab0282820113b066bb51edb7c767af85b6b8df5320f032cc`

- `exp/helio/base/A0/LOGS/history.data` — SHA-256 `4e3a2ddb79b828bd0262b73c7bcb28d58260181ba2d8b58bcd025895746c6a4d`

- `exp/helio/base/A1/LOGS/history.data` — SHA-256 `cc47bfa9fe60a574fe01f64afd39a89e992d2cbd3e51e670708e20f228fe66da`

- `exp/helio/base/A2/LOGS/history.data` — SHA-256 `49b82b50b5e3eb731fcdda9345c36e522e4c21c333f5b9d512889acb58161731`

- `exp/helio/base/A3/LOGS/history.data` — SHA-256 `a6cd88e2b5c92d01f05b0c2f4bd1ee546808b886f38fbf2a4dda6cb738e6e0b9`

- `exp/helio/base/E0/LOGS/history.data` — SHA-256 `7e83ca1e024ae84599ca18500b68fc8ff2113f47273d8500be38bb490b9e503f`

- `exp/helio/base/E1/LOGS/history.data` — SHA-256 `f1bf4cbddfd4a946f3f28d85800bb09012cb156f879fbfc4235f6ff8dd2d209a`

- `exp/helio/base/H0/LOGS/history.data` — SHA-256 `1b282c1eadbc04128f5780096857b869bd614055ec97b26b9afcd2a458695d2f`

- `exp/helio/base/H1/LOGS/history.data` — SHA-256 `3530908c937238c83949d566ee0bb2e10ef4279ea09a8d636b8c0352faef7ca2`

- `exp/helio/base/T0/LOGS/history.data` — SHA-256 `c591615a0b1308187814132571d518520cfd13b74c8ccbf6c642dc90eadefa1b`

- `exp/helio/base/T1/LOGS/history.data` — SHA-256 `54b26dc2ddc5f3a2f3a39b901c25929753b2b7ec51931fade29b366efdb3c07a`

- `exp/helio/base/T2/LOGS/history.data` — SHA-256 `6c29728fa3174a4d6e50394527fda14c920c4a18c9915806b4d60c2a0eae7297`

- `exp/helio/base/A0/solar.profile` — SHA-256 `74ad451f6156941e58cccd7a856c9de43391cb1ff817f6c2efb6b2d214b222e7`

- `exp/helio/base/A1/solar.profile` — SHA-256 `dc97ca8a2bfdcc4f17c080c0127bfd2e4a234c5ccfc9db68ea5812947fd5c487`

- `exp/helio/base/A2/solar.profile` — SHA-256 `6444d2e6125966927b719ffde2d0efc9fcf275b03414332d1985a68feb686909`

- `exp/helio/base/A3/solar.profile` — SHA-256 `261e717fb34a4fbfeb11e0af558ece1278bea00996a0ddcbcd32586dae0743de`

- `exp/helio/base/E0/solar.profile` — SHA-256 `f185f0371d983acf0aa00364ae150286a7557e9b49024ecb5b47927aef9325d3`

- `exp/helio/base/E1/solar.profile` — SHA-256 `3fd9cca7447fc60d3bbaead6e3a00d1494a435412a1fde2464259d8def5a4b3b`

- `exp/helio/base/H0/solar.profile` — SHA-256 `372c593be13f107ea83c629c3c10ef88e317ec3a77b7d5761abfb20d0d441b2c`

- `exp/helio/base/H1/solar.profile` — SHA-256 `a960f125630603bfb6be5f5afd6fcd031b96667a77ebc476a679d7250147f23b`

- `exp/helio/base/T0/solar.profile` — SHA-256 `1df71cb5caf665b6eb36d73746b201358f9d1a547af3452fe03f4d7532cd4b64`

- `exp/helio/base/T1/solar.profile` — SHA-256 `e009556287ed54516fbb322e1aeaff514be9618275cfcfefbcaa93e3653d6e27`

- `exp/helio/base/T2/solar.profile` — SHA-256 `3c30a61021c2de8dc80418af4e21eace1e17f7fb4011670fd952fa1f1da4a5ba`

- `exp/helio/base/A0/solar.mesa` — SHA-256 `f699a50ad8d8222dd33ea6cad0d8123878e9e1542a0006e8e6cb5318e648c1ab`

- `exp/helio/base/A1/solar.mesa` — SHA-256 `6c8b208292d9f7131d10479346202ec8233b7d15198a8466ad60215754ea3338`

- `exp/helio/base/A2/solar.mesa` — SHA-256 `f7d6d39ae7437ad6fae744bdafdf141383d6d5b35bf001213de21741478babd2`

- `exp/helio/base/A3/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/helio/base/E0/solar.mesa` — SHA-256 `767b53f2b93f41276aca9460de6570e74f23ec16d31c7db91528764b89aa2679`

- `exp/helio/base/E1/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/helio/base/H0/solar.mesa` — SHA-256 `1fdf3ba97aa9d99ab71827ccb03e4f4ddc951c378d0775b45749e0669aec33ad`

- `exp/helio/base/H1/solar.mesa` — SHA-256 `f3653b3469eb4fc73740c7ff626b4597a77fdcd1bf2b316c72fbafefd26d0563`

- `exp/helio/base/T0/solar.mesa` — SHA-256 `2417df1740c8c0fbe0a4856975b119e007e749526e697a177f482daafd316da0`

- `exp/helio/base/T1/solar.mesa` — SHA-256 `de8bfa7a8eb767ecf3c5de02aaf3dc71722862d846766b1c8c3f426319e54a1d`

- `exp/helio/base/T2/solar.mesa` — SHA-256 `cd1f63972910ede5204eaff8da2a42d6a310aec05404e71763b146250c74e6e4`

- `exp/helio/base/A0/solar.mod` — SHA-256 `7872a7bb26e36222333974b6921af4a7222c3d00b04350add435022dec0e8e66`

- `exp/helio/base/A1/solar.mod` — SHA-256 `36f1d1ff4bc4fcf321ea97d4add5a4660fbf7cea971cefb07ce840081609e173`

- `exp/helio/base/A2/solar.mod` — SHA-256 `50e8980309a1098aee71546a3cc2be0a554e4f77b3c090664e16b6bdaa69aa26`

- `exp/helio/base/A3/solar.mod` — SHA-256 `92e2a465fa022f6465d490b7f9ffc60ebc8b69464c3e2e86bc8eb61bd5acd672`

- `exp/helio/base/E0/solar.mod` — SHA-256 `9853b673941971f1314a84449d9b82d516f55ef2594be283e2de6fc7482ddaaa`

- `exp/helio/base/E1/solar.mod` — SHA-256 `5c68c09615f04d1dc70267732a151e6deb738b0d083cc973450614ca22654dcf`

- `exp/helio/base/H0/solar.mod` — SHA-256 `d3a58bad158cadc81eb76fee96b264f4a1db36fbdc0820d1412cf0d0a2f2fa8d`

- `exp/helio/base/H1/solar.mod` — SHA-256 `043755a4cd4cc719ac8b0e954ea87e2a1ce4b3768e5f38d0510a23e14345c9b8`

- `exp/helio/base/T0/solar.mod` — SHA-256 `b5634f244c43f3d1128da6eea7f36063c7db7c9971e80bfec86da1ee9ceb5c20`

- `exp/helio/base/T1/solar.mod` — SHA-256 `87f3875e9b7c59b98781e146433703f0700cc2b8f5fa145513960fa803e57619`

- `exp/helio/base/T2/solar.mod` — SHA-256 `30022f0da51166756c6625e851df41ca0b487db0fefe9adac8413a047c4bc447`

- `exp/helio/base/fineE1/inlist` — SHA-256 `eebfda26ba3f96dd664a7cec6db75033ce6764f9e835709800a152b9c0a7d607`

- `exp/helio/base/fineE1/parameters.json` — SHA-256 `9c2ba6ddebf9b4c457c9b8b64dbd86d85dd426cbe023c7b8f9fe09104d6ace4e`

- `exp/helio/base/fineE1/execution.json` — SHA-256 `4b44c2abe5f1c5cf17859c0165753091830c5a7142177d830d56428427721440`

- `exp/helio/base/fineE1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/helio/base/fineE1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/helio/base/fineE1/run.log` — SHA-256 `6e8a264f8946bbdccab279da78e222da3dd972e7ee0c2633dfd9f9274cf52aa9`

- `exp/helio/base/fineE1/LOGS/history.data` — SHA-256 `b075de5db49f7d0519ab17496340d570d4f1153b8d48b098cba14cdf5c82d78a`

- `exp/helio/base/fineE1/solar.profile` — SHA-256 `55654fe20a56b35d2e437977516a4651b67f086c4d2cd8e6ef26e9ecaaa077d9`

- `exp/helio/base/fineE1/solar.mesa` — SHA-256 `95489f36915d19cd0079feaaa5fbe24183345b23bcc158aa1b52a7ebcba0abfd`

- `exp/helio/base/fineE1/solar.mod` — SHA-256 `880bca1061c1d34e3d1dc62a21ca11b0abbc0a9c51b89b2d66918a819e29a36e`

- `exp/helio/base/circular/inlist` — SHA-256 `c7cba2240854af5ebcdcface7b2a6dd04bc6dd13e9f4ea462faf335013d83993`

- `exp/helio/base/circular/parameters.json` — SHA-256 `1f21137403717211cad6bc70b59940dbdf6b1542b8f5144ad3aa10d9187c4b1e`

- `exp/helio/base/circular/execution.json` — SHA-256 `5099a570c2bc6c103a8b3519ff28671b102e57cf92b3200b0472ed1c3655db8d`

- `exp/helio/base/circular/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/helio/base/circular/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/helio/base/circular/run.log` — SHA-256 `478c1c6daf60af8c41ec61c0e089d49970d42ba045d25936c30e3345f67c4d4d`

- `exp/helio/base/circular/LOGS/history.data` — SHA-256 `e1ad58a16828a48cc5c0e57029738a8d2ec21516f170b66ca497360427713434`

- `exp/helio/base/circular/solar.profile` — SHA-256 `bdc3aaff93b5b0476d989dbdb3e165e58643839032eab8bf3d7116c3f6a8cdaa`

- `exp/helio/base/circular/solar.mesa` — SHA-256 `27116675136d9655e333ff782d9f112c0878ecac6885e59547263a8fc5e89fec`

- `exp/helio/base/circular/solar.mod` — SHA-256 `8ac72d1b7c7595f610ed0c5560ed7a3740ad5a031a212bb89b2cd12c01d7003e`

- `exp/scripts/solar_calibration.py` — SHA-256 `9a9124bcc12f74d165b04ea17606a2b0578e17f63f5daa26b86b3a520e550c0d`

- `exp/results/solar_experiments/trials/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `exp/labastro/models/05_gs98_ref/inlist` — SHA-256 `c80057c31ce1e12214bfff414f18f4ada0083673ad1fc1ea80fe72b4f90226a3`

- `meta/student_project-package_26-27/SoundSpeed/basu_09.txt` — SHA-256 `accb9f0df84adf868b139f4a2f746e10bd02cd56290f42b60fec7e270c30cb78`

- `meta/student_project-package_26-27/solar-mesa-24.08.1/inlist_project` — SHA-256 `689b3596bca8a520ec927b1a4ccfb38068f01194d598ce8b6fd20b9e21e319ef`

- `meta/student_project-package_26-27/Astrophysics_Laboratory_Project_Guide_2026-2027.pdf` — SHA-256 `145020e9f441ae7e0fa5588d390d7655ee7f73f20f20330d48619c54756d50f3`

- `meta/baseres/sun/dados/B16_estrutura.csv` — SHA-256 `d17f373501277e72b251d6c0b8a1f9cf9caf77cc9cb3b3895e869e1c8e781eb5`

## AST-20261212T174823-9b5984 — Grande separação radial, dependência da banda e controlo circular

**Registo:** 2026-12-12T17:48:23+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Determinar se o modelo mais próximo do GOLF dá a representação mais consistente da estrutura.

**Método e parâmetros:** GYRE 7.2.1, ficheiro do guião e duas grelhas mais densas. Reajuste das quatro séries em duas máscaras, ordens radiais 15 a 23, centros, intervalos, declive e 300 realizações anteriores. Testes locais com D0, DY, DZ, DA. Transferência Ball e Gizon dos dipolos BiSON para radiais GOLF. Verificação por grau e diagnóstico de homologia.

**Resultado e limitações:** GOLF C1 PM2 com máscara 134,3049 microHz, E1 135,0084 e A3 134,9025. Depois da transferência empírica 134,3905 e 134,5493. Controlo circular 134,3137 e erro RMS dos centros 12,595 microHz. A resolução da estrutura e a banda importam. Incerteza de Monte Carlo condicional, sem independência plena entre os observáveis.

**Impacto no artigo:** Comparar também os centros e os oito intervalos. A média telescópica depende apenas das pontas. Apresentar a previsão adiabática em separado do teste empírico da superfície.

**Ficheiros no momento do registo:**

- `exp/helio/base/observations.py` — SHA-256 `be1aeddfb8a78a2e809a811d43a9fd053226cc94f7caba86fff4dafe7387e335`

- `exp/helio/base/analyse.py` — SHA-256 `70ba8bacc97cf4ad98d7deff69ff2da3e69071e961e34f8a538bd93b390c9e86`

- `exp/helio/base/scan.py` — SHA-256 `fafd0c34ecae4922417d2af41641fa5cd976504cefe87c8d6a1856753d1cda1f`

- `exp/helio/base/sensitivity.py` — SHA-256 `369af02e6b5627a014f313fe77d133cccb0ebd47ee77c1dfd92e59005b92dd61`

- `exp/helio/base/follow.py` — SHA-256 `63b4e35150acdea7adfe09c907646f0049a769e39dad71e26c4809f610915f58`

- `exp/helio/base/circular.py` — SHA-256 `0c5ae65ad3fc21997827070d357f664c6d23568848fde243c3f567c316369a6e`

- `exp/helio/base/checks_base.py` — SHA-256 `e8cb9e8682e9b080404b39e9fed2c3f25c09b0b8758cfe5bcc619e233b80fea8`

- `exp/helio/base/centres.csv` — SHA-256 `e389f6892dc02f09a279be85a7025e54cfc60a4ed01742359346b4619583e7fd`

- `exp/helio/base/circular.csv` — SHA-256 `59ca74ff6fce78ba8d542abcfdc6536bbb8cb3355350f3545f389735d4571cd2`

- `exp/helio/base/estimators.csv` — SHA-256 `34b2bedf596d0c45cb5c022c68f94351b8a94ad4c78dbd27487818a1c21bdc6d`

- `exp/helio/base/local.csv` — SHA-256 `da103b910657a47c1297b95818dc9d24a532db0f0fc27b5c4ae5839a7a735a77`

- `exp/helio/base/follow.log` — SHA-256 `20d6d728b06479bc022ec127e1da60f34766688e1aca99496d7399e204b9c86d`

- `exp/helio/base/check_scan.log` — SHA-256 `459c95297b8a856c8ce4bab8ec0c39b71399ec39b74d007e75516046d05aaa62`

- `exp/helio/base/obs.log` — SHA-256 `99bed7654c67587cd81b7ff611c27874d6d307096b997315d4338a3643ca7f1f`

- `exp/helio/base/circular.log` — SHA-256 `6d5b67342c706ee42f90833eb24f3b9b8d246107371284daaf5709a857b989b9`

- `exp/helio/base/sensitivity.log` — SHA-256 `4dbde7a77fe4b14c6f91d7151afb2b1b3b5a6d502f1bb6475a30ad7096dbed93`

- `exp/helio/base/gyre/A3/dense/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/helio/base/gyre/D0/dense/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/helio/base/gyre/DA/dense/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/helio/base/gyre/DY/dense/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/helio/base/gyre/DZ/dense/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/helio/base/gyre/E1/dense/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/helio/base/gyre/E1/double/gyre.in` — SHA-256 `a94a3da86f73fd10e919043c2d4fb42ef1e003623e18a413cdbf207401c79ae8`

- `exp/helio/base/gyre/E1/guide/gyre.in` — SHA-256 `63fc1448fbeaa60846b2c7069a3ae8000c30c6ddf530f9a2fa834f7bd4b6bc03`

- `exp/helio/base/gyre/H1/dense/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/helio/base/gyre/N/dense/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/helio/base/gyre/N/double/gyre.in` — SHA-256 `a94a3da86f73fd10e919043c2d4fb42ef1e003623e18a413cdbf207401c79ae8`

- `exp/helio/base/gyre/N/guide/gyre.in` — SHA-256 `63fc1448fbeaa60846b2c7069a3ae8000c30c6ddf530f9a2fa834f7bd4b6bc03`

- `exp/helio/base/gyre/T2/dense/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/helio/base/gyre/circular/dense/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/helio/base/gyre/fineE1/dense/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/helio/base/gyre/A3/dense/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/helio/base/gyre/D0/dense/freqs_summary.txt` — SHA-256 `366fd2de0e8c05b98a397ff8bec2eb98bce6633330816334536216e7b50f148d`

- `exp/helio/base/gyre/DA/dense/freqs_summary.txt` — SHA-256 `56de3e28f5f5defcb2f9512c5981f29f6a732e93f50d48809e92e129e6d7a241`

- `exp/helio/base/gyre/DY/dense/freqs_summary.txt` — SHA-256 `dbcd32b0c19e1a167ee3b9fe57462949f7c68e6d7cb7851653ccd0e445f188fe`

- `exp/helio/base/gyre/DZ/dense/freqs_summary.txt` — SHA-256 `5df812b217646894a92200156878df09fdcd90fd2651350f75430f5f8b92e5f0`

- `exp/helio/base/gyre/E1/dense/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/helio/base/gyre/E1/double/freqs_summary.txt` — SHA-256 `7ff22ce3edf35ffe894baf30c9c1188d8f9f4864eb0242c59da8261a36232f08`

- `exp/helio/base/gyre/E1/guide/freqs_summary.txt` — SHA-256 `234a02bc5ff0f20e6bfc689c027188280a1d5b631f1729b7744a6b3909e14986`

- `exp/helio/base/gyre/H1/dense/freqs_summary.txt` — SHA-256 `e7bf838aa5f02eb4cd5fded388eb818a84bc27868fdd8e8927dc540424662c47`

- `exp/helio/base/gyre/N/dense/freqs_summary.txt` — SHA-256 `c8e464b442313f01792a6fe7f6e6e23d0b374fb7ccf10b1cbb7ee4ad162f034c`

- `exp/helio/base/gyre/N/double/freqs_summary.txt` — SHA-256 `ee4db3e4038c9d76d0c060192f6daf2fb3525fb6491c8159293fc001eabded39`

- `exp/helio/base/gyre/N/guide/freqs_summary.txt` — SHA-256 `1428bed73d8644148ee0401a723a40d51c18e568b0516e69b91e6cd5dffc3eb2`

- `exp/helio/base/gyre/T2/dense/freqs_summary.txt` — SHA-256 `f0629709f35d9a7bfd9c84cf2d6162112600147869d32c74c103cbb7a943d613`

- `exp/helio/base/gyre/circular/dense/freqs_summary.txt` — SHA-256 `0b95eaf4474582e8d4b7ee0103147ebba66c166aeae7b086029b206d4b3375f4`

- `exp/helio/base/gyre/fineE1/dense/freqs_summary.txt` — SHA-256 `bed425918007ddc76b6e6baf6694febb0dfdc578cbbef32da574403aa6937891`

- `exp/helio/base/gyre/A3/dense/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/helio/base/gyre/D0/dense/solar.mesa` — SHA-256 `7716ff3ca8f1a0ab99c580186662e04fe66c3b7b5f81b07a9556fda8793fc870`

- `exp/helio/base/gyre/DA/dense/solar.mesa` — SHA-256 `4eccb9735d5cac6785b0ad54335402206993c5b43d5af9612db1ced48bfc82ae`

- `exp/helio/base/gyre/DY/dense/solar.mesa` — SHA-256 `54b1a2090b0723eb0c9d3d5a226ddf42aaf79bcd870f8250bb806a4abfd15021`

- `exp/helio/base/gyre/DZ/dense/solar.mesa` — SHA-256 `d86a5bace7593830b591ed2a01cc4305dde75d9699a567dbc2260ad85de61d70`

- `exp/helio/base/gyre/E1/dense/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/helio/base/gyre/E1/double/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/helio/base/gyre/E1/guide/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/helio/base/gyre/H1/dense/solar.mesa` — SHA-256 `f3653b3469eb4fc73740c7ff626b4597a77fdcd1bf2b316c72fbafefd26d0563`

- `exp/helio/base/gyre/N/dense/solar.mesa` — SHA-256 `ec94e513114e62792dc047dd710910918a8a61b8a0770b6618a1556777eda0dd`

- `exp/helio/base/gyre/N/double/solar.mesa` — SHA-256 `ec94e513114e62792dc047dd710910918a8a61b8a0770b6618a1556777eda0dd`

- `exp/helio/base/gyre/N/guide/solar.mesa` — SHA-256 `ec94e513114e62792dc047dd710910918a8a61b8a0770b6618a1556777eda0dd`

- `exp/helio/base/gyre/T2/dense/solar.mesa` — SHA-256 `cd1f63972910ede5204eaff8da2a42d6a310aec05404e71763b146250c74e6e4`

- `exp/helio/base/gyre/circular/dense/solar.mesa` — SHA-256 `27116675136d9655e333ff782d9f112c0878ecac6885e59547263a8fc5e89fec`

- `exp/helio/base/gyre/fineE1/dense/solar.mesa` — SHA-256 `95489f36915d19cd0079feaaa5fbe24183345b23bcc158aa1b52a7ebcba0abfd`

- `exp/helio/base/gyre/A3/dense/log` — SHA-256 `fefeb9f42e014bcb11b0fa24a3b5de73351d60ab1e699170f835ff0c855d84a1`

- `exp/helio/base/gyre/D0/dense/log` — SHA-256 `a1d84a949c595bb64d48fe9afcce8cb17bfa74c1cb9909e108e30567e6ba9664`

- `exp/helio/base/gyre/DA/dense/log` — SHA-256 `796b1429c8c30fa43ddd688f48eeb25ac2f77a79968fbca12d8be5c5fff47f8a`

- `exp/helio/base/gyre/DY/dense/log` — SHA-256 `3574100d6b2d00b911ce0d3f8b826ff59db772d07e13bee0f3822bfb9548f660`

- `exp/helio/base/gyre/DZ/dense/log` — SHA-256 `1b1e06d753699676c7633997ac3ed5e89b56780544cfe4a173e7527775d58450`

- `exp/helio/base/gyre/E1/dense/log` — SHA-256 `cfe3c14d58f3243f8fa547009897aaa7527d3752aadc19c53c10516c52f4f4a9`

- `exp/helio/base/gyre/E1/double/log` — SHA-256 `cdd9bd470754f5c8fd17c3e95437cd889a5e2952860517bfeb53467154dc6af9`

- `exp/helio/base/gyre/E1/guide/log` — SHA-256 `72148b41020060db214dab692d682941fffe5183f6f9d1bb0dcb880ed41aeccd`

- `exp/helio/base/gyre/H1/dense/log` — SHA-256 `6f9e8ac3495d971b5c075e439d55ec788d4e3df8f3279c08b6eb17128920d822`

- `exp/helio/base/gyre/N/dense/log` — SHA-256 `e40669a3892b5ab1fea3062f29493982c662c992379cff338bf7a8c6181ddd64`

- `exp/helio/base/gyre/N/double/log` — SHA-256 `d924a4a78031d75a174496ea19fe1407a6c6652e80ad6c8ead3f4a256dbd294c`

- `exp/helio/base/gyre/N/guide/log` — SHA-256 `7cd68e7c93b6b65faede22e0d7665dff576131406a6787e5e01e97b89f251c35`

- `exp/helio/base/gyre/T2/dense/log` — SHA-256 `099e7aab7c5f6a0d4bc2c2c5db13b488e5c8777690f54ea8d9c9cff742cb0bac`

- `exp/helio/base/gyre/circular/dense/log` — SHA-256 `7f14ef2f7418453ce7cae12985d97ef05f843560626fb0070483df24f54d74e3`

- `exp/helio/base/gyre/fineE1/dense/log` — SHA-256 `0d5e42feb39ee3d5ff4f178f6be8b7afc1c05b217994e243988522f5aa2e0a47`

- `exp/helio/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/helio/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/helio/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/helio/obs/audit.csv` — SHA-256 `6cb85c9cebbb637b00007092e6080243ef839a379066ec21470823b0d5c974de`

- `exp/helio/results/modes.csv` — SHA-256 `73daee5008454dfb5bab906d0dc5934da6c9c7f399fca0b7dc83530d7c6f79c6`

- `exp/helio/results/large.csv` — SHA-256 `c7c451a5f159cc012fffc20d153898c47178cc1387569366d3fa66bc16d3a693`

- `exp/helio/runs/Newton/solar.mesa` — SHA-256 `ec94e513114e62792dc047dd710910918a8a61b8a0770b6618a1556777eda0dd`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `meta/student_project-package_26-27/DataSeries/readme_data_golf.txt` — SHA-256 `058a064bbb988c9a584e9160237cb83d8d5b9267141796e914660dd0f8d9aa7d`

- `meta/student_project-package_26-27/solar-mesa-24.08.1/gyre.in` — SHA-256 `63fc1448fbeaa60846b2c7069a3ae8000c30c6ddf530f9a2fa834f7bd4b6bc03`

- `meta/baseres/sun/dados/GOLF_Lazrek1997.csv` — SHA-256 `3315a84fa8e1eea2cb831f3446a38d073b05dbc0405b753cfc03d17f53d1522d`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `exp/helio/base/final/centres.csv` — SHA-256 `8da39c3a5380e3634dcb84449dae1bf597ce2bb36d42c4442a5e7f29bf75c26a`

- `exp/helio/base/final/degree.csv` — SHA-256 `b6344c3fba6ec6e1d7b3fe0349e9fe6d3e365a0654f17a39ca776f32bb28181c`

- `exp/helio/base/final/density.csv` — SHA-256 `93ee675307445b5340818fbb45ae0b9523967e8be8ec55f7902eea31b24467f6`

- `exp/helio/base/final/intervals.csv` — SHA-256 `b8378842232dc15c014e94376df1c69aa6d826a5c18f001ead3cab5b0371e99d`

- `exp/helio/base/final/profile.csv` — SHA-256 `2690987125771ed88cc0ff665d493a0e8c5ae2d46f61af6e8f45c107c3c81654`

- `exp/helio/base/final/results.csv` — SHA-256 `cf2d8fc5775a94b4492707fa93af2062daaaafd1054b5f3d68f8f33ddda17cb9`

- `exp/helio/base/final/sound.csv` — SHA-256 `172c6b5e55cff96b895f99a8a763ca309502eb98bb63fc0c53e4a5db89a5738a`

- `exp/helio/base/final/structure.csv` — SHA-256 `c1c626e87176b66e917e80837d38bbb4aead1fe6e61847346faa204a3952a23a`

- `exp/results/solar_experiments/trials/D0/solar.mesa` — SHA-256 `7716ff3ca8f1a0ab99c580186662e04fe66c3b7b5f81b07a9556fda8793fc870`

- `exp/results/solar_experiments/trials/D0/solar.profile` — SHA-256 `95e19f3831e200c10e794ec7a1df608cc11347a75814d208c13a7d568055beb9`

- `exp/results/solar_experiments/trials/D0/LOGS/history.data` — SHA-256 `9e85c8e10659f66d3ad522cf5cfdde76c9d4c06f87238be69671a03b9e0d826c`

- `exp/results/solar_experiments/trials/D0/parameters.json` — SHA-256 `9285048efe9938b0a871bc2efb05e0c101040b8e7773964dabe2f5fc3c397371`

- `exp/results/solar_experiments/trials/D0/execution.json` — SHA-256 `acdcfe2e21448e362bab8bbbfa56383a4f3e36a022f2e41a4fa5b19a3737537f`

- `exp/results/solar_experiments/trials/D0/run.log` — SHA-256 `9ef29e4805c5f10620595e0d64b256043ffab8052a798c3f42af43b073b568a0`

- `exp/results/solar_experiments/trials/DY/solar.mesa` — SHA-256 `54b1a2090b0723eb0c9d3d5a226ddf42aaf79bcd870f8250bb806a4abfd15021`

- `exp/results/solar_experiments/trials/DY/solar.profile` — SHA-256 `2fceea2c25093fb82968189ba8372a416c30bc3cc71ed943a0fc3b5f424093a5`

- `exp/results/solar_experiments/trials/DY/LOGS/history.data` — SHA-256 `df9d0e3e7248d34f2f86d4124257237fbcd4da9dfd46ad04ee9350cc8b3b81f2`

- `exp/results/solar_experiments/trials/DY/parameters.json` — SHA-256 `993c7535a5fafdfc6c1288d87ef6730ecd8c99cad1a63f8838ddb18eecc35c1e`

- `exp/results/solar_experiments/trials/DY/execution.json` — SHA-256 `5a02996b74c4b20c4406183126ed3385b19684d3fa5cacc91870f8507e2d4f01`

- `exp/results/solar_experiments/trials/DY/run.log` — SHA-256 `4707f4d74e7a2e095c466ce89708a0d909daf43cdf18b70c916d5460c524ac41`

- `exp/results/solar_experiments/trials/DZ/solar.mesa` — SHA-256 `d86a5bace7593830b591ed2a01cc4305dde75d9699a567dbc2260ad85de61d70`

- `exp/results/solar_experiments/trials/DZ/solar.profile` — SHA-256 `a52d4bc38198d51f7ff006d8a62428656af7bbe631bd8e79ec6853bc35284e27`

- `exp/results/solar_experiments/trials/DZ/LOGS/history.data` — SHA-256 `779eec13431081adf26133bc77e66f5f13e1212806d516cbb0be3fd624422112`

- `exp/results/solar_experiments/trials/DZ/parameters.json` — SHA-256 `62160a31c509c609e01475870207b799485928e8cb8c1746c1d530d2603016e5`

- `exp/results/solar_experiments/trials/DZ/execution.json` — SHA-256 `2c34ac93f4dc6b279649168b076e76851b2a7613870a42576ef218331cbea0b7`

- `exp/results/solar_experiments/trials/DZ/run.log` — SHA-256 `f7b947dc50be546a29a604b93047748281d1744b353604e324bf1c80aa8804b5`

- `exp/results/solar_experiments/trials/DA/solar.mesa` — SHA-256 `4eccb9735d5cac6785b0ad54335402206993c5b43d5af9612db1ced48bfc82ae`

- `exp/results/solar_experiments/trials/DA/solar.profile` — SHA-256 `05e6f7500b30b0e05360214c09f26bbd5426fd4224056c943da9692f895b15ab`

- `exp/results/solar_experiments/trials/DA/LOGS/history.data` — SHA-256 `48735899f97140cef1c56a0f9437e500f892526bc5c1b464369daa4866edf821`

- `exp/results/solar_experiments/trials/DA/parameters.json` — SHA-256 `8f393fd3ca547265beb0d040051efbd3f8a00be3b9a5ff6315d224b85bf44cb6`

- `exp/results/solar_experiments/trials/DA/execution.json` — SHA-256 `d271b5008050caf6feb5b446d550558486025ad915462a817efaded453ce2357`

- `exp/results/solar_experiments/trials/DA/run.log` — SHA-256 `c48226937eaea9cc98028367dd662eb61f8fed1a5ed8d9547384ed9887cbb6ca`

## AST-20261212T174911-4add6c — Verificação e reprodução das previsões acústicas de base

**Registo:** 2026-12-12T17:49:11+00:00 · **Tipo:** software · **Estado:** completed

**Motivo:** Permitir inspecionar os modelos e recalcular as estatísticas a partir dos centros e dos ficheiros do GYRE.

**Método e parâmetros:** Verificação do fim das evoluções, consistência dos perfis e das grelhas, validação dos intervalos e dos centros, figuras e documentação. Referências de Capelo e Lopes (2020), Basu et al. (2009), Vinyoles et al. (2017), Broomhall et al. (2009, 2011), White et al. (2011), Ball e Gizon (2014), Farag et al. (2024) e MESA r24.08.1 no README.

**Resultado e limitações:** Verificações concluídas. Arquivo extraído à parte e estatísticas brutas e figura de contraste reproduzidas. A repetição integral requer os dados e módulos originais. A sequência de repetição não foi novamente executada de ponta a ponta.

**Impacto no artigo:** Apresentar a comparação a atmosfera fixa e documentar o efeito da malha. O controlo circular explicita por que razão uma média correta pode coexistir com frequências sistematicamente deslocadas.

**Ficheiros no momento do registo:**

- `exp/helio/base/repeat.sh` — SHA-256 `15499714d30771f6a7257283ee677261e3e58b4e45858073b7b0f6caa9cd9bfa`

- `exp/helio/base/figure.py` — SHA-256 `02983ddc9fe2bae92044095e95f6e4df25d6be41595ee5a6c1f81588cc645f8b`

- `exp/helio/base/contrast.py` — SHA-256 `b517ce6e9e9066ac1a6afd802d82e08d984da36b6392043037c30f802a607f18`

- `exp/helio/base/verify.py` — SHA-256 `1a146a1af37fbf431bf8eaecb027a042ed617f557c4049114f6bef816cca909a`

- `exp/helio/base/README.md` — SHA-256 `5a21d9aa8302222f5503ff154de731f4b3d4a2a08f69824b0182404acd8221bb`

- `exp/helio/base/contraste.pdf` — SHA-256 `5ddd32fef7c0792ab0ee62640b6357cb806728f33e10d492f398f7bb22d03f13`

- `exp/helio/base/contraste.png` — SHA-256 `dae04a57fb9a1ff13c2a6c4c3a03e14f2ebaabd44a2a72248a6c10693f350a0f`

- `exp/helio/base/base_solar.zip` — SHA-256 `b4ea9eded23e5c826cb82d474ee2d03451ba1ea9cecb1f12290be2da9a58e469`

- `exp/helio/base/bundle.py` — SHA-256 `e811995f771cac5e5a4e672a62f60ca2253f536dc903053ac0ffa37253e0291c`

- `exp/helio/base/recheck.py` — SHA-256 `693adcacc0884bd53fbe7fe4bb1680ab958fed5b42026f8a05cb08934e1b45aa`

- `exp/helio/base/final/comparacao.pdf` — SHA-256 `473d03ce20d6e8e7f7d1a6ff152be25cfb076058002f8e918be423aedb299202`

- `exp/helio/base/final/comparacao.png` — SHA-256 `94fa3a1e8cc3477e44bd58280edd5fd78c9428d93697049c49110c2a6c8380cc`

## AST-20261212T180849-f4066d — Estabilidade dos centros do GOLF e covariância das diferenças sucessivas

**Registo:** 2026-12-12T18:08:49+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Distinguir as restrições do catálogo de uma identificação independente e testar a propagação do erro.

**Método e parâmetros:** Reajuste C1 PM2 com janela fixa, limites de cinco microHz de cada lado e três deslocamentos iniciais. Comparação dos intervalos adjacentes nas 300 realizações já guardadas.

**Resultado e limitações:** Variação máxima dos centros radiais inferior a 0,000011 microHz. Correlações entre intervalos adjacentes de -0,61 a -0,35. Desvio da média 0,01492 microHz, contra 0,04363 se os intervalos fossem independentes. As identificações mantiveram-se fixas.

**Impacto no artigo:** O artigo da grande separação explicita os limites de ajuste na secção 4 e a covariância na secção 5.

**Ficheiros no momento do registo:**

- `exp/helio/base/article_check.py` — SHA-256 `f3acc954907568f0d412c1613257b4ac78546929c5a95a577ea24536883ccc05`

- `exp/helio/base/article_fit.csv` — SHA-256 `cf34be53561dd4bc204d51563217c0e23d513482dbdefcb776704989fe4876f5`

- `exp/helio/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/helio/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/helio/obs/primary.npz` — SHA-256 `75666614bf55a5becae42617fb7aa3d19f45357ba8ba697e144f9f2d9222e4f5`

- `exp/helio/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/helio/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `meta/baseres/sun/dados/GOLF_Lazrek1997.csv` — SHA-256 `3315a84fa8e1eea2cb831f3446a38d073b05dbc0405b753cfc03d17f53d1522d`

## AST-20261212T180849-54b3e0 — O que mede a grande separação solar? Artigo autónomo do projeto de base

**Registo:** 2026-12-12T18:08:49+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Ligar a teoria acústica a uma comparação auditável entre MESA, GYRE e GOLF.

**Método e parâmetros:** Artigo XeLaTeX com duas colunas, cinco figuras vetoriais, seis tabelas e fontes ligadas. Dados das quatro calibrações e controlos, perfis, espectro e ajuste, erros dos centros, desvio da média e transferência BiSON. Referências e interpretação nas secções correspondentes.

**Resultado e limitações:** Oito páginas compiladas em Tectonic e revistas após renderização. A calibração exclui as frequências GOLF mas utiliza uma inversão sísmica na escolha. Incerteza estatística condicional e correção empírica apresentadas separadamente.

**Impacto no artigo:** Uma experiência de calibração direta mostra como acertar na média dos intervalos pode ocultar grandes desvios nos nove centros. Artigo autónomo, sem substituir os estudos anteriores.

**Ficheiros no momento do registo:**

- `meta/report/separacao/analise.tex` — SHA-256 `9a5cefb05d463deaf1bb2b028e45af8125006ee771b3c461feb633d5671fb72c`

- `meta/report/separacao/calibracao.tex` — SHA-256 `9ad83c450bd1f05a0d227ca946755a73c1cd4fe8999bdf357554c8529436c673`

- `meta/report/separacao/conclusao.tex` — SHA-256 `da0f30e98e7a5b789169fff3594dc2d81444c54c120026a2dc1732a00b787a88`

- `meta/report/separacao/modos.tex` — SHA-256 `b3f63928c194d125590a092f7d9c677565fe1d1b06d5bf45f0a8a4c10ab47351`

- `meta/report/separacao/observacao.tex` — SHA-256 `a17def182479050a541a93c7e0946898a5039d07e78578d8e12bc5adaf605081`

- `meta/report/separacao/separacao.tex` — SHA-256 `1df401452bff50a0eff6a851c3601cfb2df40fa189d12a313220df6c0fefa64a`

- `meta/report/separacao/STIXGeneral.ttf` — SHA-256 `167378031e2dddc6216d67819c9260e9a06ffc4c478e4e23cb98a6fd44b183c2`

- `meta/report/separacao/STIXGeneralBol.ttf` — SHA-256 `e8533dc7083fa346bda1933d60ea4a83b67d0945bceaf1b3541f82b4a0e2c6a0`

- `meta/report/separacao/STIXGeneralItalic.ttf` — SHA-256 `6cfcb333d22b7c3c623bdfd40174f14c85c3d6731ca6166c1edc80140eae8527`

- `meta/report/separacao/LICENSE_STIX` — SHA-256 `bab3d31dfef07f483624f2f65f2711e76065b8e7273278b1c071ede1041c9959`

- `meta/report/separacao/README.md` — SHA-256 `1babc4fd7c908aaa426a471463685d30c97468a6c3fb12248e43123808b78f77`

- `meta/report/separacao/figuras/ajuste.pdf` — SHA-256 `d8e8e9dbea62a9507cfa0040e5cca8ba82316c05e1cb76504a92447d69a32543`

- `meta/report/separacao/figuras/controlo.pdf` — SHA-256 `c4db4f76815aa10e1e754e2f67deb94c691bb03e0f4f2b7d44e987d5a66b6af1`

- `meta/report/separacao/figuras/estrutura.pdf` — SHA-256 `310dbe49c0315359075752330bf0cf893259c92bf5d2568f5bbbd16902f710f7`

- `meta/report/separacao/figuras/golf.pdf` — SHA-256 `3c55a405d9ee83c0a03598af7fd7c4c0ac7e1cf5f6166d0865f2d4f0d95a655b`

- `meta/report/separacao/figuras/superficie.pdf` — SHA-256 `4a1563eae456e940b2f9fad3d5798821c4c6d81ca930410cf6ba037bdf5325a6`

- `exp/helio/base/article_figures.py` — SHA-256 `610912c2c1cc3d4715739812a987f65506846009b00141772e83f7b0e6f52c96`

- `exp/helio/base/article_fit.csv` — SHA-256 `cf34be53561dd4bc204d51563217c0e23d513482dbdefcb776704989fe4876f5`

- `exp/helio/base/centres.csv` — SHA-256 `e389f6892dc02f09a279be85a7025e54cfc60a4ed01742359346b4619583e7fd`

- `exp/helio/base/circular.csv` — SHA-256 `59ca74ff6fce78ba8d542abcfdc6536bbb8cb3355350f3545f389735d4571cd2`

- `exp/helio/base/estimators.csv` — SHA-256 `34b2bedf596d0c45cb5c022c68f94351b8a94ad4c78dbd27487818a1c21bdc6d`

- `exp/helio/base/local.csv` — SHA-256 `da103b910657a47c1297b95818dc9d24a532db0f0fc27b5c4ae5839a7a735a77`

- `exp/helio/base/final/centres.csv` — SHA-256 `8da39c3a5380e3634dcb84449dae1bf597ce2bb36d42c4442a5e7f29bf75c26a`

- `exp/helio/base/final/degree.csv` — SHA-256 `b6344c3fba6ec6e1d7b3fe0349e9fe6d3e365a0654f17a39ca776f32bb28181c`

- `exp/helio/base/final/density.csv` — SHA-256 `93ee675307445b5340818fbb45ae0b9523967e8be8ec55f7902eea31b24467f6`

- `exp/helio/base/final/intervals.csv` — SHA-256 `b8378842232dc15c014e94376df1c69aa6d826a5c18f001ead3cab5b0371e99d`

- `exp/helio/base/final/profile.csv` — SHA-256 `2690987125771ed88cc0ff665d493a0e8c5ae2d46f61af6e8f45c107c3c81654`

- `exp/helio/base/final/results.csv` — SHA-256 `cf2d8fc5775a94b4492707fa93af2062daaaafd1054b5f3d68f8f33ddda17cb9`

- `exp/helio/base/final/sound.csv` — SHA-256 `172c6b5e55cff96b895f99a8a763ca309502eb98bb63fc0c53e4a5db89a5738a`

- `exp/helio/base/final/structure.csv` — SHA-256 `c1c626e87176b66e917e80837d38bbb4aead1fe6e61847346faa204a3952a23a`

- `exp/helio/base/separacao.pdf` — SHA-256 `d57b150c8b6561512d7d89b06cbe9226f4b8f9dab264b4cdcd83a56743c7773c`

- `exp/helio/base/separacao_latex.zip` — SHA-256 `0709d1e4fdf43907ac1861537336156b9a5af21a824a3cd852558ccef2bd1a12`

- `exp/helio/base/E1/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/helio/base/gyre/circular/dense/freqs_summary.txt` — SHA-256 `0b95eaf4474582e8d4b7ee0103147ebba66c166aeae7b086029b206d4b3375f4`

- `exp/helio/obs/days.csv` — SHA-256 `998d7cafa054a9557fc837b770700b0c05dd3f4c8f8e4c5640f8d8235fcf3e01`

- `exp/helio/obs/primary.npz` — SHA-256 `75666614bf55a5becae42617fb7aa3d19f45357ba8ba697e144f9f2d9222e4f5`

- `exp/helio/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `meta/student_project-package_26-27/Astrophysics_Laboratory_Project_Guide_2026-2027.pdf` — SHA-256 `145020e9f441ae7e0fa5588d390d7655ee7f73f20f20330d48619c54756d50f3`

- `meta/student_project-package_26-27/DataSeries/readme_data_golf.txt` — SHA-256 `058a064bbb988c9a584e9160237cb83d8d5b9267141796e914660dd0f8d9aa7d`

- `meta/student_project-package_26-27/SoundSpeed/basu_09.txt` — SHA-256 `accb9f0df84adf868b139f4a2f746e10bd02cd56290f42b60fec7e270c30cb78`

## AST-20261216T161500-11616d — Redundância de modelos nas ordens radiais 15–23

**Registo:** 2026-12-16T16:15:00+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Reduzir o conjunto principal sem perder os contrastes controlados.

**Método e parâmetros:** Média (nu23-nu15)/8 e RMS entre centros comuns. Diferença de perfis dividida por c de Basu nos 37 raios. Comparação com refinamentos existentes.

**Resultado e limitações:** D e E1 diferem 0,00465 microHz em média de separação e 0,05373 microHz RMS nos centros. D fino 135,0803 e E1 fino 135,0628. H1 e T2 diferem 0,0104% RMS nos perfis. Refinamento de E1 desloca o perfil 0,0930%, contra 0,3892% para A3. Não demonstra convergência ou equivalência das atmosferas.

**Impacto no artigo:** Proposta de três casos físicos N, GS98 com difusão (D e E1 em pares distintos), A3. Preservar controlos e separar rotação da análise radial.

**Ficheiros no momento do registo:**

- `exp/labastro/experiments/results.csv` — SHA-256 `4ac98d25b85e760c8f0f64649f8758b2a5e465bba66c4b974a9a7d76295384f9`

- `exp/labastro/experiments/convergence.csv` — SHA-256 `29d90d224faf28f2c146bb1e4a0518dbb6534c008ddbf9bd2a574814c2bad4d1`

- `exp/labastro/experiments/p_modes.csv` — SHA-256 `49b031cd339492890c1a057d52614aaf07fdabd65a8e0194d1204187e9ac4b89`

- `exp/labastro/experiments/sound_speed.csv` — SHA-256 `1e653b1ff66daddb22ac31cd95bcad3cf33ca12f42d6c5e4d3050105c8fd6e67`

- `exp/labastro/experiments/convergence/D_fine/run_20261204T165705Z_72786/freqs_summary.txt` — SHA-256 `ac1a40a536b4c669947a73f83da5d2fdf1a366c580698e5d6922f989479606d8`

- `exp/helio/base/final/centres.csv` — SHA-256 `8da39c3a5380e3634dcb84449dae1bf597ce2bb36d42c4442a5e7f29bf75c26a`

- `exp/helio/base/final/profile.csv` — SHA-256 `2690987125771ed88cc0ff665d493a0e8c5ae2d46f61af6e8f45c107c3c81654`

- `exp/helio/base/final/sound.csv` — SHA-256 `172c6b5e55cff96b895f99a8a763ca309502eb98bb63fc0c53e4a5db89a5738a`

- `exp/helio/base/final/density.csv` — SHA-256 `93ee675307445b5340818fbb45ae0b9523967e8be8ec55f7902eea31b24467f6`

- `exp/helio/base/final/results.csv` — SHA-256 `cf2d8fc5775a94b4492707fa93af2062daaaafd1054b5f3d68f8f33ddda17cb9`

- `exp/helio/base/gyre/fineE1/dense/freqs_summary.txt` — SHA-256 `bed425918007ddc76b6e6baf6694febb0dfdc578cbbef32da574403aa6937891`

## AST-20261216T162144-36b4d1 — Comparação das duas séries com 36 centros, razões e perfis de desdobramento GOLF

**Registo:** 2026-12-16T16:21:44+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Rever AST-20261216T161500-11616d. A semelhança da separação radial não estabelece equivalência dinâmica.

**Método e parâmetros:** compare_solar.py em exp/helio/comparison, saída v1. Conferência das tabelas com os catálogos GYRE, verify da base, run.py verify e check_atlas. 36 centros de graus 0–3, oito razões r02 interpoladas por PCHIP nas frequências de cada série, 300 recuperações condicionais. Perfis R e M fixados por modo nos 27 modos não radiais após retirar 1/ano. Ajuste das 18 janelas por verosimilhança exponencial, centros, alturas, fundos e larguras livres, duas inicializações, gradiente verificado. Quatro produtos, duas máscaras e larguras comuns ou independentes por par. Referência uniforme 397 nHz.

**Resultado e limitações:** RMS de r02 GOLF para N sem difusão, D, E1 e A3 de 0,003386, 0,001894, 0,001877 e 0,002644. Ambas as preferências D sobre N e E1 sobre A3 repetem-se no BiSON e nas 300 recuperações sob o modelo ajustado. Desdobramentos médios sinódicos R 581,66 e M 423,37 nHz. Em 16 condições o custo R menos M vai de 99,56 a 112,79. 397 nHz uniforme melhora ainda o custo de M. Canais e máscaras dependentes. Sem significância formal, deteção magnética ou convergência dinâmica demonstrada. Sem nova evolução ou pesquisa de modos.

**Impacto no artigo:** Manter N–D, E1–A3 e R–M nos respetivos pares. H1/T2 e malhas como controlos. A experiência de rotação do núcleo no atlas usa Newton, distinto de N sem difusão. Novos resultados ainda não integrados no artigo.

**Ficheiros no momento do registo:**

- `exp/helio/comparison/compare_solar.py` — SHA-256 `112c988fc84ac70121dd8b9e8a223ace6fec0d799994bf09dcc217252680c18c`

- `exp/helio/comparison/v1/recovery.csv` — SHA-256 `7db183abb9cceb00b209a6c202b131302d08566ef4aa025a16031edbe585d847`

- `exp/helio/comparison/v1/rotation.csv` — SHA-256 `ecd1500057ae51c31a7043eac8bf4b8d1bd57de179ec5f5409e1bb2785a1a5a8`

- `exp/helio/comparison/v1/seismic.csv` — SHA-256 `3422cd6350165a91d8f2dec142030bed4eb469c45e16302dd451af58161a0614`

- `exp/helio/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/helio/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/helio/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/helio/obs/primary.npz` — SHA-256 `75666614bf55a5becae42617fb7aa3d19f45357ba8ba697e144f9f2d9222e4f5`

- `exp/helio/base/gyre/E1/dense/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/helio/base/gyre/A3/dense/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/helio/base/gyre/H1/dense/freqs_summary.txt` — SHA-256 `e7bf838aa5f02eb4cd5fded388eb818a84bc27868fdd8e8927dc540424662c47`

- `exp/helio/base/gyre/T2/dense/freqs_summary.txt` — SHA-256 `f0629709f35d9a7bfd9c84cf2d6162112600147869d32c74c103cbb7a943d613`

- `exp/helio/base/gyre/fineE1/dense/freqs_summary.txt` — SHA-256 `bed425918007ddc76b6e6baf6694febb0dfdc578cbbef32da574403aa6937891`

- `exp/helio/base/gyre/circular/dense/freqs_summary.txt` — SHA-256 `0b95eaf4474582e8d4b7ee0103147ebba66c166aeae7b086029b206d4b3375f4`

- `exp/helio/base/final/structure.csv` — SHA-256 `c1c626e87176b66e917e80837d38bbb4aead1fe6e61847346faa204a3952a23a`

- `exp/helio/base/final/results.csv` — SHA-256 `cf2d8fc5775a94b4492707fa93af2062daaaafd1054b5f3d68f8f33ddda17cb9`

- `exp/helio/base/final/sound.csv` — SHA-256 `172c6b5e55cff96b895f99a8a763ca309502eb98bb63fc0c53e4a5db89a5738a`

- `exp/helio/atlas/rotation.csv` — SHA-256 `5640da19c5ae741b7aa0e5d819fc371c350664e97f953859b31806787888c104`

- `exp/helio/atlas/final/sensitivity.csv` — SHA-256 `d0cf8be8ff287787bead006541de305a778a36263822f1f6810411179bdd71e9`

- `exp/labastro/experiments/results.csv` — SHA-256 `4ac98d25b85e760c8f0f64649f8758b2a5e465bba66c4b974a9a7d76295384f9`

- `exp/labastro/experiments/p_modes.csv` — SHA-256 `49b031cd339492890c1a057d52614aaf07fdabd65a8e0194d1204187e9ac4b89`

- `exp/labastro/experiments/convergence/D_fine/run_20261204T165705Z_72786/freqs_summary.txt` — SHA-256 `ac1a40a536b4c669947a73f83da5d2fdf1a366c580698e5d6922f989479606d8`

- `exp/labastro/experiments/models/01_no_diffusion/run_20261204T163838Z_72786/freqs_summary.txt` — SHA-256 `9c6bfc58f2d7264de816f2b6239f162a9e2e5d5b2bfd1fb411ec52db3edf10fd`

- `exp/labastro/experiments/models/01_no_diffusion/run_20261204T165736Z_85002/freqs_summary.txt` — SHA-256 `ac101a2a273f8993ee44a6442ec2ba5e26c8fea51275144ffdf57824f8e7f50d`

- `exp/labastro/experiments/models/02_diffusion/run_20261204T164908Z_72786/freqs_summary.txt` — SHA-256 `9ae4cbf5ced41ff663a410e2de5044d811099b6ca0257d1561488e29574f55de`

- `exp/labastro/experiments/models/03_rotation/run_20261204T164908Z_72786/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/labastro/experiments/models/04_magnetic/run_20261204T164908Z_72786/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `meta/baseres/sun/dados/GOLF_Lazrek1997.csv` — SHA-256 `3315a84fa8e1eea2cb831f3446a38d073b05dbc0405b753cfc03d17f53d1522d`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

## AST-20261216T163425-fa59b1 — Pequenas separações, razões comuns e transferência a 27 modos reservados

**Registo:** 2026-12-16T16:34:25+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Comparar E1 e A3 sem transferir resultados de Newton. Verificar se a correção generaliza para além dos radiais.

**Método e parâmetros:** diagnostics.py, n=15–23 para nove pares 02 e 13, n=16–22 para três razões PCHIP à frequência observada. Ajuste linear não ponderado de (a/x + b x³)/E_norm com x=nu/3000 em dipolos BiSON 12–25 e 14–23, teste nos graus GOLF 0,2,3. Testes internos com as oito razões anteriores e nove radiais. Segunda saída preserva a primeira e acrescenta a banda curta. Repetição idêntica.

**Resultado e limitações:** RMS 27 em microHz E1 2,735 para 0,212 e A3 2,066 para 0,662. Banda curta 0,215 e 0,601. E1 menor RMS nas três razões para ambos os instrumentos. Análise retrospetiva, sem covariância completa nem recalcular MESA/GYRE.

**Impacto no artigo:** Apresentar a inversão da preferência nos mesmos modos. Uma correção empírica pode absorver erros interiores. Não juntar estatísticas das mesmas frequências como independentes.

**Ficheiros no momento do registo:**

- `exp/helio/comparison/diagnostics.py` — SHA-256 `3351d715a5aa05bb3ccb7095aa57251de906e4c9c1c5f1b9372e475d59c119f6`

- `exp/helio/comparison/diagnostics.csv` — SHA-256 `8821612d064151d3950c417951f2f084b198877b00d6d69a8b5f5df03451a215`

- `exp/helio/comparison/diagnostics_bands.csv` — SHA-256 `ad7b841f72377a336920169538be33882b5b672d83e4a87560b2c10c019cb6ea`

- `exp/helio/comparison/v1/seismic.csv` — SHA-256 `3422cd6350165a91d8f2dec142030bed4eb469c45e16302dd451af58161a0614`

- `exp/helio/obs/catalog.csv` — SHA-256 `cdab824a89c7d6753ae27b0bb45726799d5511113b58fbb6f04cb19e2cebde93`

- `exp/helio/base/final/results.csv` — SHA-256 `cf2d8fc5775a94b4492707fa93af2062daaaafd1054b5f3d68f8f33ddda17cb9`

- `exp/helio/base/gyre/E1/dense/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/helio/base/gyre/A3/dense/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/helio/base/gyre/H1/dense/freqs_summary.txt` — SHA-256 `e7bf838aa5f02eb4cd5fded388eb818a84bc27868fdd8e8927dc540424662c47`

- `exp/helio/base/gyre/T2/dense/freqs_summary.txt` — SHA-256 `f0629709f35d9a7bfd9c84cf2d6162112600147869d32c74c103cbb7a943d613`

- `exp/helio/base/gyre/fineE1/dense/freqs_summary.txt` — SHA-256 `bed425918007ddc76b6e6baf6694febb0dfdc578cbbef32da574403aa6937891`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

## AST-20261216T163425-fd4981 — Proposta de seleção de hipóteses para o artigo de Astrolab

**Registo:** 2026-12-16T16:34:25+00:00 · **Tipo:** method · **Estado:** planned

**Motivo:** Separar os testes do guião, as extensões físicas e as experiências exploratórias.

**Método e parâmetros:** Revisão de Capelo §§1.1 e 2–3, Aerts §§3.4 e 3.8, 25 ensaios do atlas, calibrações e resultados posteriores. Inventário de 39 questões e controlos. Verificação de numeração e ligações.

**Resultado e limitações:** Inventário produzido. Proposta de E1/A3 e R/M em pares distintos. Controlos N/D, atmosferas e perturbações separados. Sem alteração do artigo nem execução das propostas de refinamento.

**Impacto no artigo:** Escolher pela estrutura, testar nos picos e distinguir o diagnóstico de transporte do de composição. N sem difusão é distinto de Newton no atlas.

**Ficheiros no momento do registo:**

- `meta/HIPOTESES_ASTROLAB.md` — SHA-256 `96f5ff2224b4bc380abb149a66d8d3f656c8b4ab0ca7ee523d2ffbb40161f102`

- `meta/student_project-package_26-27/Astrophysics_Laboratory_Project_Guide_2026-2027.pdf` — SHA-256 `145020e9f441ae7e0fa5588d390d7655ee7f73f20f20330d48619c54756d50f3`

- `meta/Asteroseismology_Aerts et al..pdf` — SHA-256 `64ee1ac7bdab61cd6f0de2dcb10a5c5801128cf12dca498ad9932ec7b3300b08`

- `meta/report/criterios.txt` — SHA-256 `61fd73ba73c21752ac2c8f9a26228807089663fd3924692f58981f8444a8e74e`

- `meta/report/ensaios.txt` — SHA-256 `32816d10ee9c226810985b1c2724840c3f23388d5ff24d21c900b34197c12975`

- `meta/TODO.md` — SHA-256 `be4636f635d44877d52e863caf6d403ba234a1d6f3ae89ef4a949f716f203ffd`

- `exp/labastro/test_results.csv` — SHA-256 `ffded80f4f5e6f5aab5c2411dd50837217af58bfd62e3cf82149b865d74b1f49`

- `exp/labastro/experiments/discussion.md` — SHA-256 `dbbecde926772872f65459760bf0ca93f79841813e64cebc39d846dc20458d06`

- `exp/labastro/experiments/results.csv` — SHA-256 `4ac98d25b85e760c8f0f64649f8758b2a5e465bba66c4b974a9a7d76295384f9`

- `exp/labastro/experiments/convergence.csv` — SHA-256 `29d90d224faf28f2c146bb1e4a0518dbb6534c008ddbf9bd2a574814c2bad4d1`

- `exp/helio/comparison/diagnostics_bands.csv` — SHA-256 `ad7b841f72377a336920169538be33882b5b672d83e4a87560b2c10c019cb6ea`

- `exp/helio/comparison/v1/recovery.csv` — SHA-256 `7db183abb9cceb00b209a6c202b131302d08566ef4aa025a16031edbe585d847`

- `exp/helio/comparison/v1/rotation.csv` — SHA-256 `ecd1500057ae51c31a7043eac8bf4b8d1bd57de179ec5f5409e1bb2785a1a5a8`

- `exp/helio/comparison/v1/seismic.csv` — SHA-256 `3422cd6350165a91d8f2dec142030bed4eb469c45e16302dd451af58161a0614`

- `exp/helio/obs/fits.csv` — SHA-256 `77147cc5ba61705d9fbed973348d10301d7c3d0ed79143db9b65076eb94514d4`

- `exp/helio/obs/audit.csv` — SHA-256 `6cb85c9cebbb637b00007092e6080243ef839a379066ec21470823b0d5c974de`

- `exp/helio/base/protocol.md` — SHA-256 `ba1ae144783bcfa6f01f38424211431bc32f1be6aa7a651a52a75c769688e044`

- `exp/helio/base/estimators.csv` — SHA-256 `34b2bedf596d0c45cb5c022c68f94351b8a94ad4c78dbd27487818a1c21bdc6d`

- `exp/helio/base/circular.csv` — SHA-256 `59ca74ff6fce78ba8d542abcfdc6536bbb8cb3355350f3545f389735d4571cd2`

- `exp/helio/base/local.csv` — SHA-256 `da103b910657a47c1297b95818dc9d24a532db0f0fc27b5c4ae5839a7a735a77`

- `exp/helio/base/final/results.csv` — SHA-256 `cf2d8fc5775a94b4492707fa93af2062daaaafd1054b5f3d68f8f33ddda17cb9`

- `exp/helio/base/final/degree.csv` — SHA-256 `b6344c3fba6ec6e1d7b3fe0349e9fe6d3e365a0654f17a39ca776f32bb28181c`

- `exp/helio/base/final/sound.csv` — SHA-256 `172c6b5e55cff96b895f99a8a763ca309502eb98bb63fc0c53e4a5db89a5738a`

- `exp/helio/base/final/structure.csv` — SHA-256 `c1c626e87176b66e917e80837d38bbb4aead1fe6e61847346faa204a3952a23a`

- `exp/helio/atlas/rotation.csv` — SHA-256 `5640da19c5ae741b7aa0e5d819fc371c350664e97f953859b31806787888c104`

- `exp/helio/atlas/final/sensitivity.csv` — SHA-256 `d0cf8be8ff287787bead006541de305a778a36263822f1f6810411179bdd71e9`

- `exp/helio/atlas/final/flux.csv` — SHA-256 `b083f5b430ca9dcd98fefe50c00b3f7758c170a9b63955ba87c52c205c16d1e9`

- `exp/helio/atlas/final/gravity.csv` — SHA-256 `383a478b5fcd18aebcf4933cdb3f434a28b01d4d9ff5207f62dfeae856e9a8f8`

- `exp/helio/echoes/results/predict.csv` — SHA-256 `63270fd8692df24533fb8568641d8501d25f5d881dadf86c90c4a0771d81ec0d`

- `exp/helio/echoes/results/parity.csv` — SHA-256 `f0ece7a704017a34d0083291c6fc1e57c9af9a0e06e26d6d824362eb16fdb46e`

## AST-20261216T222131-1f5be0 — Astrolab · check-build

**Registo:** 2026-12-16T22:21:31+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** check-build em exp/runs/check-build-9lj23ptw

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

- `exp/analysis/article_figures.py` — SHA-256 `b3b2d5fc7912c271ad43e46aa14e6a78c2207aed367e741850b83876bdfb42c3`

- `exp/analysis/compare_solar.py` — SHA-256 `65d577b0f11d7c593646016e811d42c12c01f95c9849f2674acc16ea9a075019`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/diagnostics.py` — SHA-256 `64718912c838cf501323f9365430ae768136085ed5bdf24240f50ba5e9512167`

- `exp/analysis/observations.py` — SHA-256 `4f6260f07d0118a4e2d7aa0323cd75cfed786234da25756416dc53049226fa9e`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/study.py` — SHA-256 `0ce0a58fc969386be1977104779ce3eba42d8bce004f4072930e1cdcb80d611e`

- `exp/runs/check-build-9lj23ptw/rotation/build.log` — SHA-256 `f45bc0ecb26fad46cd2df952c5432eabc9b7bc1c35579babfed22baa8b61d98a`

- `exp/runs/check-build-9lj23ptw/structure/build.log` — SHA-256 `f45bc0ecb26fad46cd2df952c5432eabc9b7bc1c35579babfed22baa8b61d98a`

## AST-20261216T222230-8e3c77 — Astrolab · analyse

**Registo:** 2026-12-16T22:22:30+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** analyse em exp/runs/analyse-s14l51hw

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `08f31f8655e8734e4ebc889d1c0a003b737c9ccf84fa118e65ddfd0db6ef1f48`

- `exp/analysis/article_figures.py` — SHA-256 `b5f406f9272bd66b12411fbc97ed55acea3bb20250364b9144ddc1ece3460d45`

- `exp/analysis/compare_solar.py` — SHA-256 `65d577b0f11d7c593646016e811d42c12c01f95c9849f2674acc16ea9a075019`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/diagnostics.py` — SHA-256 `64718912c838cf501323f9365430ae768136085ed5bdf24240f50ba5e9512167`

- `exp/analysis/observations.py` — SHA-256 `4f6260f07d0118a4e2d7aa0323cd75cfed786234da25756416dc53049226fa9e`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/study.py` — SHA-256 `0ce0a58fc969386be1977104779ce3eba42d8bce004f4072930e1cdcb80d611e`

- `exp/runs/analyse-s14l51hw/diagnostics_bands.csv` — SHA-256 `ad7b841f72377a336920169538be33882b5b672d83e4a87560b2c10c019cb6ea`

- `exp/runs/analyse-s14l51hw/article_fit.csv` — SHA-256 `cf34be53561dd4bc204d51563217c0e23d513482dbdefcb776704989fe4876f5`

- `exp/runs/analyse-s14l51hw/models.csv` — SHA-256 `3a93621212ca3ab55bebe3e7cbc802f676f9cdc8991aac69dd5cbf5662956f44`

- `exp/runs/analyse-s14l51hw/comparison/seismic.csv` — SHA-256 `3422cd6350165a91d8f2dec142030bed4eb469c45e16302dd451af58161a0614`

- `exp/runs/analyse-s14l51hw/comparison/recovery.csv` — SHA-256 `7db183abb9cceb00b209a6c202b131302d08566ef4aa025a16031edbe585d847`

- `exp/runs/analyse-s14l51hw/comparison/rotation.csv` — SHA-256 `ecd1500057ae51c31a7043eac8bf4b8d1bd57de179ec5f5409e1bb2785a1a5a8`

## AST-20261216T222241-a1c149 — Astrolab · figures

**Registo:** 2026-12-16T22:22:41+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** figures em exp/runs/figures-kyn_km0x

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `08f31f8655e8734e4ebc889d1c0a003b737c9ccf84fa118e65ddfd0db6ef1f48`

- `exp/analysis/article_figures.py` — SHA-256 `b5f406f9272bd66b12411fbc97ed55acea3bb20250364b9144ddc1ece3460d45`

- `exp/analysis/compare_solar.py` — SHA-256 `65d577b0f11d7c593646016e811d42c12c01f95c9849f2674acc16ea9a075019`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/diagnostics.py` — SHA-256 `64718912c838cf501323f9365430ae768136085ed5bdf24240f50ba5e9512167`

- `exp/analysis/observations.py` — SHA-256 `4f6260f07d0118a4e2d7aa0323cd75cfed786234da25756416dc53049226fa9e`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/study.py` — SHA-256 `0ce0a58fc969386be1977104779ce3eba42d8bce004f4072930e1cdcb80d611e`

- `exp/runs/figures-kyn_km0x/modos.tex` — SHA-256 `b3f63928c194d125590a092f7d9c677565fe1d1b06d5bf45f0a8a4c10ab47351`

- `exp/runs/figures-kyn_km0x/figuras/echelle.pdf` — SHA-256 `c50541750a60ffd2d57a5f94e6d0a78ccdfd580a2c2a6f4728ba7a99013060c5`

- `exp/runs/figures-kyn_km0x/figuras/controlo.pdf` — SHA-256 `c4db4f76815aa10e1e754e2f67deb94c691bb03e0f4f2b7d44e987d5a66b6af1`

- `exp/runs/figures-kyn_km0x/figuras/superficie.pdf` — SHA-256 `4a1563eae456e940b2f9fad3d5798821c4c6d81ca930410cf6ba037bdf5325a6`

- `exp/runs/figures-kyn_km0x/figuras/rotacao.pdf` — SHA-256 `e63e807266be80df57118d6dc0480d3e541d2085b6549c934e9ddd290042a3d9`

- `exp/runs/figures-kyn_km0x/figuras/estrutura.pdf` — SHA-256 `310dbe49c0315359075752330bf0cf893259c92bf5d2568f5bbbd16902f710f7`

- `exp/runs/figures-kyn_km0x/figuras/ajuste.pdf` — SHA-256 `d8e8e9dbea62a9507cfa0040e5cca8ba82316c05e1cb76504a92447d69a32543`

- `exp/runs/figures-kyn_km0x/figuras/golf.pdf` — SHA-256 `3c55a405d9ee83c0a03598af7fd7c4c0ac7e1cf5f6166d0865f2d4f0d95a655b`

## AST-20261216T222242-083b1d — Astrolab · gyre

**Registo:** 2026-12-16T22:22:42+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** gyre em exp/runs/gyre-2f2n1a4n

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `08f31f8655e8734e4ebc889d1c0a003b737c9ccf84fa118e65ddfd0db6ef1f48`

- `exp/analysis/article_figures.py` — SHA-256 `b5f406f9272bd66b12411fbc97ed55acea3bb20250364b9144ddc1ece3460d45`

- `exp/analysis/compare_solar.py` — SHA-256 `65d577b0f11d7c593646016e811d42c12c01f95c9849f2674acc16ea9a075019`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/diagnostics.py` — SHA-256 `64718912c838cf501323f9365430ae768136085ed5bdf24240f50ba5e9512167`

- `exp/analysis/observations.py` — SHA-256 `4f6260f07d0118a4e2d7aa0323cd75cfed786234da25756416dc53049226fa9e`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/study.py` — SHA-256 `0ce0a58fc969386be1977104779ce3eba42d8bce004f4072930e1cdcb80d611e`

- `exp/runs/gyre-2f2n1a4n/M1/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/runs/gyre-2f2n1a4n/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/runs/gyre-2f2n1a4n/M1/gyre.log` — SHA-256 `c306c0c0a44f94966271b8d1ac30ab9b8cfb78c0d06282defce45ccbfdedcc13`

- `exp/runs/gyre-2f2n1a4n/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/gyre-2f2n1a4n/M2/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/runs/gyre-2f2n1a4n/M2/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/runs/gyre-2f2n1a4n/M2/gyre.log` — SHA-256 `90ff41b881ed6201ee99f04cb9a1eb04aebee2066c2791ba7b26d1d218de5090`

- `exp/runs/gyre-2f2n1a4n/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/gyre-2f2n1a4n/M3/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

- `exp/runs/gyre-2f2n1a4n/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/gyre-2f2n1a4n/M3/gyre.log` — SHA-256 `dee3b91bcba7440f59bddc2815623484eb457fd408ff6c496e1770eea5deacd5`

- `exp/runs/gyre-2f2n1a4n/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/gyre-2f2n1a4n/M4/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

- `exp/runs/gyre-2f2n1a4n/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/runs/gyre-2f2n1a4n/M4/gyre.log` — SHA-256 `d1be3907985666ef51d7f49de93d00c246be0ad1453c1efb82efb0d3b4f79db6`

- `exp/runs/gyre-2f2n1a4n/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

## AST-20261216T222404-f96f9a — Astrolab · figures

**Registo:** 2026-12-16T22:24:04+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** figures em exp/runs/figures-mihbqp84

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `08f31f8655e8734e4ebc889d1c0a003b737c9ccf84fa118e65ddfd0db6ef1f48`

- `exp/analysis/article_figures.py` — SHA-256 `36b46b61b07319a4d4b1eddaae8ed26002c3f910bd9bc7743a58a074211facf9`

- `exp/analysis/compare_solar.py` — SHA-256 `65d577b0f11d7c593646016e811d42c12c01f95c9849f2674acc16ea9a075019`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/diagnostics.py` — SHA-256 `64718912c838cf501323f9365430ae768136085ed5bdf24240f50ba5e9512167`

- `exp/analysis/observations.py` — SHA-256 `4f6260f07d0118a4e2d7aa0323cd75cfed786234da25756416dc53049226fa9e`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/study.py` — SHA-256 `0ce0a58fc969386be1977104779ce3eba42d8bce004f4072930e1cdcb80d611e`

- `exp/runs/figures-mihbqp84/modos.tex` — SHA-256 `b3f63928c194d125590a092f7d9c677565fe1d1b06d5bf45f0a8a4c10ab47351`

- `exp/runs/figures-mihbqp84/figuras/echelle.pdf` — SHA-256 `c50541750a60ffd2d57a5f94e6d0a78ccdfd580a2c2a6f4728ba7a99013060c5`

- `exp/runs/figures-mihbqp84/figuras/controlo.pdf` — SHA-256 `c58e6946fbed7f26a4818cf49ccc51e0215e1fec2c97f0b804c05cc96b4e280f`

- `exp/runs/figures-mihbqp84/figuras/superficie.pdf` — SHA-256 `4a1563eae456e940b2f9fad3d5798821c4c6d81ca930410cf6ba037bdf5325a6`

- `exp/runs/figures-mihbqp84/figuras/rotacao.pdf` — SHA-256 `e63e807266be80df57118d6dc0480d3e541d2085b6549c934e9ddd290042a3d9`

- `exp/runs/figures-mihbqp84/figuras/estrutura.pdf` — SHA-256 `310dbe49c0315359075752330bf0cf893259c92bf5d2568f5bbbd16902f710f7`

- `exp/runs/figures-mihbqp84/figuras/ajuste.pdf` — SHA-256 `d8e8e9dbea62a9507cfa0040e5cca8ba82316c05e1cb76504a92447d69a32543`

- `exp/runs/figures-mihbqp84/figuras/golf.pdf` — SHA-256 `3c55a405d9ee83c0a03598af7fd7c4c0ac7e1cf5f6166d0865f2d4f0d95a655b`

## AST-20261216T222524-9b9ee0 — Astrolab · figures

**Registo:** 2026-12-16T22:25:24+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** figures em exp/runs/figures-8aa5z6t0

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `08f31f8655e8734e4ebc889d1c0a003b737c9ccf84fa118e65ddfd0db6ef1f48`

- `exp/analysis/article_figures.py` — SHA-256 `ebfe3a94bc474460d256251b275b2624d3bdb97be1c1f2d353501951aabaf8bd`

- `exp/analysis/compare_solar.py` — SHA-256 `65d577b0f11d7c593646016e811d42c12c01f95c9849f2674acc16ea9a075019`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/diagnostics.py` — SHA-256 `64718912c838cf501323f9365430ae768136085ed5bdf24240f50ba5e9512167`

- `exp/analysis/observations.py` — SHA-256 `4f6260f07d0118a4e2d7aa0323cd75cfed786234da25756416dc53049226fa9e`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/study.py` — SHA-256 `0ce0a58fc969386be1977104779ce3eba42d8bce004f4072930e1cdcb80d611e`

- `exp/runs/figures-8aa5z6t0/modos.tex` — SHA-256 `b3f63928c194d125590a092f7d9c677565fe1d1b06d5bf45f0a8a4c10ab47351`

- `exp/runs/figures-8aa5z6t0/figuras/echelle.pdf` — SHA-256 `c50541750a60ffd2d57a5f94e6d0a78ccdfd580a2c2a6f4728ba7a99013060c5`

- `exp/runs/figures-8aa5z6t0/figuras/controlo.pdf` — SHA-256 `c58e6946fbed7f26a4818cf49ccc51e0215e1fec2c97f0b804c05cc96b4e280f`

- `exp/runs/figures-8aa5z6t0/figuras/evolucao.pdf` — SHA-256 `fccb87e44de4e1b19472195ae22e97acf31d676bc94493368e35316d09ff270e`

- `exp/runs/figures-8aa5z6t0/figuras/superficie.pdf` — SHA-256 `4a1563eae456e940b2f9fad3d5798821c4c6d81ca930410cf6ba037bdf5325a6`

- `exp/runs/figures-8aa5z6t0/figuras/rotacao.pdf` — SHA-256 `e63e807266be80df57118d6dc0480d3e541d2085b6549c934e9ddd290042a3d9`

- `exp/runs/figures-8aa5z6t0/figuras/estrutura.pdf` — SHA-256 `310dbe49c0315359075752330bf0cf893259c92bf5d2568f5bbbd16902f710f7`

- `exp/runs/figures-8aa5z6t0/figuras/ajuste.pdf` — SHA-256 `d8e8e9dbea62a9507cfa0040e5cca8ba82316c05e1cb76504a92447d69a32543`

- `exp/runs/figures-8aa5z6t0/figuras/golf.pdf` — SHA-256 `3c55a405d9ee83c0a03598af7fd7c4c0ac7e1cf5f6166d0865f2d4f0d95a655b`

## AST-20261216T222651-780133 — Astrolab · analyse

**Registo:** 2026-12-16T22:26:51+00:00 · **Tipo:** execution · **Estado:** failed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** analyse em exp/runs/analyse-kj0uhnbq

**Resultado e limitações:** Execução incompleta. Consultar a saída antes de interpretar.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `5817a727dcff4490214d75b71a2790c1d08bfc0573a7195a71c0a5d6529e18d5`

- `exp/analysis/article_figures.py` — SHA-256 `b5014150158801615f96b67a1ed7a9cf5732a936788b791601443e9459a973df`

- `exp/analysis/compare_solar.py` — SHA-256 `65d577b0f11d7c593646016e811d42c12c01f95c9849f2674acc16ea9a075019`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/diagnostics.py` — SHA-256 `64718912c838cf501323f9365430ae768136085ed5bdf24240f50ba5e9512167`

- `exp/analysis/observations.py` — SHA-256 `4f6260f07d0118a4e2d7aa0323cd75cfed786234da25756416dc53049226fa9e`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/acoustic.py` — SHA-256 `8ab270d539c797d1652cb8db8cabf1c0aaeb32a965e2827e77319ff817e088ae`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/study.py` — SHA-256 `3f25d3eba215fa824290d2d71999592b5e95a3c433a1549e037959b25c051aaa`

- `exp/runs/analyse-kj0uhnbq/diagnostics_bands.csv` — SHA-256 `ad7b841f72377a336920169538be33882b5b672d83e4a87560b2c10c019cb6ea`

- `exp/runs/analyse-kj0uhnbq/models.csv` — SHA-256 `3a93621212ca3ab55bebe3e7cbc802f676f9cdc8991aac69dd5cbf5662956f44`

- `exp/runs/analyse-kj0uhnbq/acoustic/intervals.csv` — SHA-256 `b8378842232dc15c014e94376df1c69aa6d826a5c18f001ead3cab5b0371e99d`

- `exp/runs/analyse-kj0uhnbq/acoustic/centres.csv` — SHA-256 `8da39c3a5380e3634dcb84449dae1bf597ce2bb36d42c4442a5e7f29bf75c26a`

- `exp/runs/analyse-kj0uhnbq/acoustic/profile.csv` — SHA-256 `922fbbc49e49224c889aac2b1c21bbf224dfa26c9d499e8921aac4de1d951925`

- `exp/runs/analyse-kj0uhnbq/acoustic/results.csv` — SHA-256 `cf2d8fc5775a94b4492707fa93af2062daaaafd1054b5f3d68f8f33ddda17cb9`

- `exp/runs/analyse-kj0uhnbq/comparison/seismic.csv` — SHA-256 `3422cd6350165a91d8f2dec142030bed4eb469c45e16302dd451af58161a0614`

- `exp/runs/analyse-kj0uhnbq/comparison/recovery.csv` — SHA-256 `7db183abb9cceb00b209a6c202b131302d08566ef4aa025a16031edbe585d847`

- `exp/runs/analyse-kj0uhnbq/comparison/rotation.csv` — SHA-256 `ecd1500057ae51c31a7043eac8bf4b8d1bd57de179ec5f5409e1bb2785a1a5a8`

## AST-20261216T222720-80cfea — Astrolab · analyse

**Registo:** 2026-12-16T22:27:20+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** analyse em exp/runs/analyse-t9j11nfy

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `5817a727dcff4490214d75b71a2790c1d08bfc0573a7195a71c0a5d6529e18d5`

- `exp/analysis/article_figures.py` — SHA-256 `b5014150158801615f96b67a1ed7a9cf5732a936788b791601443e9459a973df`

- `exp/analysis/compare_solar.py` — SHA-256 `65d577b0f11d7c593646016e811d42c12c01f95c9849f2674acc16ea9a075019`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/diagnostics.py` — SHA-256 `64718912c838cf501323f9365430ae768136085ed5bdf24240f50ba5e9512167`

- `exp/analysis/observations.py` — SHA-256 `59a0ea3dcd5ca9455df6979f42858c24de4452ab06414e60909e423b324cda5d`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/acoustic.py` — SHA-256 `8ab270d539c797d1652cb8db8cabf1c0aaeb32a965e2827e77319ff817e088ae`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/study.py` — SHA-256 `54e5068ece14971e502cac08655479ee820578e703bfb38d8d23bffc63c5500f`

- `exp/runs/analyse-t9j11nfy/centres.csv` — SHA-256 `e389f6892dc02f09a279be85a7025e54cfc60a4ed01742359346b4619583e7fd`

- `exp/runs/analyse-t9j11nfy/diagnostics_bands.csv` — SHA-256 `ad7b841f72377a336920169538be33882b5b672d83e4a87560b2c10c019cb6ea`

- `exp/runs/analyse-t9j11nfy/article_fit.csv` — SHA-256 `cf34be53561dd4bc204d51563217c0e23d513482dbdefcb776704989fe4876f5`

- `exp/runs/analyse-t9j11nfy/estimators.csv` — SHA-256 `34b2bedf596d0c45cb5c022c68f94351b8a94ad4c78dbd27487818a1c21bdc6d`

- `exp/runs/analyse-t9j11nfy/models.csv` — SHA-256 `3a93621212ca3ab55bebe3e7cbc802f676f9cdc8991aac69dd5cbf5662956f44`

- `exp/runs/analyse-t9j11nfy/acoustic/intervals.csv` — SHA-256 `b8378842232dc15c014e94376df1c69aa6d826a5c18f001ead3cab5b0371e99d`

- `exp/runs/analyse-t9j11nfy/acoustic/centres.csv` — SHA-256 `8da39c3a5380e3634dcb84449dae1bf597ce2bb36d42c4442a5e7f29bf75c26a`

- `exp/runs/analyse-t9j11nfy/acoustic/profile.csv` — SHA-256 `922fbbc49e49224c889aac2b1c21bbf224dfa26c9d499e8921aac4de1d951925`

- `exp/runs/analyse-t9j11nfy/acoustic/results.csv` — SHA-256 `cf2d8fc5775a94b4492707fa93af2062daaaafd1054b5f3d68f8f33ddda17cb9`

- `exp/runs/analyse-t9j11nfy/comparison/seismic.csv` — SHA-256 `3422cd6350165a91d8f2dec142030bed4eb469c45e16302dd451af58161a0614`

- `exp/runs/analyse-t9j11nfy/comparison/recovery.csv` — SHA-256 `7db183abb9cceb00b209a6c202b131302d08566ef4aa025a16031edbe585d847`

- `exp/runs/analyse-t9j11nfy/comparison/rotation.csv` — SHA-256 `ecd1500057ae51c31a7043eac8bf4b8d1bd57de179ec5f5409e1bb2785a1a5a8`

## AST-20261216T222730-60a458 — Astrolab · analyse

**Registo:** 2026-12-16T22:27:30+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** analyse em exp/runs/analyse-kkcb_78x

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `5817a727dcff4490214d75b71a2790c1d08bfc0573a7195a71c0a5d6529e18d5`

- `exp/analysis/article_figures.py` — SHA-256 `b5014150158801615f96b67a1ed7a9cf5732a936788b791601443e9459a973df`

- `exp/analysis/compare_solar.py` — SHA-256 `65d577b0f11d7c593646016e811d42c12c01f95c9849f2674acc16ea9a075019`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/diagnostics.py` — SHA-256 `64718912c838cf501323f9365430ae768136085ed5bdf24240f50ba5e9512167`

- `exp/analysis/observations.py` — SHA-256 `59a0ea3dcd5ca9455df6979f42858c24de4452ab06414e60909e423b324cda5d`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/acoustic.py` — SHA-256 `8ab270d539c797d1652cb8db8cabf1c0aaeb32a965e2827e77319ff817e088ae`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/study.py` — SHA-256 `54e5068ece14971e502cac08655479ee820578e703bfb38d8d23bffc63c5500f`

- `exp/runs/analyse-kkcb_78x/centres.csv` — SHA-256 `e389f6892dc02f09a279be85a7025e54cfc60a4ed01742359346b4619583e7fd`

- `exp/runs/analyse-kkcb_78x/diagnostics_bands.csv` — SHA-256 `ad7b841f72377a336920169538be33882b5b672d83e4a87560b2c10c019cb6ea`

- `exp/runs/analyse-kkcb_78x/article_fit.csv` — SHA-256 `cf34be53561dd4bc204d51563217c0e23d513482dbdefcb776704989fe4876f5`

- `exp/runs/analyse-kkcb_78x/estimators.csv` — SHA-256 `34b2bedf596d0c45cb5c022c68f94351b8a94ad4c78dbd27487818a1c21bdc6d`

- `exp/runs/analyse-kkcb_78x/models.csv` — SHA-256 `3a93621212ca3ab55bebe3e7cbc802f676f9cdc8991aac69dd5cbf5662956f44`

- `exp/runs/analyse-kkcb_78x/acoustic/intervals.csv` — SHA-256 `b8378842232dc15c014e94376df1c69aa6d826a5c18f001ead3cab5b0371e99d`

- `exp/runs/analyse-kkcb_78x/acoustic/centres.csv` — SHA-256 `8da39c3a5380e3634dcb84449dae1bf597ce2bb36d42c4442a5e7f29bf75c26a`

- `exp/runs/analyse-kkcb_78x/acoustic/profile.csv` — SHA-256 `922fbbc49e49224c889aac2b1c21bbf224dfa26c9d499e8921aac4de1d951925`

- `exp/runs/analyse-kkcb_78x/acoustic/results.csv` — SHA-256 `cf2d8fc5775a94b4492707fa93af2062daaaafd1054b5f3d68f8f33ddda17cb9`

- `exp/runs/analyse-kkcb_78x/comparison/seismic.csv` — SHA-256 `3422cd6350165a91d8f2dec142030bed4eb469c45e16302dd451af58161a0614`

- `exp/runs/analyse-kkcb_78x/comparison/recovery.csv` — SHA-256 `7db183abb9cceb00b209a6c202b131302d08566ef4aa025a16031edbe585d847`

- `exp/runs/analyse-kkcb_78x/comparison/rotation.csv` — SHA-256 `ecd1500057ae51c31a7043eac8bf4b8d1bd57de179ec5f5409e1bb2785a1a5a8`

## AST-20261216T222814-74cc0f — Astrolab · analyse

**Registo:** 2026-12-16T22:28:14+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** analyse em exp/runs/analyse-tohqqebe

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `56e3db6fa0ce7e1696b245a04f65b0409eb3cc9ecd42a136108dd5d767dd3077`

- `exp/analysis/article_figures.py` — SHA-256 `da0a6e0e5cea8ccdc8716699a53975fbab90157b5d02f8a8d8e7331b0997a9e3`

- `exp/analysis/compare_solar.py` — SHA-256 `9e0f0ea49ef11bc71d816a852089058ca71b22541c107f79e0845cf604bad19e`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/diagnostics.py` — SHA-256 `8709796f789a6f297eec501a533dd4e73c971af3420a97a8921c012cdef56cee`

- `exp/analysis/observations.py` — SHA-256 `59a0ea3dcd5ca9455df6979f42858c24de4452ab06414e60909e423b324cda5d`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/acoustic.py` — SHA-256 `7ca12a157baa23c29d0dc0ca61c829dc3c05de7e6adffffd4b00159369970db0`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/study.py` — SHA-256 `61e429400d12b0440f736b802e9ffcfa6904179527f9cb38592415c49a0dcd43`

- `exp/runs/analyse-tohqqebe/centres.csv` — SHA-256 `e389f6892dc02f09a279be85a7025e54cfc60a4ed01742359346b4619583e7fd`

- `exp/runs/analyse-tohqqebe/diagnostics_bands.csv` — SHA-256 `6a2d1d47c74448f69914a7086722609b4c22650e7c41ae0bba69e923c7d6feaa`

- `exp/runs/analyse-tohqqebe/article_fit.csv` — SHA-256 `cf34be53561dd4bc204d51563217c0e23d513482dbdefcb776704989fe4876f5`

- `exp/runs/analyse-tohqqebe/estimators.csv` — SHA-256 `34b2bedf596d0c45cb5c022c68f94351b8a94ad4c78dbd27487818a1c21bdc6d`

- `exp/runs/analyse-tohqqebe/models.csv` — SHA-256 `3a93621212ca3ab55bebe3e7cbc802f676f9cdc8991aac69dd5cbf5662956f44`

- `exp/runs/analyse-tohqqebe/acoustic/intervals.csv` — SHA-256 `9810f9613083f6a8eebd9ec3257e54e6d60caafeb5dc6d6ef1a89ccddb857444`

- `exp/runs/analyse-tohqqebe/acoustic/centres.csv` — SHA-256 `cee7bd10239b465c378264d820c0b9297cd3c5cdd7a2ecf3992cc796c9f0b011`

- `exp/runs/analyse-tohqqebe/acoustic/profile.csv` — SHA-256 `e4eaa2e36d51dadb6f1cd025cd42487b309717b726404db70e03387ed7def322`

- `exp/runs/analyse-tohqqebe/acoustic/results.csv` — SHA-256 `d8f09f7bfabd852cd80081cc286744fba9f0ecb35e72d2261a78bd1b3ca30f2a`

- `exp/runs/analyse-tohqqebe/comparison/seismic.csv` — SHA-256 `0123592f3b9c355f75026d4caa23d9cf36f6b8e9b84cf28464a8e479fb69a166`

- `exp/runs/analyse-tohqqebe/comparison/recovery.csv` — SHA-256 `261370a45f4b93dcd624a38994bc14aba5612560e7fa967e0f39706cc46d6d82`

- `exp/runs/analyse-tohqqebe/comparison/rotation.csv` — SHA-256 `bac4bfdc79c7f252239c8ffb082661cf59b2aa40262637e8599cc3053b045e37`

## AST-20261216T222817-1e87e7 — Astrolab · figures

**Registo:** 2026-12-16T22:28:17+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** figures em exp/runs/figures-jdgig5c7

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `56e3db6fa0ce7e1696b245a04f65b0409eb3cc9ecd42a136108dd5d767dd3077`

- `exp/analysis/article_figures.py` — SHA-256 `da0a6e0e5cea8ccdc8716699a53975fbab90157b5d02f8a8d8e7331b0997a9e3`

- `exp/analysis/compare_solar.py` — SHA-256 `9e0f0ea49ef11bc71d816a852089058ca71b22541c107f79e0845cf604bad19e`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/diagnostics.py` — SHA-256 `8709796f789a6f297eec501a533dd4e73c971af3420a97a8921c012cdef56cee`

- `exp/analysis/observations.py` — SHA-256 `59a0ea3dcd5ca9455df6979f42858c24de4452ab06414e60909e423b324cda5d`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/acoustic.py` — SHA-256 `7ca12a157baa23c29d0dc0ca61c829dc3c05de7e6adffffd4b00159369970db0`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/study.py` — SHA-256 `61e429400d12b0440f736b802e9ffcfa6904179527f9cb38592415c49a0dcd43`

- `exp/runs/figures-jdgig5c7/modos.tex` — SHA-256 `b3f63928c194d125590a092f7d9c677565fe1d1b06d5bf45f0a8a4c10ab47351`

- `exp/runs/figures-jdgig5c7/figuras/echelle.pdf` — SHA-256 `c50541750a60ffd2d57a5f94e6d0a78ccdfd580a2c2a6f4728ba7a99013060c5`

- `exp/runs/figures-jdgig5c7/figuras/controlo.pdf` — SHA-256 `c58e6946fbed7f26a4818cf49ccc51e0215e1fec2c97f0b804c05cc96b4e280f`

- `exp/runs/figures-jdgig5c7/figuras/evolucao.pdf` — SHA-256 `fccb87e44de4e1b19472195ae22e97acf31d676bc94493368e35316d09ff270e`

- `exp/runs/figures-jdgig5c7/figuras/superficie.pdf` — SHA-256 `4a1563eae456e940b2f9fad3d5798821c4c6d81ca930410cf6ba037bdf5325a6`

- `exp/runs/figures-jdgig5c7/figuras/rotacao.pdf` — SHA-256 `e63e807266be80df57118d6dc0480d3e541d2085b6549c934e9ddd290042a3d9`

- `exp/runs/figures-jdgig5c7/figuras/estrutura.pdf` — SHA-256 `310dbe49c0315359075752330bf0cf893259c92bf5d2568f5bbbd16902f710f7`

- `exp/runs/figures-jdgig5c7/figuras/ajuste.pdf` — SHA-256 `d8e8e9dbea62a9507cfa0040e5cca8ba82316c05e1cb76504a92447d69a32543`

- `exp/runs/figures-jdgig5c7/figuras/golf.pdf` — SHA-256 `3c55a405d9ee83c0a03598af7fd7c4c0ac7e1cf5f6166d0865f2d4f0d95a655b`

## AST-20261216T223030-781271 — Consolidação do estudo em M1–M4 e validação independente dos caminhos

**Registo:** 2026-12-16T22:30:30+00:00 · **Tipo:** software · **Estado:** completed

**Motivo:** Eliminar ramos de trabalho e lançadores concorrentes, mantendo as configurações e os dados auditáveis.

**Método e parâmetros:** M1=E1 e M2=A3 em models. M3=R e M4=M com o mesmo precursor. Controlos, programas Fortran, análise, séries tratadas e tabelas separados. Manifesto de referência e arquivo técnico endereçado por SHA-256. Os nomes de origem ficam nos registos de calibração e na coluna source.

**Resultado e limitações:** Ambas as compilações MESA concluídas. GYRE repetiu 74, 74, 116 e 116 modos. O catálogo GOLF, as 600 simulações e as tabelas coincidem. AST-20261216T222651-780133 detetou duas saídas na raiz. Corrigido o destino de observations.py e repetida a análise em pastas novas. Sem nova evolução completa MESA nem repetição de Broyden. Eliminados os produtos temporários das verificações após comparação.

**Impacto no artigo:** A reprodução usa os mesmos perfis e espectros do artigo. As duas séries não constituem uma sequência de incrementos físicos.

**Ficheiros no momento do registo:**

- `exp/astrolab` — SHA-256 `94551a5e5ed032cf1622b6be6cebd0f45c9f4340f69458e66043516a7e82d272`

- `exp/mesa-env.sh` — SHA-256 `25fcda52276f9b4969536c2d8c39b3823576056f88b35771c91c2eda4148026e`

- `exp/README.md` — SHA-256 `0fdb9ad2cbfa8fa5b02920ad2b05d1f558cac68737d111ef72f93b7c9a04768d`

- `exp/scripts/setup-mesa.sh` — SHA-256 `2a94b583c15056caafe339b52df2c5dc7989d268b8be7738a17dcfc7fe8ae1c2`

- `exp/analysis/acoustic.py` — SHA-256 `7ca12a157baa23c29d0dc0ca61c829dc3c05de7e6adffffd4b00159369970db0`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/article_figures.py` — SHA-256 `da0a6e0e5cea8ccdc8716699a53975fbab90157b5d02f8a8d8e7331b0997a9e3`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/compare_solar.py` — SHA-256 `9e0f0ea49ef11bc71d816a852089058ca71b22541c107f79e0845cf604bad19e`

- `exp/analysis/diagnostics.py` — SHA-256 `8709796f789a6f297eec501a533dd4e73c971af3420a97a8921c012cdef56cee`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/observations.py` — SHA-256 `59a0ea3dcd5ca9455df6979f42858c24de4452ab06414e60909e423b324cda5d`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/study.py` — SHA-256 `b8e01110d0f6d8582155d2a8c847a37bd70b3f69432dac9b3eef0768a9eff05c`

- `exp/engine/rotation/src/run.f90` — SHA-256 `d8b483c547cc56c5017fc60c10341c02e4ffa9b4942dc88175fb5968d2a2fe45`

- `exp/engine/rotation/src/run_star_extras.f90` — SHA-256 `21928ab29ba748ce3b0c2a3418fea3b60faf05b40f1db23add1f403213f880cf`

- `exp/engine/structure/src/run.f90` — SHA-256 `d8b483c547cc56c5017fc60c10341c02e4ffa9b4942dc88175fb5968d2a2fe45`

- `exp/engine/structure/src/run_star_extras.f90` — SHA-256 `e57dcd4ba55ac0c52722614bbfdc6848fe5f05426f60251e42d892c0df5c2583`

- `exp/study/SHA256SUMS` — SHA-256 `56e3db6fa0ce7e1696b245a04f65b0409eb3cc9ecd42a136108dd5d767dd3077`

- `exp/study/models.csv` — SHA-256 `3a93621212ca3ab55bebe3e7cbc802f676f9cdc8991aac69dd5cbf5662956f44`

- `meta/history/inventario.csv` — SHA-256 `01be2744c247b3b2a81098b40cb7c11ee0ac6732e5733c793cc44168ac2a669b`

- `meta/history/proveniencia.zip` — SHA-256 `d26c4b2e0c269ffe12e54cae58ae75e25a5c66102ca2fe79447589d0445f0e2c`

- `meta/history/README.md` — SHA-256 `4a124365888ce1880584687a73474e3a7b72b3877f8eae6cc833442edae98200`

## AST-20261216T223031-19a1a4 — Artigo único de estrutura, acústica e rotação com 183 dias do GOLF

**Registo:** 2026-12-16T22:30:31+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Integrar os resultados dos dois pares no artigo e substituir as versões divergentes e os planos superados.

**Método e parâmetros:** Revisão do artigo de separação em duas colunas. Figuras de frequências, échelle, rotação e evolução. Tabelas de razões, desdobramentos e difusão. Compilação em Tectonic, revisão das páginas e recompilação do ZIP isolado. Removidas versões antigas, ficheiros de trabalho e relatórios desatualizados. Preservados o pacote de 2026–27, a base bibliográfica, os ambientes e o histórico canónico.

**Resultado e limitações:** 11 páginas, 8 figuras, 10 tabelas. As onze páginas renderizadas da cópia portátil coincidem com o PDF local. A evidência favorece M1 nos erros estruturais e M4 perante M3 no teste de transporte. Sem demonstração de convergência integral, deteção de modos g ou identificação unívoca do transporte.

**Impacto no artigo:** Secções 8–10 apresentam as pequenas separações, a transferência a 27 modos, os custos de 16 configurações, o teste dos dias anómalos e os controlos. A secção 11 explicita limites e testes pendentes.

**Ficheiros no momento do registo:**

- `meta/README.md` — SHA-256 `33469c4aeb911392e4ad594aa17ed9d1bbb989e8350c953d036c18a0a69d165e`

- `meta/report/analise.tex` — SHA-256 `e56a4181d26dfc5c69a2eb7053183ed777da0dd37b02410a47b8a85be126ecf8`

- `meta/report/calibracao.tex` — SHA-256 `3156e8363ff951cbcee77dfc0cd84e64136239328aefb3224728bf87565e3af6`

- `meta/report/conclusao.tex` — SHA-256 `a104e8ac531dbf3fa6b52bdaee4d1a7418635cf85a827805b3e62c37af8cf6ad`

- `meta/report/controlos.tex` — SHA-256 `4cbf0f809a7f53d9e9fd6f9949ac42fda913cd5fcf1acbbc9d6adb88fd489d5a`

- `meta/report/interior.tex` — SHA-256 `9c6519ca1bb9ed869818f3f47f62f3434afe65aae5aca8d3d4fab0ea55777b9d`

- `meta/report/main.tex` — SHA-256 `cc95e7802386e4355e4096737419f655efe2420672dbf4b60527b009b95a37e2`

- `meta/report/modos.tex` — SHA-256 `b3f63928c194d125590a092f7d9c677565fe1d1b06d5bf45f0a8a4c10ab47351`

- `meta/report/observacao.tex` — SHA-256 `d9627e8caad31487dee1b56ff0e0757538bf07d40c4b8e3cf0748eeb252c3a35`

- `meta/report/rotacao.tex` — SHA-256 `c012d476886f537e7422b34f9cc49cf54093e560b4c22f309ff0ccf99d430a19`

- `meta/report/figuras/ajuste.pdf` — SHA-256 `d8e8e9dbea62a9507cfa0040e5cca8ba82316c05e1cb76504a92447d69a32543`

- `meta/report/figuras/controlo.pdf` — SHA-256 `c58e6946fbed7f26a4818cf49ccc51e0215e1fec2c97f0b804c05cc96b4e280f`

- `meta/report/figuras/echelle.pdf` — SHA-256 `c50541750a60ffd2d57a5f94e6d0a78ccdfd580a2c2a6f4728ba7a99013060c5`

- `meta/report/figuras/estrutura.pdf` — SHA-256 `310dbe49c0315359075752330bf0cf893259c92bf5d2568f5bbbd16902f710f7`

- `meta/report/figuras/evolucao.pdf` — SHA-256 `fccb87e44de4e1b19472195ae22e97acf31d676bc94493368e35316d09ff270e`

- `meta/report/figuras/golf.pdf` — SHA-256 `3c55a405d9ee83c0a03598af7fd7c4c0ac7e1cf5f6166d0865f2d4f0d95a655b`

- `meta/report/figuras/rotacao.pdf` — SHA-256 `e63e807266be80df57118d6dc0480d3e541d2085b6549c934e9ddd290042a3d9`

- `meta/report/figuras/superficie.pdf` — SHA-256 `4a1563eae456e940b2f9fad3d5798821c4c6d81ca930410cf6ba037bdf5325a6`

- `meta/report/README.md` — SHA-256 `1bddb68677e1ce1df4235ad57e7e7acb145558888570c3b4c4b83267ff9076fd`

- `meta/report/build.sh` — SHA-256 `2d9edc27dfcb22d6984484c91d5b90ae90e9baafb93269c9a9f5b141d6aac2a6`

- `meta/report/package_source.py` — SHA-256 `563edb80dbeeb29f903ec8c7e8bac4890aea3fdcc25998fd43bb1db40d7930a8`

- `meta/report/main.pdf` — SHA-256 `9ba97c3e803d68a1501a7885cc6456bc5d4e187a3ed865d05300af116b6be5d3`

- `meta/report/report-source.zip` — SHA-256 `4f131058b6addf822b96c7189f809bd88bb65d2bb2d65609654389b1fc52f45d`

- `exp/study/diagnostics_bands.csv` — SHA-256 `6a2d1d47c74448f69914a7086722609b4c22650e7c41ae0bba69e923c7d6feaa`

- `exp/study/rotation.csv` — SHA-256 `bac4bfdc79c7f252239c8ffb082661cf59b2aa40262637e8599cc3053b045e37`

- `exp/study/transport/structure.csv` — SHA-256 `fddc8c5fdee9daab6d384619a29a32a7b75208e9ef33a8423c2a5e55fdda38a4`

- `exp/observations/cuts.csv` — SHA-256 `fd4956e8abd75d1f12f2de10307c8439bcda3a08439f2f0935b75ee63db57765`

- `exp/observations/fits.csv` — SHA-256 `77147cc5ba61705d9fbed973348d10301d7c3d0ed79143db9b65076eb94514d4`

- `exp/observations/mc.csv` — SHA-256 `750090a5d56612000ec2084b6fa56565c15dfd86a3ee71294b3cedfe3ee20bfb`

## AST-20261217T103651-5c6269 — Caderno de hipóteses M1–M4 · protocolo de reprodução e sensibilidade

**Registo:** 2026-12-17T10:36:51+00:00 · **Tipo:** method · **Estado:** planned

**Motivo:** Distinguir as diferenças físicas das alterações induzidas pela discretização, pela observação e pela liberdade do ajuste.

**Método e parâmetros:** Repetir os quatro inlists de referência, com os mesmos estados iniciais. Variar uma entrada de cada vez em cada modelo: mesh_delta_coeff 1→0,7 ou 0,75→0,55 e teto de 100→50 ou 25→12,5 Myr. Sem recalibrar. Utilizar os novos GOLF, MESA e GYRE. Testar transferência, remoção de ordens, perfis rotacionais fixos e normalização livre, injeções e sensibilidade de modos g.

**Resultado e limitações:** Plano em curso. A idade solar e as frequências ajustadas serão verificadas antes de usar os ficheiros. Os ensaios de sensibilidade não equivalem a prova de convergência.

**Impacto no artigo:** Caderno autónomo, hipóteses separadas por página. Os dados de referência do artigo permanecem intactos.

**Ficheiros no momento do registo:**

- `exp/analysis/hipoteses/refine.py` — SHA-256 `ad32d99ef4d294d1968cefae62748f449fff9757971d9a0ddd0a0c891c32ecd3`

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/models/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/models/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/models/M3/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `exp/models/M4/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `exp/models/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/models/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/models/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/models/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/engine/precursor/solar.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/analysis/study.py` — SHA-256 `b8e01110d0f6d8582155d2a8c847a37bd70b3f69432dac9b3eef0768a9eff05c`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

## AST-20261217T103700-a42734 — Astrolab · golf

**Registo:** 2026-12-17T10:37:00+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** golf em exp/runs/golf-l0i6iw58

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `56e3db6fa0ce7e1696b245a04f65b0409eb3cc9ecd42a136108dd5d767dd3077`

- `exp/analysis/acoustic.py` — SHA-256 `7ca12a157baa23c29d0dc0ca61c829dc3c05de7e6adffffd4b00159369970db0`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/article_figures.py` — SHA-256 `da0a6e0e5cea8ccdc8716699a53975fbab90157b5d02f8a8d8e7331b0997a9e3`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/compare_solar.py` — SHA-256 `9e0f0ea49ef11bc71d816a852089058ca71b22541c107f79e0845cf604bad19e`

- `exp/analysis/diagnostics.py` — SHA-256 `8709796f789a6f297eec501a533dd4e73c971af3420a97a8921c012cdef56cee`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/observations.py` — SHA-256 `59a0ea3dcd5ca9455df6979f42858c24de4452ab06414e60909e423b324cda5d`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/study.py` — SHA-256 `b8e01110d0f6d8582155d2a8c847a37bd70b3f69432dac9b3eef0768a9eff05c`

- `exp/runs/golf-l0i6iw58/obs/common.csv` — SHA-256 `5e9a2519af8b4627d8b9d3f94f0099851febdb23ac65b3164e80b205aaa33394`

- `exp/runs/golf-l0i6iw58/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/runs/golf-l0i6iw58/obs/days.csv` — SHA-256 `998d7cafa054a9557fc837b770700b0c05dd3f4c8f8e4c5640f8d8235fcf3e01`

- `exp/runs/golf-l0i6iw58/obs/audit.csv` — SHA-256 `6cb85c9cebbb637b00007092e6080243ef839a379066ec21470823b0d5c974de`

- `exp/runs/golf-l0i6iw58/obs/fits.csv` — SHA-256 `77147cc5ba61705d9fbed973348d10301d7c3d0ed79143db9b65076eb94514d4`

- `exp/runs/golf-l0i6iw58/obs/catalog.csv` — SHA-256 `cdab824a89c7d6753ae27b0bb45726799d5511113b58fbb6f04cb19e2cebde93`

- `exp/runs/golf-l0i6iw58/obs/mc.csv` — SHA-256 `750090a5d56612000ec2084b6fa56565c15dfd86a3ee71294b3cedfe3ee20bfb`

## AST-20261217T104102-cba48e — GOLF · autocorrelação, exclusões, larguras e graus

**Registo:** 2026-12-17T10:41:02+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Testar a robustez das medições e da identificação da rotação.

**Método e parâmetros:** GOLF C1–PM2, catálogos novos. FFT, 43 cortes, covariância de 300 recuperações, autocorrelação 2–3,5 mHz; 150 simulações com taxa única de 400 nHz.

**Resultado e limitações:** Testes terminados. As ordenadas de potência são correlacionadas pela janela e as contagens condicionais ao modelo de picos.

**Impacto no artigo:** Separar seleção de canal, medição dos centros, erro estatístico e sensibilidade às larguras.

**Ficheiros no momento do registo:**

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/observation.py` — SHA-256 `95cf1cbd889df40f732469409c8aec6fe8a2f8f93fa1cac7c412f1b59f629898`

- `exp/analysis/hipoteses/rotation.py` — SHA-256 `e429fe14036362d3e6e0c63ce4a045699b61a3176bdacc83af6b714781b754f7`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/runs/golf-l0i6iw58/obs/audit.csv` — SHA-256 `6cb85c9cebbb637b00007092e6080243ef839a379066ec21470823b0d5c974de`

- `exp/runs/golf-l0i6iw58/obs/catalog.csv` — SHA-256 `cdab824a89c7d6753ae27b0bb45726799d5511113b58fbb6f04cb19e2cebde93`

- `exp/runs/golf-l0i6iw58/obs/common.csv` — SHA-256 `5e9a2519af8b4627d8b9d3f94f0099851febdb23ac65b3164e80b205aaa33394`

- `exp/runs/golf-l0i6iw58/obs/days.csv` — SHA-256 `998d7cafa054a9557fc837b770700b0c05dd3f4c8f8e4c5640f8d8235fcf3e01`

- `exp/runs/golf-l0i6iw58/obs/fits.csv` — SHA-256 `77147cc5ba61705d9fbed973348d10301d7c3d0ed79143db9b65076eb94514d4`

- `exp/runs/golf-l0i6iw58/obs/mc.csv` — SHA-256 `750090a5d56612000ec2084b6fa56565c15dfd86a3ee71294b3cedfe3ee20bfb`

- `exp/runs/golf-l0i6iw58/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/runs/golf-l0i6iw58/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/runs/golf-l0i6iw58/obs/primary.npz` — SHA-256 `75666614bf55a5becae42617fb7aa3d19f45357ba8ba697e144f9f2d9222e4f5`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `exp/runs/ensaio-20261217/resultados/mascaras.csv` — SHA-256 `d8bdba77bba45c97cd0e8f1cb7711bd76a65fd83fd33eb71f5603ad37986e447`

- `exp/runs/ensaio-20261217/resultados/correlation.csv` — SHA-256 `3ce6e59aef446655c6b74142c96be55ec98b2d3cee521646c56f4f570add04c8`

- `exp/runs/ensaio-20261217/resultados/covariance.csv` — SHA-256 `664616796b1b6647ae73b98364b8bf20a9e6b55bb3cba92385518ddab02d0961`

- `exp/runs/ensaio-20261217/resultados/intervalos.csv` — SHA-256 `5f27309592fccc350e2356918815523c9c80c9d3b3b3d8d1bf13dfb77f3a2bfe`

- `exp/runs/ensaio-20261217/resultados/acf.csv` — SHA-256 `4d4e635f88b4efb666f9892feb48f529cf1f3474ac8c8edbee9311aa1000d679`

- `exp/runs/ensaio-20261217/resultados/picos_acf.csv` — SHA-256 `5eecec279f78893b60dfa4971b56a93bc54b895a212dffe0cc0443ba86d25973`

- `exp/runs/ensaio-20261217/resultados/larguras.csv` — SHA-256 `adb374fc09c8ead87988302bb6c70024b3c1be0429d6f25a83f27ec8514205d2`

- `exp/runs/ensaio-20261217/resultados/graus.csv` — SHA-256 `6ba48717b1e30fc7ab35251322571871a929f01b55845b64b92129ea23e12705`

## AST-20261217T104222-a5fa34 — Astrolab · mesa

**Registo:** 2026-12-17T10:42:22+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** mesa M3 em exp/runs/mesa-yzwb5626

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `56e3db6fa0ce7e1696b245a04f65b0409eb3cc9ecd42a136108dd5d767dd3077`

- `exp/analysis/acoustic.py` — SHA-256 `7ca12a157baa23c29d0dc0ca61c829dc3c05de7e6adffffd4b00159369970db0`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/article_figures.py` — SHA-256 `da0a6e0e5cea8ccdc8716699a53975fbab90157b5d02f8a8d8e7331b0997a9e3`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/compare_solar.py` — SHA-256 `9e0f0ea49ef11bc71d816a852089058ca71b22541c107f79e0845cf604bad19e`

- `exp/analysis/diagnostics.py` — SHA-256 `8709796f789a6f297eec501a533dd4e73c971af3420a97a8921c012cdef56cee`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/observations.py` — SHA-256 `59a0ea3dcd5ca9455df6979f42858c24de4452ab06414e60909e423b324cda5d`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/study.py` — SHA-256 `b8e01110d0f6d8582155d2a8c847a37bd70b3f69432dac9b3eef0768a9eff05c`

- `exp/models/M3/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/models/M3/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/models/M3/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

- `exp/models/M3/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `exp/models/M3/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/models/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/mesa-yzwb5626/M3/run.log` — SHA-256 `e4deb0da280343ffaf2d0a55cffeac7de4f636b4a5e17324a7b6c5988f1747fa`

- `exp/runs/mesa-yzwb5626/M3/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

- `exp/runs/mesa-yzwb5626/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/mesa-yzwb5626/M3/solar.profile` — SHA-256 `b4910bdf75e50a04bf234dae506c54c38ce571d33097fd0ff28fba8609823dcb`

- `exp/runs/mesa-yzwb5626/M3/gyre.log` — SHA-256 `02c2e55213cb3220e1e1d589fde4061de2d7cd1a3b03b2cdea0d7e1fad2c9dc3`

- `exp/runs/mesa-yzwb5626/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/mesa-yzwb5626/M3/LOGS/history.data` — SHA-256 `9791de6a65273a61fb9965d188b36de8ff3b329d981563a38e3aa0670d32ea55`

- `exp/runs/mesa-yzwb5626/M3/LOGS/profile1.data` — SHA-256 `311e8c97a6e3bbc19f1434ba680e0f35c420b3b44e7d822b6f2023447c55d53b`

- `exp/runs/mesa-yzwb5626/M3/LOGS/profile2.data` — SHA-256 `b4910bdf75e50a04bf234dae506c54c38ce571d33097fd0ff28fba8609823dcb`

- `exp/runs/mesa-yzwb5626/rotation/build.log` — SHA-256 `f45bc0ecb26fad46cd2df952c5432eabc9b7bc1c35579babfed22baa8b61d98a`

## AST-20261217T104231-77f456 — Astrolab · mesa

**Registo:** 2026-12-17T10:42:31+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** mesa M4 em exp/runs/mesa-8z1nt56x

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `56e3db6fa0ce7e1696b245a04f65b0409eb3cc9ecd42a136108dd5d767dd3077`

- `exp/analysis/acoustic.py` — SHA-256 `7ca12a157baa23c29d0dc0ca61c829dc3c05de7e6adffffd4b00159369970db0`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/article_figures.py` — SHA-256 `da0a6e0e5cea8ccdc8716699a53975fbab90157b5d02f8a8d8e7331b0997a9e3`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/compare_solar.py` — SHA-256 `9e0f0ea49ef11bc71d816a852089058ca71b22541c107f79e0845cf604bad19e`

- `exp/analysis/diagnostics.py` — SHA-256 `8709796f789a6f297eec501a533dd4e73c971af3420a97a8921c012cdef56cee`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/observations.py` — SHA-256 `59a0ea3dcd5ca9455df6979f42858c24de4452ab06414e60909e423b324cda5d`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/study.py` — SHA-256 `b8e01110d0f6d8582155d2a8c847a37bd70b3f69432dac9b3eef0768a9eff05c`

- `exp/models/M4/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/models/M4/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/models/M4/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

- `exp/models/M4/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `exp/models/M4/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/models/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/mesa-8z1nt56x/M4/run.log` — SHA-256 `2fb5bd8fd91a2aff6560fd88d77a53eb1db963fcb9924e7dd5a9ee26048ab6ac`

- `exp/runs/mesa-8z1nt56x/M4/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

- `exp/runs/mesa-8z1nt56x/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/runs/mesa-8z1nt56x/M4/solar.profile` — SHA-256 `708af53db78faabfd55e8ec29f02d75660bb73d001a1ca3e81e6da9e52a28fdd`

- `exp/runs/mesa-8z1nt56x/M4/gyre.log` — SHA-256 `59fc3a6b51ad294d9704f04c6208c0e6af7af434e2aaeb9a8947b818631a44ed`

- `exp/runs/mesa-8z1nt56x/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/mesa-8z1nt56x/M4/LOGS/history.data` — SHA-256 `94dd79d7aa6625b125f8a7209f0268fd1d83577692530ce62e7595c6df843e3e`

- `exp/runs/mesa-8z1nt56x/M4/LOGS/profile1.data` — SHA-256 `311e8c97a6e3bbc19f1434ba680e0f35c420b3b44e7d822b6f2023447c55d53b`

- `exp/runs/mesa-8z1nt56x/M4/LOGS/profile2.data` — SHA-256 `708af53db78faabfd55e8ec29f02d75660bb73d001a1ca3e81e6da9e52a28fdd`

- `exp/runs/mesa-8z1nt56x/rotation/build.log` — SHA-256 `f45bc0ecb26fad46cd2df952c5432eabc9b7bc1c35579babfed22baa8b61d98a`

## AST-20261217T104314-29fb16 — Leitura prematura do catálogo de rotação

**Registo:** 2026-12-17T10:43:14+00:00 · **Tipo:** software · **Estado:** failed

**Motivo:** Reajustar as componentes com M3 e M4.

**Método e parâmetros:** A primeira versão usou a primeira indicação de tempo do GYRE como condição de leitura.

**Resultado e limitações:** Ficheiro de frequências ainda ausente. Sem resultados de rotação nesta tentativa. MESA e GYRE terminaram para o par de referência.

**Impacto no artigo:** Verificar a saída para todos os graus antes de iniciar os ajustes.

**Ficheiros no momento do registo:**

- `exp/runs/ensaio-20261217/rotation_initial.txt` — SHA-256 `e429fe14036362d3e6e0c63ce4a045699b61a3176bdacc83af6b714781b754f7`

- `exp/runs/ensaio-20261217/../mesa-yzwb5626/M3/gyre.log` — SHA-256 `02c2e55213cb3220e1e1d589fde4061de2d7cd1a3b03b2cdea0d7e1fad2c9dc3`

## AST-20261217T104417-005b3c — GYRE · M3 · modos p e g

**Registo:** 2026-12-17T10:44:17+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Comparar grelhas, inércias e modos de gravidade em estruturas atuais.

**Método e parâmetros:** Banda p de 1550 a 4100 microHz com 1000 pontos. Banda g dipolar de 25 a 110 microHz em grelha inversa. M1 também com rotação imposta uniforme e com degrau a 0,08 R.

**Resultado e limitações:** Catálogos completos nas ordens selecionadas. O desdobramento é perturbativo. A perturbação em M1 não altera o equilíbrio.

**Impacto no artigo:** As frequências g são previsões, sem identificação observacional.

**Ficheiros no momento do registo:**

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/spectra.py` — SHA-256 `40ae67bc6c23e29a2df9ae0e4ac8181c9641e0c5196c67f86620773db272fe84`

- `exp/runs/mesa-yzwb5626/M3/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

- `exp/runs/mesa-yzwb5626/M3/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `exp/controls/core/pNrigid/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/controls/core/gNrigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/ensaio-20261217/spectra/M3/g_normal/freqs_summary.txt` — SHA-256 `4e03540f227eaab686cf2b1988e6db0e70f52724b970725a598ecd6190479cdd`

- `exp/runs/ensaio-20261217/spectra/M3/g_normal/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/ensaio-20261217/spectra/M3/g_normal/gyre.log` — SHA-256 `1223f7bc7341eeb12a1975893d9d91be97036e819826ce0f09a95fcd2ec16a21`

- `exp/runs/ensaio-20261217/spectra/M3/g_normal/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

- `exp/runs/ensaio-20261217/spectra/M3/p_normal/freqs_summary.txt` — SHA-256 `ab7f73f5136482a870f8b289b6674a9679958d2d8703badaa77a5b48f95fc726`

- `exp/runs/ensaio-20261217/spectra/M3/p_normal/gyre.in` — SHA-256 `851b12987f24b8e8e80c2bfb7a1e84e55ebe052afbb4e5a2f1c1ab793680049f`

- `exp/runs/ensaio-20261217/spectra/M3/p_normal/gyre.log` — SHA-256 `f4671513257896b370f1de9a31c2537acc5ebbe98f93ce0db779bee9232628a6`

- `exp/runs/ensaio-20261217/spectra/M3/p_normal/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

## AST-20261217T104435-d2c43e — GYRE · M4 · modos p e g

**Registo:** 2026-12-17T10:44:35+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Comparar grelhas, inércias e modos de gravidade em estruturas atuais.

**Método e parâmetros:** Banda p de 1550 a 4100 microHz com 1000 pontos. Banda g dipolar de 25 a 110 microHz em grelha inversa. M1 também com rotação imposta uniforme e com degrau a 0,08 R.

**Resultado e limitações:** Catálogos completos nas ordens selecionadas. O desdobramento é perturbativo. A perturbação em M1 não altera o equilíbrio.

**Impacto no artigo:** As frequências g são previsões, sem identificação observacional.

**Ficheiros no momento do registo:**

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/spectra.py` — SHA-256 `40ae67bc6c23e29a2df9ae0e4ac8181c9641e0c5196c67f86620773db272fe84`

- `exp/runs/mesa-8z1nt56x/M4/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

- `exp/runs/mesa-8z1nt56x/M4/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `exp/controls/core/pNrigid/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/controls/core/gNrigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/ensaio-20261217/spectra/M4/g_normal/freqs_summary.txt` — SHA-256 `1948e7bba1e3849799b682b1671bf1ca2eb898b6742e1b33b874f52849904bc2`

- `exp/runs/ensaio-20261217/spectra/M4/g_normal/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/ensaio-20261217/spectra/M4/g_normal/gyre.log` — SHA-256 `7c2306612bb21ec48a1e2f29881e20358b9fb6bd074c366932784ec7b497667a`

- `exp/runs/ensaio-20261217/spectra/M4/g_normal/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

- `exp/runs/ensaio-20261217/spectra/M4/p_normal/freqs_summary.txt` — SHA-256 `e1a560add5a2cbc7eb5cfc6a60ed989c0cbaf8cd3ab25d281942215c34db7f38`

- `exp/runs/ensaio-20261217/spectra/M4/p_normal/gyre.in` — SHA-256 `851b12987f24b8e8e80c2bfb7a1e84e55ebe052afbb4e5a2f1c1ab793680049f`

- `exp/runs/ensaio-20261217/spectra/M4/p_normal/gyre.log` — SHA-256 `b5fafeebd3a951a488bb723ef822bc941c099974089d9f49c870f068ef1cd3c1`

- `exp/runs/ensaio-20261217/spectra/M4/p_normal/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

## AST-20261217T104443-63c090 — Desdobramento com amplitude livre · base

**Registo:** 2026-12-17T10:44:43+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Distinguir a taxa média da forma prevista por M3 e M4.

**Método e parâmetros:** Otimização do espectro em 18 pares e 27 modos não radiais com componentes fixas ou fator de escala sideral positivo. Na referência, 100 pares de injeções com a mesma realização de ruído por par, máscara de quatro dias, 2 hipóteses por perfil.

**Resultado e limitações:** Ajustes terminados. Os testes de recuperação são condicionais ao modelo simétrico de picos. Não equivalem a observações independentes.

**Impacto no artigo:** A comparação física com parâmetros fixos é distinta de ajustar posteriormente a amplitude.

**Ficheiros no momento do registo:**

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/rotation.py` — SHA-256 `d3bfac0c51e179b71fd632300573f49bc4b8fbe060c36d871fd63090bef5329d`

- `exp/runs/mesa-yzwb5626/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/mesa-8z1nt56x/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/runs/golf-l0i6iw58/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/runs/golf-l0i6iw58/obs/primary.npz` — SHA-256 `75666614bf55a5becae42617fb7aa3d19f45357ba8ba697e144f9f2d9222e4f5`

- `exp/runs/ensaio-20261217/resultados/rotation_base.csv` — SHA-256 `dd923cd80f9cf126416de7a8493bd0146f6f3cfceb4b1c0f7fbe492d0f509ac8`

- `exp/runs/ensaio-20261217/resultados/injections.csv` — SHA-256 `c811895f8b584f8796cfa817a2613e2310eee7869af45193a721b1ca40181e32`

## AST-20261217T104601-4b7c37 — Astrolab · mesa

**Registo:** 2026-12-17T10:46:01+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** mesa M1 em exp/runs/mesa-1ldkqzlh

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `56e3db6fa0ce7e1696b245a04f65b0409eb3cc9ecd42a136108dd5d767dd3077`

- `exp/analysis/acoustic.py` — SHA-256 `7ca12a157baa23c29d0dc0ca61c829dc3c05de7e6adffffd4b00159369970db0`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/article_figures.py` — SHA-256 `da0a6e0e5cea8ccdc8716699a53975fbab90157b5d02f8a8d8e7331b0997a9e3`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/compare_solar.py` — SHA-256 `9e0f0ea49ef11bc71d816a852089058ca71b22541c107f79e0845cf604bad19e`

- `exp/analysis/diagnostics.py` — SHA-256 `8709796f789a6f297eec501a533dd4e73c971af3420a97a8921c012cdef56cee`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/observations.py` — SHA-256 `59a0ea3dcd5ca9455df6979f42858c24de4452ab06414e60909e423b324cda5d`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/study.py` — SHA-256 `b8e01110d0f6d8582155d2a8c847a37bd70b3f69432dac9b3eef0768a9eff05c`

- `exp/models/M1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/models/M1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/models/M1/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/models/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/models/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/mesa-1ldkqzlh/M1/run.log` — SHA-256 `4d68d9cf6dccaed8161b9806b5da88bdb0c3c47e3ad0e8094279754c00709aea`

- `exp/runs/mesa-1ldkqzlh/M1/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/runs/mesa-1ldkqzlh/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/runs/mesa-1ldkqzlh/M1/solar.profile` — SHA-256 `e70aa5cbc0c04b7953f7213157b55510ba886c4bb3bd47c647fff0614c4256ad`

- `exp/runs/mesa-1ldkqzlh/M1/gyre.log` — SHA-256 `47bc5ec3d81ff0b7922fbe84527a478bc3f389cab8b376ddec96876c4d4a99e9`

- `exp/runs/mesa-1ldkqzlh/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/mesa-1ldkqzlh/M1/LOGS/history.data` — SHA-256 `0786693e0454ab3be60ee0345f6614b34285d63fe1bbb1ef792edd9d91ebe489`

- `exp/runs/mesa-1ldkqzlh/M1/LOGS/profile1.data` — SHA-256 `49dec9c9d4422184887154355b6223b34fae08c08de219c0d7e44991aee10499`

- `exp/runs/mesa-1ldkqzlh/M1/LOGS/profile2.data` — SHA-256 `e70aa5cbc0c04b7953f7213157b55510ba886c4bb3bd47c647fff0614c4256ad`

- `exp/runs/mesa-1ldkqzlh/structure/build.log` — SHA-256 `f45bc0ecb26fad46cd2df952c5432eabc9b7bc1c35579babfed22baa8b61d98a`

## AST-20261217T104617-038c10 — Astrolab · mesa

**Registo:** 2026-12-17T10:46:17+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** mesa M2 em exp/runs/mesa-e_6g_6eq

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `56e3db6fa0ce7e1696b245a04f65b0409eb3cc9ecd42a136108dd5d767dd3077`

- `exp/analysis/acoustic.py` — SHA-256 `7ca12a157baa23c29d0dc0ca61c829dc3c05de7e6adffffd4b00159369970db0`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/article_figures.py` — SHA-256 `da0a6e0e5cea8ccdc8716699a53975fbab90157b5d02f8a8d8e7331b0997a9e3`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/compare_solar.py` — SHA-256 `9e0f0ea49ef11bc71d816a852089058ca71b22541c107f79e0845cf604bad19e`

- `exp/analysis/diagnostics.py` — SHA-256 `8709796f789a6f297eec501a533dd4e73c971af3420a97a8921c012cdef56cee`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/observations.py` — SHA-256 `59a0ea3dcd5ca9455df6979f42858c24de4452ab06414e60909e423b324cda5d`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/study.py` — SHA-256 `b8e01110d0f6d8582155d2a8c847a37bd70b3f69432dac9b3eef0768a9eff05c`

- `exp/models/M2/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/models/M2/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/models/M2/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/models/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/models/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/mesa-e_6g_6eq/M2/run.log` — SHA-256 `eb4721451b9f1a0af964d2fb1fd50c4f726476fdeeaea6808b22b8deaba06b90`

- `exp/runs/mesa-e_6g_6eq/M2/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/runs/mesa-e_6g_6eq/M2/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/runs/mesa-e_6g_6eq/M2/solar.profile` — SHA-256 `8ebb8753d47a1f5d4aa1fdd1849a211f150f9477294a485d0883cde36df3407e`

- `exp/runs/mesa-e_6g_6eq/M2/gyre.log` — SHA-256 `e209b2dd592006990a64a0b323280732261bda5743384fc025b1e3f647b1a93b`

- `exp/runs/mesa-e_6g_6eq/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/mesa-e_6g_6eq/M2/LOGS/history.data` — SHA-256 `a1771f2dbd9a66f74252c44a05bed0cdb3144e63d729b3b114ae72fc09a2b8de`

- `exp/runs/mesa-e_6g_6eq/M2/LOGS/profile1.data` — SHA-256 `aec7b386fcd5391b4e427797eda2e27910cd90af303d02fa4c484d01db7f3498`

- `exp/runs/mesa-e_6g_6eq/M2/LOGS/profile2.data` — SHA-256 `8ebb8753d47a1f5d4aa1fdd1849a211f150f9477294a485d0883cde36df3407e`

- `exp/runs/mesa-e_6g_6eq/structure/build.log` — SHA-256 `f45bc0ecb26fad46cd2df952c5432eabc9b7bc1c35579babfed22baa8b61d98a`

## AST-20261217T104740-b21975 — GYRE · M2 · modos p e g

**Registo:** 2026-12-17T10:47:40+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Comparar grelhas, inércias e modos de gravidade em estruturas atuais.

**Método e parâmetros:** Banda p de 1550 a 4100 microHz com 1000 pontos. Banda g dipolar de 25 a 110 microHz em grelha inversa. M1 também com rotação imposta uniforme e com degrau a 0,08 R.

**Resultado e limitações:** Catálogos completos nas ordens selecionadas. O desdobramento é perturbativo. A perturbação em M1 não altera o equilíbrio.

**Impacto no artigo:** As frequências g são previsões, sem identificação observacional.

**Ficheiros no momento do registo:**

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/spectra.py` — SHA-256 `40ae67bc6c23e29a2df9ae0e4ac8181c9641e0c5196c67f86620773db272fe84`

- `exp/runs/mesa-e_6g_6eq/M2/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/runs/mesa-e_6g_6eq/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/controls/core/pNrigid/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/controls/core/gNrigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/ensaio-20261217/spectra/M2/g_normal/freqs_summary.txt` — SHA-256 `7b6664ea5e9badbb34d02a9f68b85e897f47f923c110d8a20383eb83526fd342`

- `exp/runs/ensaio-20261217/spectra/M2/g_normal/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/ensaio-20261217/spectra/M2/g_normal/gyre.log` — SHA-256 `b0c852667eb107c309ada124ae43549086f472b7419d8cb8a99fa376c60e3560`

- `exp/runs/ensaio-20261217/spectra/M2/g_normal/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/runs/ensaio-20261217/spectra/M2/p_normal/freqs_summary.txt` — SHA-256 `85d6a76a7d478697ffa97286f39aea4d22fbd6a52d6964355e0ed84c1a1a9aec`

- `exp/runs/ensaio-20261217/spectra/M2/p_normal/gyre.in` — SHA-256 `851b12987f24b8e8e80c2bfb7a1e84e55ebe052afbb4e5a2f1c1ab793680049f`

- `exp/runs/ensaio-20261217/spectra/M2/p_normal/gyre.log` — SHA-256 `2d0984a0f83bcdc86f9c9b163c9a6d211bc986b59ff2d073eeb069f2bbb16e28`

- `exp/runs/ensaio-20261217/spectra/M2/p_normal/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

## AST-20261217T104742-3c38f7 — Experiência com desdobramento médio igual

**Registo:** 2026-12-17T10:47:42+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Isolar a capacidade de distinguir a forma dos desdobramentos eliminando o contraste de amplitude entre M3 e M4.

**Método e parâmetros:** 200 vetores de ruído comuns por triplo. Mesma média sinódica de referência, diferentes deslocamentos por modo, perfis simétricos comuns, máscara e ajuste de escala sideral livre. Incluir também sinal uniforme.

**Resultado e limitações:** 600 espectros. Mesmos centros, larguras e amplitudes estimados no GOLF. As contagens entre hipóteses são emparelhadas, sem independência entre perfis.

**Impacto no artigo:** Avaliar o poder discriminante dos 183 dias sob este modelo de ruído. Não é uma taxa de sucesso universal.

**Ficheiros no momento do registo:**

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/shape.py` — SHA-256 `7dbf2494e268ee76a427638a47bd23a8c0d7cea6ded0a93862c4b2fafc01c193`

- `exp/analysis/hipoteses/rotation.py` — SHA-256 `d3bfac0c51e179b71fd632300573f49bc4b8fbe060c36d871fd63090bef5329d`

- `exp/runs/golf-l0i6iw58/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/runs/mesa-yzwb5626/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/mesa-8z1nt56x/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/runs/ensaio-20261217/resultados/same_amplitude.csv` — SHA-256 `e780d8e0b39b0528c5ad520e0897fd814c219be6f2937c4ed6020dd7778aca9f`

## AST-20261217T104905-ffa054 — Seleção de graus no novo resumo

**Registo:** 2026-12-17T10:49:05+00:00 · **Tipo:** analysis · **Estado:** failed

**Motivo:** Verificar a contagem de 27 modos não radiais.

**Método e parâmetros:** A primeira asserção selecionou coeficientes positivos.

**Resultado e limitações:** Interrupção antes da gravação. GYRE também preenche dfreq_rot em grau zero, mas a componente única tem m=0. Substituir por seleção explícita em grau. O ajuste direto do espectro já selecionava os graus corretamente.

**Impacto no artigo:** Distinguir coeficiente e deslocamento físico m vezes esse coeficiente.

**Ficheiros no momento do registo:**

- `exp/analysis/hipoteses/metrics.py` — SHA-256 `9e1b90399c75b44da2c121e1798349e01523c820c580241cbf028b80a9b15032`

## AST-20261217T104905-3b0169 — Análise de quatro modelos · base

**Registo:** 2026-12-17T10:49:05+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Recalcular os diagnósticos diretamente dos perfis e espectros da campanha.

**Método e parâmetros:** Basu com PCHIP, 36 centros, razões 16–22 em frequência, coeficientes Ball–Gizon por dipolos BiSON e 27 modos de teste onde há inércias. Rotação sideral e sinódica separadas.

**Resultado e limitações:** Verificações de idade, massa e som concluídas. Os resultados de cada resolução ficam em tabelas distintas.

**Impacto no artigo:** As comparações válidas são internas aos pares. A dispersão entre resoluções não é um intervalo de confiança.

**Ficheiros no momento do registo:**

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/metrics.py` — SHA-256 `22a8f5a1f6606491ac3155a01f73de47cfcec8f59a5f796b2dbc535f075b7f90`

- `exp/runs/mesa-1ldkqzlh/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/runs/mesa-1ldkqzlh/M1/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/runs/mesa-1ldkqzlh/M1/run.log` — SHA-256 `4d68d9cf6dccaed8161b9806b5da88bdb0c3c47e3ad0e8094279754c00709aea`

- `exp/runs/mesa-1ldkqzlh/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/mesa-1ldkqzlh/M1/LOGS/history.data` — SHA-256 `0786693e0454ab3be60ee0345f6614b34285d63fe1bbb1ef792edd9d91ebe489`

- `exp/runs/mesa-1ldkqzlh/M1/solar.profile` — SHA-256 `e70aa5cbc0c04b7953f7213157b55510ba886c4bb3bd47c647fff0614c4256ad`

- `exp/runs/mesa-1ldkqzlh/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/runs/ensaio-20261217/spectra/M1/p_normal/freqs_summary.txt` — SHA-256 `1ae82dca1ae304d52716a4dfc49f39de6e43a9c3b72b7dc87b65785b9a36657a`

- `exp/runs/ensaio-20261217/spectra/M1/g_normal/freqs_summary.txt` — SHA-256 `94743a42e7ef7bfd74d12bd6b7ff4e646b2760fcabf5f9b87138a6ed33bbb18c`

- `exp/models/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/runs/mesa-e_6g_6eq/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/runs/mesa-e_6g_6eq/M2/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/runs/mesa-e_6g_6eq/M2/run.log` — SHA-256 `eb4721451b9f1a0af964d2fb1fd50c4f726476fdeeaea6808b22b8deaba06b90`

- `exp/runs/mesa-e_6g_6eq/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/mesa-e_6g_6eq/M2/LOGS/history.data` — SHA-256 `a1771f2dbd9a66f74252c44a05bed0cdb3144e63d729b3b114ae72fc09a2b8de`

- `exp/runs/mesa-e_6g_6eq/M2/solar.profile` — SHA-256 `8ebb8753d47a1f5d4aa1fdd1849a211f150f9477294a485d0883cde36df3407e`

- `exp/runs/mesa-e_6g_6eq/M2/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/runs/ensaio-20261217/spectra/M2/p_normal/freqs_summary.txt` — SHA-256 `85d6a76a7d478697ffa97286f39aea4d22fbd6a52d6964355e0ed84c1a1a9aec`

- `exp/runs/ensaio-20261217/spectra/M2/g_normal/freqs_summary.txt` — SHA-256 `7b6664ea5e9badbb34d02a9f68b85e897f47f923c110d8a20383eb83526fd342`

- `exp/models/M2/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/runs/mesa-yzwb5626/M3/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `exp/runs/mesa-yzwb5626/M3/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

- `exp/runs/mesa-yzwb5626/M3/run.log` — SHA-256 `e4deb0da280343ffaf2d0a55cffeac7de4f636b4a5e17324a7b6c5988f1747fa`

- `exp/runs/mesa-yzwb5626/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/mesa-yzwb5626/M3/LOGS/history.data` — SHA-256 `9791de6a65273a61fb9965d188b36de8ff3b329d981563a38e3aa0670d32ea55`

- `exp/runs/mesa-yzwb5626/M3/solar.profile` — SHA-256 `b4910bdf75e50a04bf234dae506c54c38ce571d33097fd0ff28fba8609823dcb`

- `exp/runs/mesa-yzwb5626/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/ensaio-20261217/spectra/M3/p_normal/freqs_summary.txt` — SHA-256 `ab7f73f5136482a870f8b289b6674a9679958d2d8703badaa77a5b48f95fc726`

- `exp/runs/ensaio-20261217/spectra/M3/g_normal/freqs_summary.txt` — SHA-256 `4e03540f227eaab686cf2b1988e6db0e70f52724b970725a598ecd6190479cdd`

- `exp/models/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/mesa-8z1nt56x/M4/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `exp/runs/mesa-8z1nt56x/M4/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

- `exp/runs/mesa-8z1nt56x/M4/run.log` — SHA-256 `2fb5bd8fd91a2aff6560fd88d77a53eb1db963fcb9924e7dd5a9ee26048ab6ac`

- `exp/runs/mesa-8z1nt56x/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/mesa-8z1nt56x/M4/LOGS/history.data` — SHA-256 `94dd79d7aa6625b125f8a7209f0268fd1d83577692530ce62e7595c6df843e3e`

- `exp/runs/mesa-8z1nt56x/M4/solar.profile` — SHA-256 `708af53db78faabfd55e8ec29f02d75660bb73d001a1ca3e81e6da9e52a28fdd`

- `exp/runs/mesa-8z1nt56x/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/runs/ensaio-20261217/spectra/M4/p_normal/freqs_summary.txt` — SHA-256 `e1a560add5a2cbc7eb5cfc6a60ed989c0cbaf8cd3ab25d281942215c34db7f38`

- `exp/runs/ensaio-20261217/spectra/M4/g_normal/freqs_summary.txt` — SHA-256 `1948e7bba1e3849799b682b1671bf1ca2eb898b6742e1b33b874f52849904bc2`

- `exp/models/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `meta/student_project-package_26-27/SoundSpeed/basu_09.txt` — SHA-256 `accb9f0df84adf868b139f4a2f746e10bd02cd56290f42b60fec7e270c30cb78`

- `exp/runs/golf-l0i6iw58/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/analysis/diagnostics.py` — SHA-256 `8709796f789a6f297eec501a533dd4e73c971af3420a97a8921c012cdef56cee`

- `exp/runs/ensaio-20261217/resultados/modelos_base.csv` — SHA-256 `a855a41366300accb953f3f000d51298316543eacc620d265eb6ec1362ede4e8`

- `exp/runs/ensaio-20261217/resultados/modos_base.csv` — SHA-256 `8e9fdb598ce7e9b8caad8021873a3e270a1cfa758a71e7a40bdb1005b7ed1dad`

- `exp/runs/ensaio-20261217/resultados/razoes_base.csv` — SHA-256 `2818af652068b7769c493dc5c85e0ba93dbede0ac6f31b6e090bdacbdd253226`

- `exp/runs/ensaio-20261217/resultados/rotation_base.csv` — SHA-256 `dd923cd80f9cf126416de7a8493bd0146f6f3cfceb4b1c0f7fbe492d0f509ac8`

- `exp/runs/ensaio-20261217/resultados/som_base.csv` — SHA-256 `b9fe2977238f36ce7ed21039820143f214bcf133458ac033b8cb5530cf745fec`

- `exp/runs/ensaio-20261217/resultados/superficie_base.csv` — SHA-256 `5428a93faaa6697c5a11139214a8191460b3eab4dd9dec8d2f6ec8ac2b3e129e`

## AST-20261217T105034-8ba46c — GYRE · M1 · modos p e g

**Registo:** 2026-12-17T10:50:34+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Comparar grelhas, inércias e modos de gravidade em estruturas atuais.

**Método e parâmetros:** Banda p de 1550 a 4100 microHz com 1000 pontos. Banda g dipolar de 25 a 110 microHz em grelha inversa. M1 também com rotação imposta uniforme e com degrau a 0,08 R.

**Resultado e limitações:** Catálogos completos nas ordens selecionadas. O desdobramento é perturbativo. A perturbação em M1 não altera o equilíbrio.

**Impacto no artigo:** As frequências g são previsões, sem identificação observacional.

**Ficheiros no momento do registo:**

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/spectra.py` — SHA-256 `40ae67bc6c23e29a2df9ae0e4ac8181c9641e0c5196c67f86620773db272fe84`

- `exp/runs/mesa-1ldkqzlh/M1/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/runs/mesa-1ldkqzlh/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/controls/core/pNrigid/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/controls/core/gNrigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/controls/core/pNrigid/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/controls/core/pNrigid/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/controls/core/gNrigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/controls/core/gNrigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/ensaio-20261217/spectra/M1/g_inner/freqs_summary.txt` — SHA-256 `28351b3772da444027a5b115e5809084ac416c47b43ff510462ddc01320baafb`

- `exp/runs/ensaio-20261217/spectra/M1/g_inner/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/ensaio-20261217/spectra/M1/g_inner/gyre.log` — SHA-256 `c0f3d70620d95c401cd1d72043ab7ac4344d1dea43acff611961c0d9e57ff7e4`

- `exp/runs/ensaio-20261217/spectra/M1/g_inner/solar.mesa` — SHA-256 `2f3e1ae28437535f9df2e88fc6a960e2379b0230a73049034e513ccba80efc2e`

- `exp/runs/ensaio-20261217/spectra/M1/g_normal/freqs_summary.txt` — SHA-256 `94743a42e7ef7bfd74d12bd6b7ff4e646b2760fcabf5f9b87138a6ed33bbb18c`

- `exp/runs/ensaio-20261217/spectra/M1/g_normal/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/ensaio-20261217/spectra/M1/g_normal/gyre.log` — SHA-256 `06fb000fac9949e7a3d06a26dceb3e1668149340f33f43b88ae7cc869e5c9e15`

- `exp/runs/ensaio-20261217/spectra/M1/g_normal/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/runs/ensaio-20261217/spectra/M1/g_rigid/freqs_summary.txt` — SHA-256 `92c322a840b97cc106d023f2b31462f1c5e31f4a2bab0b5aeba5334a99238437`

- `exp/runs/ensaio-20261217/spectra/M1/g_rigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/ensaio-20261217/spectra/M1/g_rigid/gyre.log` — SHA-256 `1e4c86e0b740112760a82f2ebb7daf76ec0540285b56e107ebd03679a93e4694`

- `exp/runs/ensaio-20261217/spectra/M1/g_rigid/solar.mesa` — SHA-256 `09f8518235b00c31e7f035ee9f7652f39d3ae2eb1077b4edfae9b99fdf583b7f`

- `exp/runs/ensaio-20261217/spectra/M1/p_inner/freqs_summary.txt` — SHA-256 `e523ff3e60662915e2a9863769207b150d90a13e88d5349ef4507506c6f23906`

- `exp/runs/ensaio-20261217/spectra/M1/p_inner/gyre.in` — SHA-256 `851b12987f24b8e8e80c2bfb7a1e84e55ebe052afbb4e5a2f1c1ab793680049f`

- `exp/runs/ensaio-20261217/spectra/M1/p_inner/gyre.log` — SHA-256 `604c998bafd02a7c1a8716e210ec1df040649c419d197a93ae2dd00d4eccebd5`

- `exp/runs/ensaio-20261217/spectra/M1/p_inner/solar.mesa` — SHA-256 `2f3e1ae28437535f9df2e88fc6a960e2379b0230a73049034e513ccba80efc2e`

- `exp/runs/ensaio-20261217/spectra/M1/p_normal/freqs_summary.txt` — SHA-256 `1ae82dca1ae304d52716a4dfc49f39de6e43a9c3b72b7dc87b65785b9a36657a`

- `exp/runs/ensaio-20261217/spectra/M1/p_normal/gyre.in` — SHA-256 `851b12987f24b8e8e80c2bfb7a1e84e55ebe052afbb4e5a2f1c1ab793680049f`

- `exp/runs/ensaio-20261217/spectra/M1/p_normal/gyre.log` — SHA-256 `2dfbcaffac393030da0769bd83c097bbf86bf317352d9e13fd6b4b77c99005c9`

- `exp/runs/ensaio-20261217/spectra/M1/p_normal/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/runs/ensaio-20261217/spectra/M1/p_rigid/freqs_summary.txt` — SHA-256 `aa3654b390e28541ee2a32b25d93ed699e0e26a725b008b67a2488edb4ebc300`

- `exp/runs/ensaio-20261217/spectra/M1/p_rigid/gyre.in` — SHA-256 `851b12987f24b8e8e80c2bfb7a1e84e55ebe052afbb4e5a2f1c1ab793680049f`

- `exp/runs/ensaio-20261217/spectra/M1/p_rigid/gyre.log` — SHA-256 `f11b06176961e14833716b44610dce8ed2381537236602cf4cd645f453983c9e`

- `exp/runs/ensaio-20261217/spectra/M1/p_rigid/solar.mesa` — SHA-256 `09f8518235b00c31e7f035ee9f7652f39d3ae2eb1077b4edfae9b99fdf583b7f`

## AST-20261217T105142-c8984b — Transferência entre graus e resposta do núcleo em M1

**Registo:** 2026-12-17T10:51:42+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Quantificar a sensibilidade aos picos individuais e ao núcleo em estruturas recalculadas.

**Método e parâmetros:** 300 vetores centrados de erros GOLF com ruído BiSON gaussiano por dipolo, bandas 12–25 e 14–23, omissão de ordens e projeção em duas funções de superfície. Em M1, duplicar a rotação apenas em r/R < 0,08.

**Resultado e limitações:** Testes efetuados. A simulação ignora a covariância BiSON não fornecida e erros de modelação. A projeção descreve a forma de uma diferença, sem a localizar.

**Impacto no artigo:** Caderno por hipótese. Manter a distinção entre precisão condicional, teste nos graus reservados e previsão de modos g.

**Ficheiros no momento do registo:**

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/robustness.py` — SHA-256 `a36a04a61ac1a14231ec21d7ac5ec0c7e67aa6592fa198f7bf8284c0d0f2a5f0`

- `exp/analysis/hipoteses/metrics.py` — SHA-256 `22a8f5a1f6606491ac3155a01f73de47cfcec8f59a5f796b2dbc535f075b7f90`

- `exp/runs/golf-l0i6iw58/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/runs/golf-l0i6iw58/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `exp/runs/ensaio-20261217/spectra/M1/g_inner/freqs_summary.txt` — SHA-256 `28351b3772da444027a5b115e5809084ac416c47b43ff510462ddc01320baafb`

- `exp/runs/ensaio-20261217/spectra/M1/g_normal/freqs_summary.txt` — SHA-256 `94743a42e7ef7bfd74d12bd6b7ff4e646b2760fcabf5f9b87138a6ed33bbb18c`

- `exp/runs/ensaio-20261217/spectra/M1/g_rigid/freqs_summary.txt` — SHA-256 `92c322a840b97cc106d023f2b31462f1c5e31f4a2bab0b5aeba5334a99238437`

- `exp/runs/ensaio-20261217/spectra/M1/p_inner/freqs_summary.txt` — SHA-256 `e523ff3e60662915e2a9863769207b150d90a13e88d5349ef4507506c6f23906`

- `exp/runs/ensaio-20261217/spectra/M1/p_normal/freqs_summary.txt` — SHA-256 `1ae82dca1ae304d52716a4dfc49f39de6e43a9c3b72b7dc87b65785b9a36657a`

- `exp/runs/ensaio-20261217/spectra/M1/p_rigid/freqs_summary.txt` — SHA-256 `aa3654b390e28541ee2a32b25d93ed699e0e26a725b008b67a2488edb4ebc300`

- `exp/runs/ensaio-20261217/spectra/M2/g_normal/freqs_summary.txt` — SHA-256 `7b6664ea5e9badbb34d02a9f68b85e897f47f923c110d8a20383eb83526fd342`

- `exp/runs/ensaio-20261217/spectra/M2/p_normal/freqs_summary.txt` — SHA-256 `85d6a76a7d478697ffa97286f39aea4d22fbd6a52d6964355e0ed84c1a1a9aec`

- `exp/runs/ensaio-20261217/spectra/M3/g_normal/freqs_summary.txt` — SHA-256 `4e03540f227eaab686cf2b1988e6db0e70f52724b970725a598ecd6190479cdd`

- `exp/runs/ensaio-20261217/spectra/M3/p_normal/freqs_summary.txt` — SHA-256 `ab7f73f5136482a870f8b289b6674a9679958d2d8703badaa77a5b48f95fc726`

- `exp/runs/ensaio-20261217/spectra/M4/g_normal/freqs_summary.txt` — SHA-256 `1948e7bba1e3849799b682b1671bf1ca2eb898b6742e1b33b874f52849904bc2`

- `exp/runs/ensaio-20261217/spectra/M4/p_normal/freqs_summary.txt` — SHA-256 `e1a560add5a2cbc7eb5cfc6a60ed989c0cbaf8cd3ab25d281942215c34db7f38`

- `exp/runs/ensaio-20261217/resultados/projecao.csv` — SHA-256 `5e0c0fc45e435785590ff5184a9cc84ccd2bb9fff92c21a599b4087917c02a98`

- `exp/runs/ensaio-20261217/resultados/incertezas.csv` — SHA-256 `4573cc5f405b14641464466c0c7f5dbd66b73c71486234fdbe5a4b9d3c19fb6f`

- `exp/runs/ensaio-20261217/resultados/repeticoes.csv` — SHA-256 `5c2265875f7e3808f12ea9bd3852989dae1c6e725021371db259064368c17161`

- `exp/runs/ensaio-20261217/resultados/omissoes.csv` — SHA-256 `5793263f04f20666bef08436d2b7495231ebe54f29f09ab104bb837191ebea70`

- `exp/runs/ensaio-20261217/resultados/bandas.csv` — SHA-256 `d43a69a21d02f78c15e7066b1e91acaa6fd651997540cb50a85d1c6166d88e01`

- `exp/runs/ensaio-20261217/resultados/nucleo.csv` — SHA-256 `a0c7b4818359be4d48d48338304b92c9eea8b797221285db20976433abc95f37`

## AST-20261217T105401-e47bef — M3 · teste de malha

**Registo:** 2026-12-17T10:54:01+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Distinguir a dependência espacial da sensibilidade ao teto temporal.

**Método e parâmetros:** mesh_delta_coeff=.55d0, MESA e GYRE com uma thread. Manter as entradas físicas e o precursor nos rotativos.

**Resultado e limitações:** completed em 1165.4 s. Sem recalibração. O passo efetivo é adaptativo.

**Impacto no artigo:** Controlo de discretização para o caderno de hipóteses.

**Ficheiros no momento do registo:**

- `exp/models/M3/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `exp/runs/mesa-yzwb5626/rotation/star` — SHA-256 `5f77f85f241d954d413b56d8aea0b5f539a3295f570bc419e6119bc49e514175`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `2c8d1e27b799ab507c7fd5526f5357b360a025979f1b969cfb75dd142aa8049e`

- `exp/analysis/hipoteses/refine.py` — SHA-256 `ad32d99ef4d294d1968cefae62748f449fff9757971d9a0ddd0a0c891c32ecd3`

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/models/M3/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/models/M3/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/models/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/models/M3/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/runs/ensaio-20261217/malha/M3/solar.mod` — SHA-256 `8c6caa7b1f764229c87507d520029849e892fd92d3edc0a9d598e731c8405cd5`

- `exp/runs/ensaio-20261217/malha/M3/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/runs/ensaio-20261217/malha/M3/run.log` — SHA-256 `5450abd6735fd54a08dda5b2ae41b54dfea7830565586bb80dec00ac7b7cc74a`

- `exp/runs/ensaio-20261217/malha/M3/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/runs/ensaio-20261217/malha/M3/solar.mesa` — SHA-256 `4119ff30c7e5a4b7a96a29cd9f63c732527ef906621d12fea10c364dccc4d653`

- `exp/runs/ensaio-20261217/malha/M3/inlist` — SHA-256 `5809787bab407a4ffa5f5fd522e43fc980e8644f75bc8aee391b0f1d10fdadd4`

- `exp/runs/ensaio-20261217/malha/M3/freqs_summary.txt` — SHA-256 `72b4955355b8e7f49d99713ac5ca7134d08225f6ce73209d12cb339eaae8cd1d`

- `exp/runs/ensaio-20261217/malha/M3/solar.profile` — SHA-256 `06dfd22047ef951dd1067ffe56c6eb04e27ac9815281b0c8b2e767d3a49e3ac6`

- `exp/runs/ensaio-20261217/malha/M3/gyre.log` — SHA-256 `a4e44190cf8cfac7b66dc371f32604ff13459dbd452e45a6e22ac35fd773a78b`

- `exp/runs/ensaio-20261217/malha/M3/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/runs/ensaio-20261217/malha/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/ensaio-20261217/malha/M3/LOGS/history.data` — SHA-256 `604d2a39fc4c1f9898fb0737292d7ab5f37e8045fa772f38351a482e03d12355`

## AST-20261217T105419-d681f4 — M4 · teste de malha

**Registo:** 2026-12-17T10:54:19+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Distinguir a dependência espacial da sensibilidade ao teto temporal.

**Método e parâmetros:** mesh_delta_coeff=.55d0, MESA e GYRE com uma thread. Manter as entradas físicas e o precursor nos rotativos.

**Resultado e limitações:** completed em 1183.5 s. Sem recalibração. O passo efetivo é adaptativo.

**Impacto no artigo:** Controlo de discretização para o caderno de hipóteses.

**Ficheiros no momento do registo:**

- `exp/models/M4/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `exp/runs/mesa-8z1nt56x/rotation/star` — SHA-256 `af27a8256f5293cbcb5eaa38952c94d59a18acc7fc4871b3763c4bd49054b17e`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `2c8d1e27b799ab507c7fd5526f5357b360a025979f1b969cfb75dd142aa8049e`

- `exp/analysis/hipoteses/refine.py` — SHA-256 `ad32d99ef4d294d1968cefae62748f449fff9757971d9a0ddd0a0c891c32ecd3`

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/models/M4/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/models/M4/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/models/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/models/M4/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/runs/ensaio-20261217/malha/M4/solar.mod` — SHA-256 `1789cce325adaeacedfa44f9e32a24f28864e55bb8e0b2d7625fe1d510e8c94e`

- `exp/runs/ensaio-20261217/malha/M4/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/runs/ensaio-20261217/malha/M4/run.log` — SHA-256 `95cd6b8d8ac43214bac9ad22410facbdf5cb600e202a3fc49eb146b3bb37cbda`

- `exp/runs/ensaio-20261217/malha/M4/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/runs/ensaio-20261217/malha/M4/solar.mesa` — SHA-256 `e585807bc73beb0342e41265bf7e17309979666ee80f82936107ff8b50058ddf`

- `exp/runs/ensaio-20261217/malha/M4/inlist` — SHA-256 `90474891c0eded3cfea57160474983d523c6f5ac11b4f6cfb3e5ceb36a5f0237`

- `exp/runs/ensaio-20261217/malha/M4/freqs_summary.txt` — SHA-256 `7d61a0e881a0171dcec140131d3f944b7156545b195473b1c06f86dbec45ce6f`

- `exp/runs/ensaio-20261217/malha/M4/solar.profile` — SHA-256 `eef0c2f79172fa79d3329553b2e7530c1c68f909e01769b74a13bc43dcaa7191`

- `exp/runs/ensaio-20261217/malha/M4/gyre.log` — SHA-256 `b658ff9dd68a2b6748598b969f0bfd7b6d3961b299034a9feb4a954aebe0189a`

- `exp/runs/ensaio-20261217/malha/M4/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/runs/ensaio-20261217/malha/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/ensaio-20261217/malha/M4/LOGS/history.data` — SHA-256 `337d74a2850f1c81fa8b42d5065846e86e0678d799edf858ec06036ebc1599da`

## AST-20261217T105427-5079e9 — Desdobramento com amplitude livre · malha

**Registo:** 2026-12-17T10:54:27+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Distinguir a taxa média da forma prevista por M3 e M4.

**Método e parâmetros:** Otimização do espectro em 18 pares e 27 modos não radiais com componentes fixas ou fator de escala sideral positivo. Na referência, 100 pares de injeções com a mesma realização de ruído por par, máscara de quatro dias, 2 hipóteses por perfil.

**Resultado e limitações:** Ajustes terminados. Os testes de recuperação são condicionais ao modelo simétrico de picos. Não equivalem a observações independentes.

**Impacto no artigo:** A comparação física com parâmetros fixos é distinta de ajustar posteriormente a amplitude.

**Ficheiros no momento do registo:**

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/rotation.py` — SHA-256 `d3bfac0c51e179b71fd632300573f49bc4b8fbe060c36d871fd63090bef5329d`

- `exp/runs/ensaio-20261217/malha/M3/freqs_summary.txt` — SHA-256 `72b4955355b8e7f49d99713ac5ca7134d08225f6ce73209d12cb339eaae8cd1d`

- `exp/runs/ensaio-20261217/malha/M4/freqs_summary.txt` — SHA-256 `7d61a0e881a0171dcec140131d3f944b7156545b195473b1c06f86dbec45ce6f`

- `exp/runs/golf-l0i6iw58/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/runs/golf-l0i6iw58/obs/primary.npz` — SHA-256 `75666614bf55a5becae42617fb7aa3d19f45357ba8ba697e144f9f2d9222e4f5`

- `exp/runs/ensaio-20261217/resultados/rotation_malha.csv` — SHA-256 `572a62a57757cf556f4cac9a957ef865c88f36d1073efe5470fbacc9749f2888`

## AST-20261217T135716-aac4be — Passagem de contexto para Astra noutro computador

**Registo:** 2026-12-17T13:57:16+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Preservar a linha M1–M4 e retomar o caderno sem duplicar cálculos.

**Método e parâmetros:** Confronto dos registos, fontes do caderno, inputs.json e tabelas de referência e da campanha de 17 de dezembro.

**Resultado e limitações:** Criado meta/CONTEXTO_ASTRA.txt. Estado parcial sujeito a alterações concorrentes. Sem novas simulações nem teste na máquina de destino.

**Impacto no artigo:** Distingue o artigo de referência do caderno em curso. Sem revisão das secções científicas.

**Ficheiros no momento do registo:**

- `meta/CONTEXTO_ASTRA.txt` — SHA-256 `60a28b3b83e66c89e313f745331806a5a0b7295f6b91bf37cb3d077942266141`

- `meta/README.md` — SHA-256 `33469c4aeb911392e4ad594aa17ed9d1bbb989e8350c953d036c18a0a69d165e`

- `exp/README.md` — SHA-256 `0fdb9ad2cbfa8fa5b02920ad2b05d1f558cac68737d111ef72f93b7c9a04768d`

- `exp/study/models.csv` — SHA-256 `3a93621212ca3ab55bebe3e7cbc802f676f9cdc8991aac69dd5cbf5662956f44`

- `exp/analysis/hipoteses/make_book.py` — SHA-256 `345510fbfab046e087b5b6b321a1f057d9a0743187d281b4c15aec40e292e524`

- `exp/analysis/hipoteses/refine.py` — SHA-256 `ad32d99ef4d294d1968cefae62748f449fff9757971d9a0ddd0a0c891c32ecd3`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/structure.py` — SHA-256 `76b7b474cd890ab2047208e0566ae6394f219835e563dde4c7d1cfd2f72a969c`

- `exp/analysis/hipoteses/observed.py` — SHA-256 `87057093334bcf40275dfef65e03be45a91d8e49bd196abea40002b5301ff324`

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/runs/ensaio-20261217/resultados/mascaras.csv` — SHA-256 `d8bdba77bba45c97cd0e8f1cb7711bd76a65fd83fd33eb71f5603ad37986e447`

- `exp/runs/ensaio-20261217/resultados/incertezas.csv` — SHA-256 `4573cc5f405b14641464466c0c7f5dbd66b73c71486234fdbe5a4b9d3c19fb6f`

- `exp/runs/ensaio-20261217/resultados/rotation_malha.csv` — SHA-256 `572a62a57757cf556f4cac9a957ef865c88f36d1073efe5470fbacc9749f2888`

## AST-20261217T152719-9c5de2 — Regressão GOLF com versões Python diferentes

**Registo:** 2026-12-17T15:27:19+00:00 · **Tipo:** software · **Estado:** failed

**Motivo:** Testar a nova instalação sem alterar a referência.

**Método e parâmetros:** Python 3.14, NumPy 2.4.4 e SciPy 1.17.1. Comando verify e a tolerância original.

**Resultado e limitações:** 16 de 109 parâmetros ultrapassaram 1e-5 no primeiro ajuste. Desvio máximo de 4,88e-5 no vetor. Ambiente descartado para ciência e preservado separadamente.

**Impacto no artigo:** A discrepância do otimizador impede usar este ensaio como reprodução.

**Ficheiros no momento do registo:**

- `exp/analysis/study.py` — SHA-256 `b8e01110d0f6d8582155d2a8c847a37bd70b3f69432dac9b3eef0768a9eff05c`

- `exp/runs/verificacao-20261217/python.txt` — SHA-256 `56a46b7400c41f98e98624792e95cb8b11fa5b48e41d0e2534ab1f479cabaa68`

- `exp/runs/verificacao-20261217/verify.log` — SHA-256 `67659abbf35c22df49bd7e1823d9468560a72a63d9c65c0f765016f16d8277cf`

- `exp/observations/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

## AST-20261217T152719-39a18c — Instalação local do SDK ARM e ambiente Python de referência

**Registo:** 2026-12-17T15:27:19+00:00 · **Tipo:** software · **Estado:** completed

**Motivo:** Reproduzir os cálculos após a transferência dos dados para outro Mac.

**Método e parâmetros:** Pacote de Zenodo 20598224 com MD5 2e72f36face25328bfc5d8c11cfdd662 confirmado. pkgutil assinalou assinatura inválida. Extração local sem executar os scripts de instalação do pacote. Compilação de teste com gfortran 15.2.0. Python 3.9.6, NumPy 2.0.2, SciPy 1.13.1 e Matplotlib 3.9.4.

**Resultado e limitações:** O teste verify original terminou com sucesso sem alterar tolerâncias. O SDK local tem prioridade na ausência de ASTROLAB_SDK_DIR. MESA ainda por compilar.

**Impacto no artigo:** Mantêm-se os critérios da campanha original. Ainda sem nova evolução.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/mesa-env.before.sh` — SHA-256 `25fcda52276f9b4969536c2d8c39b3823576056f88b35771c91c2eda4148026e`

- `exp/mesa-env.sh` — SHA-256 `2d2c12b79947cecd5e8280bb0e71feead8b59d2c9530613a9fb0c569b25ac47d`

- `.local/mesasdk/bin/mesasdk_init.sh` — SHA-256 `1096a67389b8370234af18f1957973f9cd51b702bbb748d5daafb3f7c1fd4ce8`

- `/Users/teevian/Downloads/mesasdk-aarch64-macos-26.6.1.pkg` — SHA-256 `dbd3a528fc4cab4bfd99973c938e19956071b691da73d5f9fbf8dfe0afa0140a`

- `exp/requirements.txt` — SHA-256 `0a31b176702a608b08dba03874b636bc63c494dd51840ece77ad7e070629bd31`

- `exp/runs/verificacao-20261217/versions.txt` — SHA-256 `3a012124f6b6178834c28160bbd1328cf81e5a67bc8dfd05461a0ea93caf40af`

- `exp/runs/verificacao-20261217/verify39.log` — SHA-256 `936eed18e2a84e7740efd972c179eaa95cc48c776f9e75bbabd99c1814c7b3a3`

- `exp/study/SHA256SUMS` — SHA-256 `56e3db6fa0ce7e1696b245a04f65b0409eb3cc9ecd42a136108dd5d767dd3077`

## AST-20261217T152859-f1fbb7 — Nova campanha independente de M1 a M4 neste Mac

**Registo:** 2026-12-17T15:28:59+00:00 · **Tipo:** method · **Estado:** planned

**Motivo:** Reproduzir os quatro cálculos pedidos e completar os testes de resolução que ficaram incompletos.

**Método e parâmetros:** Construir os motores de estrutura e rotação. Duas threads por modelo de base. Controlos individuais com uma thread, malha 0,70 ou 0,55 e teto temporal 50 ou 12,5 Myr. GOLF recalculado em pasta separada.

**Resultado e limitações:** Configurados os caminhos de saída exclusivos. Nenhuma evolução nova concluída nesta fase.

**Impacto no artigo:** Verificar a estabilidade das comparações dentro de cada par. Variação entre duas resoluções não prova convergência.

**Ficheiros no momento do registo:**

- `exp/analysis/hipoteses/campaign.py` — SHA-256 `ea2a6f57cee87e3d5deacb2783a711e1b1f22b260c08b83f46ca18ce14d352ea`

- `exp/analysis/hipoteses/refine.py` — SHA-256 `ad32d99ef4d294d1968cefae62748f449fff9757971d9a0ddd0a0c891c32ecd3`

- `exp/analysis/study.py` — SHA-256 `b8e01110d0f6d8582155d2a8c847a37bd70b3f69432dac9b3eef0768a9eff05c`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/models/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/models/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/models/M3/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `exp/models/M4/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `exp/models/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/models/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/models/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/models/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/engine/precursor/solar.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

## AST-20261217T153253-d610e6 — Astrolab · golf

**Registo:** 2026-12-17T15:32:53+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Verificar ou reproduzir o estudo consolidado.

**Método e parâmetros:** golf em exp/runs/golf-t2yv3pt9

**Resultado e limitações:** Execução concluída em diretório novo.

**Impacto no artigo:** A referência do artigo mantém-se congelada até revisão.

**Ficheiros no momento do registo:**

- `exp/study/SHA256SUMS` — SHA-256 `56e3db6fa0ce7e1696b245a04f65b0409eb3cc9ecd42a136108dd5d767dd3077`

- `exp/analysis/acoustic.py` — SHA-256 `7ca12a157baa23c29d0dc0ca61c829dc3c05de7e6adffffd4b00159369970db0`

- `exp/analysis/article_check.py` — SHA-256 `72218e83b44fa7de4092136dcdf202356e58e9ae9b72478bd61c95e79340d302`

- `exp/analysis/article_figures.py` — SHA-256 `da0a6e0e5cea8ccdc8716699a53975fbab90157b5d02f8a8d8e7331b0997a9e3`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/compare_solar.py` — SHA-256 `9e0f0ea49ef11bc71d816a852089058ca71b22541c107f79e0845cf604bad19e`

- `exp/analysis/diagnostics.py` — SHA-256 `8709796f789a6f297eec501a533dd4e73c971af3420a97a8921c012cdef56cee`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/inject.py` — SHA-256 `bf2e66179ce02499db45c6196300f50f441afedab4aa157cd38d17534bf257eb`

- `exp/analysis/manifest.py` — SHA-256 `0fb89f614a49cb0ce162bb70978ac4fce67a96ebaec95669f4daf8ed75c7a342`

- `exp/analysis/observations.py` — SHA-256 `59a0ea3dcd5ca9455df6979f42858c24de4452ab06414e60909e423b324cda5d`

- `exp/analysis/paths.py` — SHA-256 `eddb5c5d16507dabe5b1863ec6220077f41fef071fe26443b1cc197a49aa26bd`

- `exp/analysis/study.py` — SHA-256 `b8e01110d0f6d8582155d2a8c847a37bd70b3f69432dac9b3eef0768a9eff05c`

- `exp/runs/golf-t2yv3pt9/obs/common.csv` — SHA-256 `5e9a2519af8b4627d8b9d3f94f0099851febdb23ac65b3164e80b205aaa33394`

- `exp/runs/golf-t2yv3pt9/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/runs/golf-t2yv3pt9/obs/days.csv` — SHA-256 `998d7cafa054a9557fc837b770700b0c05dd3f4c8f8e4c5640f8d8235fcf3e01`

- `exp/runs/golf-t2yv3pt9/obs/audit.csv` — SHA-256 `6cb85c9cebbb637b00007092e6080243ef839a379066ec21470823b0d5c974de`

- `exp/runs/golf-t2yv3pt9/obs/fits.csv` — SHA-256 `77147cc5ba61705d9fbed973348d10301d7c3d0ed79143db9b65076eb94514d4`

- `exp/runs/golf-t2yv3pt9/obs/catalog.csv` — SHA-256 `cdab824a89c7d6753ae27b0bb45726799d5511113b58fbb6f04cb19e2cebde93`

- `exp/runs/golf-t2yv3pt9/obs/mc.csv` — SHA-256 `750090a5d56612000ec2084b6fa56565c15dfd86a3ee71294b3cedfe3ee20bfb`

## AST-20261217T153335-708eb9 — GOLF · autocorrelação, exclusões, larguras e graus

**Registo:** 2026-12-17T15:33:35+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Testar a robustez das medições e da identificação da rotação.

**Método e parâmetros:** GOLF C1–PM2, catálogos novos. FFT, 43 cortes, covariância de 300 recuperações, autocorrelação 2–3,5 mHz; 150 simulações com taxa única de 400 nHz.

**Resultado e limitações:** Testes terminados. As ordenadas de potência são correlacionadas pela janela e as contagens condicionais ao modelo de picos.

**Impacto no artigo:** Separar seleção de canal, medição dos centros, erro estatístico e sensibilidade às larguras.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/observation.py` — SHA-256 `95cf1cbd889df40f732469409c8aec6fe8a2f8f93fa1cac7c412f1b59f629898`

- `exp/analysis/hipoteses/rotation.py` — SHA-256 `d3bfac0c51e179b71fd632300573f49bc4b8fbe060c36d871fd63090bef5329d`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/runs/golf-t2yv3pt9/obs/audit.csv` — SHA-256 `6cb85c9cebbb637b00007092e6080243ef839a379066ec21470823b0d5c974de`

- `exp/runs/golf-t2yv3pt9/obs/catalog.csv` — SHA-256 `cdab824a89c7d6753ae27b0bb45726799d5511113b58fbb6f04cb19e2cebde93`

- `exp/runs/golf-t2yv3pt9/obs/common.csv` — SHA-256 `5e9a2519af8b4627d8b9d3f94f0099851febdb23ac65b3164e80b205aaa33394`

- `exp/runs/golf-t2yv3pt9/obs/days.csv` — SHA-256 `998d7cafa054a9557fc837b770700b0c05dd3f4c8f8e4c5640f8d8235fcf3e01`

- `exp/runs/golf-t2yv3pt9/obs/fits.csv` — SHA-256 `77147cc5ba61705d9fbed973348d10301d7c3d0ed79143db9b65076eb94514d4`

- `exp/runs/golf-t2yv3pt9/obs/mc.csv` — SHA-256 `750090a5d56612000ec2084b6fa56565c15dfd86a3ee71294b3cedfe3ee20bfb`

- `exp/runs/golf-t2yv3pt9/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/runs/golf-t2yv3pt9/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/runs/golf-t2yv3pt9/obs/primary.npz` — SHA-256 `75666614bf55a5becae42617fb7aa3d19f45357ba8ba697e144f9f2d9222e4f5`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `exp/runs/verificacao-20261217/resultados/mascaras.csv` — SHA-256 `d8bdba77bba45c97cd0e8f1cb7711bd76a65fd83fd33eb71f5603ad37986e447`

- `exp/runs/verificacao-20261217/resultados/correlation.csv` — SHA-256 `3ce6e59aef446655c6b74142c96be55ec98b2d3cee521646c56f4f570add04c8`

- `exp/runs/verificacao-20261217/resultados/covariance.csv` — SHA-256 `664616796b1b6647ae73b98364b8bf20a9e6b55bb3cba92385518ddab02d0961`

- `exp/runs/verificacao-20261217/resultados/intervalos.csv` — SHA-256 `5f27309592fccc350e2356918815523c9c80c9d3b3b3d8d1bf13dfb77f3a2bfe`

- `exp/runs/verificacao-20261217/resultados/acf.csv` — SHA-256 `4d4e635f88b4efb666f9892feb48f529cf1f3474ac8c8edbee9311aa1000d679`

- `exp/runs/verificacao-20261217/resultados/picos_acf.csv` — SHA-256 `5eecec279f78893b60dfa4971b56a93bc54b895a212dffe0cc0443ba86d25973`

- `exp/runs/verificacao-20261217/resultados/larguras.csv` — SHA-256 `adb374fc09c8ead87988302bb6c70024b3c1be0429d6f25a83f27ec8514205d2`

- `exp/runs/verificacao-20261217/resultados/graus.csv` — SHA-256 `6ba48717b1e30fc7ab35251322571871a929f01b55845b64b92129ea23e12705`

## AST-20261217T153336-073771 — Preparação do caderno e dos testes complementares

**Registo:** 2026-12-17T15:33:36+00:00 · **Tipo:** software · **Estado:** completed

**Motivo:** Tornar reproduzível o livro de hipóteses, incorporar as páginas 10 a 27 e testar a identificação a três perfis e o efeito nos oito intervalos.

**Método e parâmetros:** Ligar o módulo more ao gerador, duas colunas para física e método, português e classe de 10 pontos com corpo explícito. Usar o SDK extraído no projeto no instalador. Acrescentar extended.py e validation.py.

**Resultado e limitações:** Prova preliminar de 27 páginas compilada por Tectonic sobre a campanha anterior. As páginas de resolução e os novos testes estão preparados. Resultados da repetição por verificar.

**Impacto no artigo:** Caderno independente do artigo principal. A prova de paginação não é uma nova simulação.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/book.before.py` — SHA-256 `c6cc9f2bf989cff3970c3d6ced47ffbef392dd57f4b2e48d175a42dba6d363b7`

- `exp/runs/verificacao-20261217/make_book.before.py` — SHA-256 `345510fbfab046e087b5b6b321a1f057d9a0743187d281b4c15aec40e292e524`

- `exp/runs/verificacao-20261217/mesa-env.before.sh` — SHA-256 `25fcda52276f9b4969536c2d8c39b3823576056f88b35771c91c2eda4148026e`

- `exp/runs/verificacao-20261217/more.before.py` — SHA-256 `7bed65da5aa5c8e55e678494b662024d6fd635da5427ad565d4d55a546a81cef`

- `exp/runs/verificacao-20261217/setup-mesa.before.sh` — SHA-256 `2a94b583c15056caafe339b52df2c5dc7989d268b8be7738a17dcfc7fe8ae1c2`

- `exp/runs/verificacao-20261217/observed.py` — SHA-256 `87057093334bcf40275dfef65e03be45a91d8e49bd196abea40002b5301ff324`

- `exp/runs/verificacao-20261217/structure.py` — SHA-256 `76b7b474cd890ab2047208e0566ae6394f219835e563dde4c7d1cfd2f72a969c`

- `exp/scripts/setup-mesa.sh` — SHA-256 `0460ee6092b08a11a944be1a2c6b6cd8b0c9aec1de66ce1957b810592eb411a3`

- `exp/analysis/hipoteses/more.py` — SHA-256 `7f619d4b7f4d3522b3ea98553f9d89e759248e2ae42d5813b9542800486fea68`

- `exp/analysis/hipoteses/make_book.py` — SHA-256 `46ff14fee596780067827e9ed46e55c312536419e2678010bae24c4835316c87`

- `exp/analysis/hipoteses/book.py` — SHA-256 `96995d9a679eb905fa07038e9568e77cadbd32cbacd2847151e42bbaed832b59`

- `exp/analysis/hipoteses/structure.py` — SHA-256 `1e4e5aa8ffd375b30e5b07ccac3a43b29168e3df963bd2897493ea2ee92e5617`

- `exp/analysis/hipoteses/observed.py` — SHA-256 `25a900f967a7c5951c99162405819a73895167b2fb91e04eed3a98aa5e259273`

- `exp/analysis/hipoteses/extended.py` — SHA-256 `10a9a561187699d3696e9d681350c55c4b5a2d310216259f42af906f484fbd77`

- `exp/analysis/hipoteses/validation.py` — SHA-256 `f4cd4c93d40861451786f92a745ddc2b5222e1af07c04690f6c92c81625cc331`

- `exp/analysis/hipoteses/equations.py` — SHA-256 `083e83d07355faed0f165f6d4c2b26907b42049c140e897e7cfae64e2668eb75`

- `exp/runs/ensaio-20261217/qa-DdP3/book/indice.csv` — SHA-256 `b9a5dd703f02ecd95d27698db71c419e5a173270478401a4e4b2a26bb47ce93d`

- `meta/report/main.tex` — SHA-256 `cc95e7802386e4355e4096737419f655efe2420672dbf4b60527b009b95a37e2`

## AST-20261217T153439-b29c44 — Critérios para aceitar os perfis e espectros do caderno

**Registo:** 2026-12-17T15:34:39+00:00 · **Tipo:** method · **Estado:** planned

**Motivo:** Impedir que uma execução parcial seja incluída e verificar se os cálculos transferidos são reprodutíveis.

**Método e parâmetros:** Verificação das 12 variantes, idades finais, massas, históricos e modos únicos, precursor, hashes GOLF e entradas alteradas. Limite de 1e-6 microHz na comparação dos catálogos de base com a campanha anterior.

**Resultado e limitações:** Rotina de auditoria preparada. Aplicação pendente das execuções.

**Impacto no artigo:** Associar as grandezas publicadas à sua execução exata.

**Ficheiros no momento do registo:**

- `exp/analysis/hipoteses/audit_run.py` — SHA-256 `7444e81758bab62056cd3a5b2986c3ce91a46ebfdd47979c619201602996c363`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/runs/ensaio-20261217/inputs.json` — SHA-256 `231d806fabb5fca64b5a400d01e69f07a9e408c2607402ded225fc42533d762d`

- `exp/runs/verificacao-20261217/versions.txt` — SHA-256 `3a012124f6b6178834c28160bbd1328cf81e5a67bc8dfd05461a0ea93caf40af`

## AST-20261217T154425-803acb — MESA r24.08.1 e GYRE 7.2.1 compilados localmente

**Registo:** 2026-12-17T15:44:25+00:00 · **Tipo:** software · **Estado:** completed

**Motivo:** Instalar as versões do estudo e permitir novas evoluções.

**Método e parâmetros:** Descarga do arquivo oficial Zenodo 13353788. MD5 75418c76ad48783cdb8a2cfdc8be020f confirmado. SDK ARM 26.6.1 local. Instalação MESA com OMP_NUM_THREADS=5 e testes ativos, seguida de make -j4 install FRONTENDS=yes TOOLS=no IFACES=yes no GYRE.

**Resultado e limitações:** Instalador confirmou sucesso. Executável GYRE criado. O lançador encontra ambos. Avisos de rpath duplicado e limitação de sysctl no ambiente. Não se alterou a instalação global.

**Impacto no artigo:** Versões Fortran mantidas. Apenas os novos registos de evolução comprovam o funcionamento com as quatro configurações.

**Ficheiros no momento do registo:**

- `/Users/teevian/Downloads/mesa-24.08.1.zip` — SHA-256 `bd4a18c6f166c33de093f123960cc9805caf3ac23878cebfaba8baedda6818d6`

- `exp/.local/mesa-24.08.1/data/version_number` — SHA-256 `402c72c799259553d1ec81ee0cbfc64b28e1d176e7bc22bbd8409dcb07796aea`

- `exp/.local/mesa-24.08.1/install` — SHA-256 `d1f71854dbe41c0441e27a5b86f68140f1987c30f325e9b790ec80db9f4db6c0`

- `exp/.local/mesa-24.08.1/gyre/gyre-7.2.1.tar.gz` — SHA-256 `2d7c1742c662cf47e640edae588857b1835262b87101bc9e6333e38085816573`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/runs/verificacao-20261217/mesa-install.log` — SHA-256 `7e5a6767c1b1b3ce75b5279e7ff42ae19e17d94f006fce94f36d575345d46fb4`

- `exp/runs/verificacao-20261217/gyre-install.log` — SHA-256 `f60a9c1755c973b73c775b0a5b5cc548229352bec7ed1ee885f11dfb39225c0f`

- `exp/mesa-env.sh` — SHA-256 `2d2c12b79947cecd5e8280bb0e71feead8b59d2c9530613a9fb0c569b25ac47d`

## AST-20261217T160104-b4bb4c — M3 · repetição MESA e GYRE

**Registo:** 2026-12-17T16:01:04+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Repetir a evolução na instalação local e testar a identidade dos modos.

**Método e parâmetros:** Parâmetros calibrados em exp/models. Duas threads por evolução. M3 e M4 retomam o mesmo precursor. Comparar ordens, graus e valores dos catálogos com study.simulate.

**Resultado e limitações:** completed em 1012.5 s. Sem nova calibração. Pasta runs/verificacao-20261217/base/M3.

**Impacto no artigo:** A análise quantitativa usa apenas modelos que passam o controlo de idade, massa e catálogo.

**Ficheiros no momento do registo:**

- `exp/analysis/hipoteses/campaign.py` — SHA-256 `ea2a6f57cee87e3d5deacb2783a711e1b1f22b260c08b83f46ca18ce14d352ea`

- `exp/analysis/study.py` — SHA-256 `b8e01110d0f6d8582155d2a8c847a37bd70b3f69432dac9b3eef0768a9eff05c`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/runs/verificacao-20261217/base/rotation/star` — SHA-256 `2c6eadcda50be11602eecddcc75603d308419e3cbbdf2ae7cb8a24c2ff36080f`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/runs/verificacao-20261217/base/rotation/build.log` — SHA-256 `b6aea0ecaa10584e6a9883bc9b4bf9a6b4bbec8dc512cf2c60c729ea726fb5d3`

- `exp/runs/verificacao-20261217/base/rotation/src/run.f90` — SHA-256 `d8b483c547cc56c5017fc60c10341c02e4ffa9b4942dc88175fb5968d2a2fe45`

- `exp/runs/verificacao-20261217/base/rotation/src/run_star_extras.f90` — SHA-256 `21928ab29ba748ce3b0c2a3418fea3b60faf05b40f1db23add1f403213f880cf`

- `exp/runs/verificacao-20261217/base/rotation/make/makefile` — SHA-256 `29ed80223a674f99a2c8198f5d945b87942ff0bd6a874312d41318984705dd31`

- `exp/models/M3/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/models/M3/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/models/M3/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `exp/models/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/models/M3/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/models/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/base/M3/solar.mod` — SHA-256 `105bc2c5f85a618bbff6ef47ef613d3836129d98074e1772a78823be374cb2d1`

- `exp/runs/verificacao-20261217/base/M3/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/runs/verificacao-20261217/base/M3/run.log` — SHA-256 `f6d73f2d3e7ea364e6ff8afe8b018a096e960fbd2965aecb70fca17ad04c5a56`

- `exp/runs/verificacao-20261217/base/M3/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/runs/verificacao-20261217/base/M3/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

- `exp/runs/verificacao-20261217/base/M3/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `exp/runs/verificacao-20261217/base/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/verificacao-20261217/base/M3/solar.profile` — SHA-256 `b4910bdf75e50a04bf234dae506c54c38ce571d33097fd0ff28fba8609823dcb`

- `exp/runs/verificacao-20261217/base/M3/gyre.log` — SHA-256 `658a034c0d330b9ca6e8ddc9bc3784bebdd1821b67f0dda2f5bf24938e47e948`

- `exp/runs/verificacao-20261217/base/M3/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/runs/verificacao-20261217/base/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/base/M3/LOGS/history.data` — SHA-256 `9791de6a65273a61fb9965d188b36de8ff3b329d981563a38e3aa0670d32ea55`

## AST-20261217T160105-07f9c5 — M4 · repetição MESA e GYRE

**Registo:** 2026-12-17T16:01:05+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Repetir a evolução na instalação local e testar a identidade dos modos.

**Método e parâmetros:** Parâmetros calibrados em exp/models. Duas threads por evolução. M3 e M4 retomam o mesmo precursor. Comparar ordens, graus e valores dos catálogos com study.simulate.

**Resultado e limitações:** completed em 1013.8 s. Sem nova calibração. Pasta runs/verificacao-20261217/base/M4.

**Impacto no artigo:** A análise quantitativa usa apenas modelos que passam o controlo de idade, massa e catálogo.

**Ficheiros no momento do registo:**

- `exp/analysis/hipoteses/campaign.py` — SHA-256 `ea2a6f57cee87e3d5deacb2783a711e1b1f22b260c08b83f46ca18ce14d352ea`

- `exp/analysis/study.py` — SHA-256 `b8e01110d0f6d8582155d2a8c847a37bd70b3f69432dac9b3eef0768a9eff05c`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/runs/verificacao-20261217/base/rotation/star` — SHA-256 `2c6eadcda50be11602eecddcc75603d308419e3cbbdf2ae7cb8a24c2ff36080f`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/runs/verificacao-20261217/base/rotation/build.log` — SHA-256 `b6aea0ecaa10584e6a9883bc9b4bf9a6b4bbec8dc512cf2c60c729ea726fb5d3`

- `exp/runs/verificacao-20261217/base/rotation/src/run.f90` — SHA-256 `d8b483c547cc56c5017fc60c10341c02e4ffa9b4942dc88175fb5968d2a2fe45`

- `exp/runs/verificacao-20261217/base/rotation/src/run_star_extras.f90` — SHA-256 `21928ab29ba748ce3b0c2a3418fea3b60faf05b40f1db23add1f403213f880cf`

- `exp/runs/verificacao-20261217/base/rotation/make/makefile` — SHA-256 `29ed80223a674f99a2c8198f5d945b87942ff0bd6a874312d41318984705dd31`

- `exp/models/M4/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/models/M4/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/models/M4/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `exp/models/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/models/M4/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/models/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/base/M4/solar.mod` — SHA-256 `fe92cef85e7cf386e4311621bfb4ea2f7612200356ac8a6995036733a254d2df`

- `exp/runs/verificacao-20261217/base/M4/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/runs/verificacao-20261217/base/M4/run.log` — SHA-256 `c83164fc98a673076dc7de95613b1673b293da50f02e08ecfef01e04676ff249`

- `exp/runs/verificacao-20261217/base/M4/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/runs/verificacao-20261217/base/M4/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

- `exp/runs/verificacao-20261217/base/M4/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `exp/runs/verificacao-20261217/base/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/runs/verificacao-20261217/base/M4/solar.profile` — SHA-256 `708af53db78faabfd55e8ec29f02d75660bb73d001a1ca3e81e6da9e52a28fdd`

- `exp/runs/verificacao-20261217/base/M4/gyre.log` — SHA-256 `4c0ae7c5c0495728fdfe52b0460e6aa203172ba8bf78086030ad34d89d6999ce`

- `exp/runs/verificacao-20261217/base/M4/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/runs/verificacao-20261217/base/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/base/M4/LOGS/history.data` — SHA-256 `94dd79d7aa6625b125f8a7209f0268fd1d83577692530ce62e7595c6df843e3e`

## AST-20261217T160246-459e85 — GYRE · M4 · modos p e g

**Registo:** 2026-12-17T16:02:46+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Comparar grelhas, inércias e modos de gravidade em estruturas atuais.

**Método e parâmetros:** Banda p de 1550 a 4100 microHz com 1000 pontos. Banda g dipolar de 25 a 110 microHz em grelha inversa. M1 também com rotação imposta uniforme e com degrau a 0,08 R.

**Resultado e limitações:** Catálogos completos nas ordens selecionadas. O desdobramento é perturbativo. A perturbação em M1 não altera o equilíbrio.

**Impacto no artigo:** As frequências g são previsões, sem identificação observacional.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/spectra.py` — SHA-256 `40ae67bc6c23e29a2df9ae0e4ac8181c9641e0c5196c67f86620773db272fe84`

- `exp/runs/verificacao-20261217/base/M4/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

- `exp/runs/verificacao-20261217/base/M4/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `exp/controls/core/pNrigid/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/controls/core/gNrigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/verificacao-20261217/spectra/M4/g_normal/freqs_summary.txt` — SHA-256 `1948e7bba1e3849799b682b1671bf1ca2eb898b6742e1b33b874f52849904bc2`

- `exp/runs/verificacao-20261217/spectra/M4/g_normal/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/verificacao-20261217/spectra/M4/g_normal/gyre.log` — SHA-256 `adb7b5f6d5f580cbe5eeefc87281d9632e0a97b9408813fb80c9f6ddb131c7f4`

- `exp/runs/verificacao-20261217/spectra/M4/g_normal/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

- `exp/runs/verificacao-20261217/spectra/M4/p_normal/freqs_summary.txt` — SHA-256 `e1a560add5a2cbc7eb5cfc6a60ed989c0cbaf8cd3ab25d281942215c34db7f38`

- `exp/runs/verificacao-20261217/spectra/M4/p_normal/gyre.in` — SHA-256 `851b12987f24b8e8e80c2bfb7a1e84e55ebe052afbb4e5a2f1c1ab793680049f`

- `exp/runs/verificacao-20261217/spectra/M4/p_normal/gyre.log` — SHA-256 `31297a8dbe824462ae649619a408110612b1102d9d669ef695c889801e0bbfb3`

- `exp/runs/verificacao-20261217/spectra/M4/p_normal/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

## AST-20261217T160247-33e3bd — GYRE · M3 · modos p e g

**Registo:** 2026-12-17T16:02:47+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Comparar grelhas, inércias e modos de gravidade em estruturas atuais.

**Método e parâmetros:** Banda p de 1550 a 4100 microHz com 1000 pontos. Banda g dipolar de 25 a 110 microHz em grelha inversa. M1 também com rotação imposta uniforme e com degrau a 0,08 R.

**Resultado e limitações:** Catálogos completos nas ordens selecionadas. O desdobramento é perturbativo. A perturbação em M1 não altera o equilíbrio.

**Impacto no artigo:** As frequências g são previsões, sem identificação observacional.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/spectra.py` — SHA-256 `40ae67bc6c23e29a2df9ae0e4ac8181c9641e0c5196c67f86620773db272fe84`

- `exp/runs/verificacao-20261217/base/M3/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

- `exp/runs/verificacao-20261217/base/M3/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `exp/controls/core/pNrigid/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/controls/core/gNrigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/verificacao-20261217/spectra/M3/g_normal/freqs_summary.txt` — SHA-256 `4e03540f227eaab686cf2b1988e6db0e70f52724b970725a598ecd6190479cdd`

- `exp/runs/verificacao-20261217/spectra/M3/g_normal/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/verificacao-20261217/spectra/M3/g_normal/gyre.log` — SHA-256 `02dfd8d1af6531d5e425e4a11cb96215e6ed78959aef9b9d6e83d9dfc6ab3ce9`

- `exp/runs/verificacao-20261217/spectra/M3/g_normal/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

- `exp/runs/verificacao-20261217/spectra/M3/p_normal/freqs_summary.txt` — SHA-256 `ab7f73f5136482a870f8b289b6674a9679958d2d8703badaa77a5b48f95fc726`

- `exp/runs/verificacao-20261217/spectra/M3/p_normal/gyre.in` — SHA-256 `851b12987f24b8e8e80c2bfb7a1e84e55ebe052afbb4e5a2f1c1ab793680049f`

- `exp/runs/verificacao-20261217/spectra/M3/p_normal/gyre.log` — SHA-256 `a52acb76fd44593310f672918bd8202d21f79dc858132e5ba2468f66bce832f3`

- `exp/runs/verificacao-20261217/spectra/M3/p_normal/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

## AST-20261217T160459-77e559 — Desdobramento com amplitude livre · base

**Registo:** 2026-12-17T16:04:59+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Distinguir a taxa média da forma prevista por M3 e M4.

**Método e parâmetros:** Otimização do espectro em 18 pares e 27 modos não radiais com componentes fixas ou fator de escala sideral positivo. Na referência, 100 pares de injeções com a mesma realização de ruído por par, máscara de quatro dias, 2 hipóteses por perfil.

**Resultado e limitações:** Ajustes terminados. Os testes de recuperação são condicionais ao modelo simétrico de picos. Não equivalem a observações independentes.

**Impacto no artigo:** A comparação física com parâmetros fixos é distinta de ajustar posteriormente a amplitude.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/rotation.py` — SHA-256 `d3bfac0c51e179b71fd632300573f49bc4b8fbe060c36d871fd63090bef5329d`

- `exp/runs/verificacao-20261217/base/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/verificacao-20261217/base/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/runs/golf-t2yv3pt9/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/runs/golf-t2yv3pt9/obs/primary.npz` — SHA-256 `75666614bf55a5becae42617fb7aa3d19f45357ba8ba697e144f9f2d9222e4f5`

- `exp/runs/verificacao-20261217/resultados/rotation_base.csv` — SHA-256 `dd923cd80f9cf126416de7a8493bd0146f6f3cfceb4b1c0f7fbe492d0f509ac8`

- `exp/runs/verificacao-20261217/resultados/injections.csv` — SHA-256 `c811895f8b584f8796cfa817a2613e2310eee7869af45193a721b1ca40181e32`

## AST-20261217T160555-86ff98 — M1 · repetição MESA e GYRE

**Registo:** 2026-12-17T16:05:55+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Repetir a evolução na instalação local e testar a identidade dos modos.

**Método e parâmetros:** Parâmetros calibrados em exp/models. Duas threads por evolução. M3 e M4 retomam o mesmo precursor. Comparar ordens, graus e valores dos catálogos com study.simulate.

**Resultado e limitações:** completed em 1303.9 s. Sem nova calibração. Pasta runs/verificacao-20261217/base/M1.

**Impacto no artigo:** A análise quantitativa usa apenas modelos que passam o controlo de idade, massa e catálogo.

**Ficheiros no momento do registo:**

- `exp/analysis/hipoteses/campaign.py` — SHA-256 `ea2a6f57cee87e3d5deacb2783a711e1b1f22b260c08b83f46ca18ce14d352ea`

- `exp/analysis/study.py` — SHA-256 `b8e01110d0f6d8582155d2a8c847a37bd70b3f69432dac9b3eef0768a9eff05c`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/runs/verificacao-20261217/base/structure/build.log` — SHA-256 `b6aea0ecaa10584e6a9883bc9b4bf9a6b4bbec8dc512cf2c60c729ea726fb5d3`

- `exp/runs/verificacao-20261217/base/structure/src/run.f90` — SHA-256 `d8b483c547cc56c5017fc60c10341c02e4ffa9b4942dc88175fb5968d2a2fe45`

- `exp/runs/verificacao-20261217/base/structure/src/run_star_extras.f90` — SHA-256 `e57dcd4ba55ac0c52722614bbfdc6848fe5f05426f60251e42d892c0df5c2583`

- `exp/runs/verificacao-20261217/base/structure/make/makefile` — SHA-256 `23f0b6d245a3f23eca560175d70a9280e9235ad0b8c9d54d3483bcca3954bcfe`

- `exp/models/M1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/models/M1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/models/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/models/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/models/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/base/M1/solar.mod` — SHA-256 `5c68c09615f04d1dc70267732a151e6deb738b0d083cc973450614ca22654dcf`

- `exp/runs/verificacao-20261217/base/M1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/verificacao-20261217/base/M1/run.log` — SHA-256 `f1210189358152a327cd764ee8bd79d2db0eb1a2374173b514222069908fcfa3`

- `exp/runs/verificacao-20261217/base/M1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/verificacao-20261217/base/M1/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/runs/verificacao-20261217/base/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/runs/verificacao-20261217/base/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/runs/verificacao-20261217/base/M1/solar.profile` — SHA-256 `e70aa5cbc0c04b7953f7213157b55510ba886c4bb3bd47c647fff0614c4256ad`

- `exp/runs/verificacao-20261217/base/M1/gyre.log` — SHA-256 `3b14466223a659f94561dcdd77a07b64a9f6098e2091a91a32840e6d336c6988`

- `exp/runs/verificacao-20261217/base/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/base/M1/LOGS/history.data` — SHA-256 `0786693e0454ab3be60ee0345f6614b34285d63fe1bbb1ef792edd9d91ebe489`

## AST-20261217T160608-e3aa0f — M2 · repetição MESA e GYRE

**Registo:** 2026-12-17T16:06:08+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Repetir a evolução na instalação local e testar a identidade dos modos.

**Método e parâmetros:** Parâmetros calibrados em exp/models. Duas threads por evolução. M3 e M4 retomam o mesmo precursor. Comparar ordens, graus e valores dos catálogos com study.simulate.

**Resultado e limitações:** completed em 1316.4 s. Sem nova calibração. Pasta runs/verificacao-20261217/base/M2.

**Impacto no artigo:** A análise quantitativa usa apenas modelos que passam o controlo de idade, massa e catálogo.

**Ficheiros no momento do registo:**

- `exp/analysis/hipoteses/campaign.py` — SHA-256 `ea2a6f57cee87e3d5deacb2783a711e1b1f22b260c08b83f46ca18ce14d352ea`

- `exp/analysis/study.py` — SHA-256 `b8e01110d0f6d8582155d2a8c847a37bd70b3f69432dac9b3eef0768a9eff05c`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/runs/verificacao-20261217/base/structure/build.log` — SHA-256 `b6aea0ecaa10584e6a9883bc9b4bf9a6b4bbec8dc512cf2c60c729ea726fb5d3`

- `exp/runs/verificacao-20261217/base/structure/src/run.f90` — SHA-256 `d8b483c547cc56c5017fc60c10341c02e4ffa9b4942dc88175fb5968d2a2fe45`

- `exp/runs/verificacao-20261217/base/structure/src/run_star_extras.f90` — SHA-256 `e57dcd4ba55ac0c52722614bbfdc6848fe5f05426f60251e42d892c0df5c2583`

- `exp/runs/verificacao-20261217/base/structure/make/makefile` — SHA-256 `23f0b6d245a3f23eca560175d70a9280e9235ad0b8c9d54d3483bcca3954bcfe`

- `exp/models/M2/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/models/M2/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/models/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/models/M2/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/models/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/base/M2/solar.mod` — SHA-256 `92e2a465fa022f6465d490b7f9ffc60ebc8b69464c3e2e86bc8eb61bd5acd672`

- `exp/runs/verificacao-20261217/base/M2/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/verificacao-20261217/base/M2/run.log` — SHA-256 `ad5f6166a38787a5973431c11e9d90b0f34109e70b88cdfec00a0a3f37d013c0`

- `exp/runs/verificacao-20261217/base/M2/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/verificacao-20261217/base/M2/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/runs/verificacao-20261217/base/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/runs/verificacao-20261217/base/M2/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/runs/verificacao-20261217/base/M2/solar.profile` — SHA-256 `8ebb8753d47a1f5d4aa1fdd1849a211f150f9477294a485d0883cde36df3407e`

- `exp/runs/verificacao-20261217/base/M2/gyre.log` — SHA-256 `a68466a7ea008ba66c8a60f6926905f8ede05bd12d116791d05dd437fa831424`

- `exp/runs/verificacao-20261217/base/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/base/M2/LOGS/history.data` — SHA-256 `a1771f2dbd9a66f74252c44a05bed0cdb3144e63d729b3b114ae72fc09a2b8de`

## AST-20261217T160824-78a0e1 — GYRE · M2 · modos p e g

**Registo:** 2026-12-17T16:08:24+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Comparar grelhas, inércias e modos de gravidade em estruturas atuais.

**Método e parâmetros:** Banda p de 1550 a 4100 microHz com 1000 pontos. Banda g dipolar de 25 a 110 microHz em grelha inversa. M1 também com rotação imposta uniforme e com degrau a 0,08 R.

**Resultado e limitações:** Catálogos completos nas ordens selecionadas. O desdobramento é perturbativo. A perturbação em M1 não altera o equilíbrio.

**Impacto no artigo:** As frequências g são previsões, sem identificação observacional.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/spectra.py` — SHA-256 `40ae67bc6c23e29a2df9ae0e4ac8181c9641e0c5196c67f86620773db272fe84`

- `exp/runs/verificacao-20261217/base/M2/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/runs/verificacao-20261217/base/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/controls/core/pNrigid/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/controls/core/gNrigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/verificacao-20261217/spectra/M2/g_normal/freqs_summary.txt` — SHA-256 `7b6664ea5e9badbb34d02a9f68b85e897f47f923c110d8a20383eb83526fd342`

- `exp/runs/verificacao-20261217/spectra/M2/g_normal/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/verificacao-20261217/spectra/M2/g_normal/gyre.log` — SHA-256 `a8ff2bf28edbd7482eb427c08bdf7a8b1c59024519c0e5e2f15e5f11ed58c677`

- `exp/runs/verificacao-20261217/spectra/M2/g_normal/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/runs/verificacao-20261217/spectra/M2/p_normal/freqs_summary.txt` — SHA-256 `85d6a76a7d478697ffa97286f39aea4d22fbd6a52d6964355e0ed84c1a1a9aec`

- `exp/runs/verificacao-20261217/spectra/M2/p_normal/gyre.in` — SHA-256 `851b12987f24b8e8e80c2bfb7a1e84e55ebe052afbb4e5a2f1c1ab793680049f`

- `exp/runs/verificacao-20261217/spectra/M2/p_normal/gyre.log` — SHA-256 `54db2dafed98cf2b3caecdcaf39d1982503b636b958a930585156f2cf6852542`

- `exp/runs/verificacao-20261217/spectra/M2/p_normal/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

## AST-20261217T161042-219857 — Experiência com desdobramento médio igual

**Registo:** 2026-12-17T16:10:42+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Isolar a capacidade de distinguir a forma dos desdobramentos eliminando o contraste de amplitude entre M3 e M4.

**Método e parâmetros:** 200 vetores de ruído comuns por triplo. Mesma média sinódica de referência, diferentes deslocamentos por modo, perfis simétricos comuns, máscara e ajuste de escala sideral livre. Incluir também sinal uniforme.

**Resultado e limitações:** 600 espectros. Mesmos centros, larguras e amplitudes estimados no GOLF. As contagens entre hipóteses são emparelhadas, sem independência entre perfis.

**Impacto no artigo:** Avaliar o poder discriminante dos 183 dias sob este modelo de ruído. Não é uma taxa de sucesso universal.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/shape.py` — SHA-256 `7dbf2494e268ee76a427638a47bd23a8c0d7cea6ded0a93862c4b2fafc01c193`

- `exp/analysis/hipoteses/rotation.py` — SHA-256 `d3bfac0c51e179b71fd632300573f49bc4b8fbe060c36d871fd63090bef5329d`

- `exp/runs/golf-t2yv3pt9/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/runs/verificacao-20261217/base/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/verificacao-20261217/base/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/runs/verificacao-20261217/resultados/same_amplitude.csv` — SHA-256 `e780d8e0b39b0528c5ad520e0897fd814c219be6f2937c4ed6020dd7778aca9f`

## AST-20261217T161214-231144 — GYRE · M1 · modos p e g

**Registo:** 2026-12-17T16:12:14+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Comparar grelhas, inércias e modos de gravidade em estruturas atuais.

**Método e parâmetros:** Banda p de 1550 a 4100 microHz com 1000 pontos. Banda g dipolar de 25 a 110 microHz em grelha inversa. M1 também com rotação imposta uniforme e com degrau a 0,08 R.

**Resultado e limitações:** Catálogos completos nas ordens selecionadas. O desdobramento é perturbativo. A perturbação em M1 não altera o equilíbrio.

**Impacto no artigo:** As frequências g são previsões, sem identificação observacional.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/spectra.py` — SHA-256 `40ae67bc6c23e29a2df9ae0e4ac8181c9641e0c5196c67f86620773db272fe84`

- `exp/runs/verificacao-20261217/base/M1/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/runs/verificacao-20261217/base/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/controls/core/pNrigid/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/controls/core/gNrigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/controls/core/pNrigid/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/controls/core/pNrigid/gyre.in` — SHA-256 `df5c27402b6967782d43d1521585e671c7aa496ddb918b60382e5961003d7a1b`

- `exp/controls/core/gNrigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/controls/core/gNrigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/verificacao-20261217/spectra/M1/g_inner/freqs_summary.txt` — SHA-256 `28351b3772da444027a5b115e5809084ac416c47b43ff510462ddc01320baafb`

- `exp/runs/verificacao-20261217/spectra/M1/g_inner/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/verificacao-20261217/spectra/M1/g_inner/gyre.log` — SHA-256 `86e815105426a68149a5f37f85c15532799c08b374707427b2e315db5b5d8885`

- `exp/runs/verificacao-20261217/spectra/M1/g_inner/solar.mesa` — SHA-256 `2f3e1ae28437535f9df2e88fc6a960e2379b0230a73049034e513ccba80efc2e`

- `exp/runs/verificacao-20261217/spectra/M1/g_normal/freqs_summary.txt` — SHA-256 `94743a42e7ef7bfd74d12bd6b7ff4e646b2760fcabf5f9b87138a6ed33bbb18c`

- `exp/runs/verificacao-20261217/spectra/M1/g_normal/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/verificacao-20261217/spectra/M1/g_normal/gyre.log` — SHA-256 `5b29e365fc930f72acfae78a0b60cad8b851091e80d68849d2b9b3fa0c54165c`

- `exp/runs/verificacao-20261217/spectra/M1/g_normal/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/runs/verificacao-20261217/spectra/M1/g_rigid/freqs_summary.txt` — SHA-256 `92c322a840b97cc106d023f2b31462f1c5e31f4a2bab0b5aeba5334a99238437`

- `exp/runs/verificacao-20261217/spectra/M1/g_rigid/gyre.in` — SHA-256 `4806ee172fcbd02bfeb8262227268f4dcc4c4a8b78b395d99dad47839919d553`

- `exp/runs/verificacao-20261217/spectra/M1/g_rigid/gyre.log` — SHA-256 `894bf05fd749cd58aeed29c79652eb3eeb8a0b0e3dcae692126ac9f6de781e38`

- `exp/runs/verificacao-20261217/spectra/M1/g_rigid/solar.mesa` — SHA-256 `09f8518235b00c31e7f035ee9f7652f39d3ae2eb1077b4edfae9b99fdf583b7f`

- `exp/runs/verificacao-20261217/spectra/M1/p_inner/freqs_summary.txt` — SHA-256 `e523ff3e60662915e2a9863769207b150d90a13e88d5349ef4507506c6f23906`

- `exp/runs/verificacao-20261217/spectra/M1/p_inner/gyre.in` — SHA-256 `851b12987f24b8e8e80c2bfb7a1e84e55ebe052afbb4e5a2f1c1ab793680049f`

- `exp/runs/verificacao-20261217/spectra/M1/p_inner/gyre.log` — SHA-256 `0bcaaa0bad439efb21c772ed54c2f950a390a1768ffe4fad80dbb5416c5c5f46`

- `exp/runs/verificacao-20261217/spectra/M1/p_inner/solar.mesa` — SHA-256 `2f3e1ae28437535f9df2e88fc6a960e2379b0230a73049034e513ccba80efc2e`

- `exp/runs/verificacao-20261217/spectra/M1/p_normal/freqs_summary.txt` — SHA-256 `1ae82dca1ae304d52716a4dfc49f39de6e43a9c3b72b7dc87b65785b9a36657a`

- `exp/runs/verificacao-20261217/spectra/M1/p_normal/gyre.in` — SHA-256 `851b12987f24b8e8e80c2bfb7a1e84e55ebe052afbb4e5a2f1c1ab793680049f`

- `exp/runs/verificacao-20261217/spectra/M1/p_normal/gyre.log` — SHA-256 `d067d112f627fb910fd6a212940e40e08d713ad6b103aef7a4cc5d3f4ee99e7b`

- `exp/runs/verificacao-20261217/spectra/M1/p_normal/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/runs/verificacao-20261217/spectra/M1/p_rigid/freqs_summary.txt` — SHA-256 `aa3654b390e28541ee2a32b25d93ed699e0e26a725b008b67a2488edb4ebc300`

- `exp/runs/verificacao-20261217/spectra/M1/p_rigid/gyre.in` — SHA-256 `851b12987f24b8e8e80c2bfb7a1e84e55ebe052afbb4e5a2f1c1ab793680049f`

- `exp/runs/verificacao-20261217/spectra/M1/p_rigid/gyre.log` — SHA-256 `5923a352e71d6121d39ef5564298eaf2e54c8b5c4784d62b066d79df87372a91`

- `exp/runs/verificacao-20261217/spectra/M1/p_rigid/solar.mesa` — SHA-256 `09f8518235b00c31e7f035ee9f7652f39d3ae2eb1077b4edfae9b99fdf583b7f`

## AST-20261217T161215-884098 — Análise de quatro modelos · base

**Registo:** 2026-12-17T16:12:15+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Recalcular os diagnósticos diretamente dos perfis e espectros da campanha.

**Método e parâmetros:** Basu com PCHIP, 36 centros, razões 16–22 em frequência, coeficientes Ball–Gizon por dipolos BiSON e 27 modos de teste onde há inércias. Rotação sideral e sinódica separadas.

**Resultado e limitações:** Verificações de idade, massa e som concluídas. Os resultados de cada resolução ficam em tabelas distintas.

**Impacto no artigo:** As comparações válidas são internas aos pares. A dispersão entre resoluções não é um intervalo de confiança.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/metrics.py` — SHA-256 `22a8f5a1f6606491ac3155a01f73de47cfcec8f59a5f796b2dbc535f075b7f90`

- `exp/runs/verificacao-20261217/base/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/runs/verificacao-20261217/base/M1/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/runs/verificacao-20261217/base/M1/run.log` — SHA-256 `f1210189358152a327cd764ee8bd79d2db0eb1a2374173b514222069908fcfa3`

- `exp/runs/verificacao-20261217/base/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/base/M1/LOGS/history.data` — SHA-256 `0786693e0454ab3be60ee0345f6614b34285d63fe1bbb1ef792edd9d91ebe489`

- `exp/runs/verificacao-20261217/base/M1/solar.profile` — SHA-256 `e70aa5cbc0c04b7953f7213157b55510ba886c4bb3bd47c647fff0614c4256ad`

- `exp/runs/verificacao-20261217/base/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/runs/verificacao-20261217/spectra/M1/p_normal/freqs_summary.txt` — SHA-256 `1ae82dca1ae304d52716a4dfc49f39de6e43a9c3b72b7dc87b65785b9a36657a`

- `exp/runs/verificacao-20261217/spectra/M1/g_normal/freqs_summary.txt` — SHA-256 `94743a42e7ef7bfd74d12bd6b7ff4e646b2760fcabf5f9b87138a6ed33bbb18c`

- `exp/models/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/runs/verificacao-20261217/base/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/runs/verificacao-20261217/base/M2/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/runs/verificacao-20261217/base/M2/run.log` — SHA-256 `ad5f6166a38787a5973431c11e9d90b0f34109e70b88cdfec00a0a3f37d013c0`

- `exp/runs/verificacao-20261217/base/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/base/M2/LOGS/history.data` — SHA-256 `a1771f2dbd9a66f74252c44a05bed0cdb3144e63d729b3b114ae72fc09a2b8de`

- `exp/runs/verificacao-20261217/base/M2/solar.profile` — SHA-256 `8ebb8753d47a1f5d4aa1fdd1849a211f150f9477294a485d0883cde36df3407e`

- `exp/runs/verificacao-20261217/base/M2/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/runs/verificacao-20261217/spectra/M2/p_normal/freqs_summary.txt` — SHA-256 `85d6a76a7d478697ffa97286f39aea4d22fbd6a52d6964355e0ed84c1a1a9aec`

- `exp/runs/verificacao-20261217/spectra/M2/g_normal/freqs_summary.txt` — SHA-256 `7b6664ea5e9badbb34d02a9f68b85e897f47f923c110d8a20383eb83526fd342`

- `exp/models/M2/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/runs/verificacao-20261217/base/M3/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `exp/runs/verificacao-20261217/base/M3/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

- `exp/runs/verificacao-20261217/base/M3/run.log` — SHA-256 `f6d73f2d3e7ea364e6ff8afe8b018a096e960fbd2965aecb70fca17ad04c5a56`

- `exp/runs/verificacao-20261217/base/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/base/M3/LOGS/history.data` — SHA-256 `9791de6a65273a61fb9965d188b36de8ff3b329d981563a38e3aa0670d32ea55`

- `exp/runs/verificacao-20261217/base/M3/solar.profile` — SHA-256 `b4910bdf75e50a04bf234dae506c54c38ce571d33097fd0ff28fba8609823dcb`

- `exp/runs/verificacao-20261217/base/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/verificacao-20261217/spectra/M3/p_normal/freqs_summary.txt` — SHA-256 `ab7f73f5136482a870f8b289b6674a9679958d2d8703badaa77a5b48f95fc726`

- `exp/runs/verificacao-20261217/spectra/M3/g_normal/freqs_summary.txt` — SHA-256 `4e03540f227eaab686cf2b1988e6db0e70f52724b970725a598ecd6190479cdd`

- `exp/models/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/verificacao-20261217/base/M4/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `exp/runs/verificacao-20261217/base/M4/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

- `exp/runs/verificacao-20261217/base/M4/run.log` — SHA-256 `c83164fc98a673076dc7de95613b1673b293da50f02e08ecfef01e04676ff249`

- `exp/runs/verificacao-20261217/base/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/base/M4/LOGS/history.data` — SHA-256 `94dd79d7aa6625b125f8a7209f0268fd1d83577692530ce62e7595c6df843e3e`

- `exp/runs/verificacao-20261217/base/M4/solar.profile` — SHA-256 `708af53db78faabfd55e8ec29f02d75660bb73d001a1ca3e81e6da9e52a28fdd`

- `exp/runs/verificacao-20261217/base/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/runs/verificacao-20261217/spectra/M4/p_normal/freqs_summary.txt` — SHA-256 `e1a560add5a2cbc7eb5cfc6a60ed989c0cbaf8cd3ab25d281942215c34db7f38`

- `exp/runs/verificacao-20261217/spectra/M4/g_normal/freqs_summary.txt` — SHA-256 `1948e7bba1e3849799b682b1671bf1ca2eb898b6742e1b33b874f52849904bc2`

- `exp/models/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `meta/student_project-package_26-27/SoundSpeed/basu_09.txt` — SHA-256 `accb9f0df84adf868b139f4a2f746e10bd02cd56290f42b60fec7e270c30cb78`

- `exp/runs/golf-t2yv3pt9/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/analysis/diagnostics.py` — SHA-256 `8709796f789a6f297eec501a533dd4e73c971af3420a97a8921c012cdef56cee`

- `exp/runs/verificacao-20261217/resultados/modelos_base.csv` — SHA-256 `5c922b8637801fd2258b003ac51e713c6866483617077f454e8212182ad37c02`

- `exp/runs/verificacao-20261217/resultados/modos_base.csv` — SHA-256 `8e9fdb598ce7e9b8caad8021873a3e270a1cfa758a71e7a40bdb1005b7ed1dad`

- `exp/runs/verificacao-20261217/resultados/razoes_base.csv` — SHA-256 `2818af652068b7769c493dc5c85e0ba93dbede0ac6f31b6e090bdacbdd253226`

- `exp/runs/verificacao-20261217/resultados/rotation_base.csv` — SHA-256 `dd923cd80f9cf126416de7a8493bd0146f6f3cfceb4b1c0f7fbe492d0f509ac8`

- `exp/runs/verificacao-20261217/resultados/som_base.csv` — SHA-256 `b9fe2977238f36ce7ed21039820143f214bcf133458ac033b8cb5530cf745fec`

- `exp/runs/verificacao-20261217/resultados/superficie_base.csv` — SHA-256 `733d3f88933c66beaac40813182f7d9b0a580f24b6b281dc86d67cbe8113bbbf`

## AST-20261217T161216-af3e93 — Transferência entre graus e resposta do núcleo em M1

**Registo:** 2026-12-17T16:12:16+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Quantificar a sensibilidade aos picos individuais e ao núcleo em estruturas recalculadas.

**Método e parâmetros:** 300 vetores centrados de erros GOLF com ruído BiSON gaussiano por dipolo, bandas 12–25 e 14–23, omissão de ordens e projeção em duas funções de superfície. Em M1, duplicar a rotação apenas em r/R < 0,08.

**Resultado e limitações:** Testes efetuados. A simulação ignora a covariância BiSON não fornecida e erros de modelação. A projeção descreve a forma de uma diferença, sem a localizar.

**Impacto no artigo:** Caderno por hipótese. Manter a distinção entre precisão condicional, teste nos graus reservados e previsão de modos g.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/robustness.py` — SHA-256 `a36a04a61ac1a14231ec21d7ac5ec0c7e67aa6592fa198f7bf8284c0d0f2a5f0`

- `exp/analysis/hipoteses/metrics.py` — SHA-256 `22a8f5a1f6606491ac3155a01f73de47cfcec8f59a5f796b2dbc535f075b7f90`

- `exp/runs/golf-t2yv3pt9/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/runs/golf-t2yv3pt9/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `exp/runs/verificacao-20261217/spectra/M1/g_inner/freqs_summary.txt` — SHA-256 `28351b3772da444027a5b115e5809084ac416c47b43ff510462ddc01320baafb`

- `exp/runs/verificacao-20261217/spectra/M1/g_normal/freqs_summary.txt` — SHA-256 `94743a42e7ef7bfd74d12bd6b7ff4e646b2760fcabf5f9b87138a6ed33bbb18c`

- `exp/runs/verificacao-20261217/spectra/M1/g_rigid/freqs_summary.txt` — SHA-256 `92c322a840b97cc106d023f2b31462f1c5e31f4a2bab0b5aeba5334a99238437`

- `exp/runs/verificacao-20261217/spectra/M1/p_inner/freqs_summary.txt` — SHA-256 `e523ff3e60662915e2a9863769207b150d90a13e88d5349ef4507506c6f23906`

- `exp/runs/verificacao-20261217/spectra/M1/p_normal/freqs_summary.txt` — SHA-256 `1ae82dca1ae304d52716a4dfc49f39de6e43a9c3b72b7dc87b65785b9a36657a`

- `exp/runs/verificacao-20261217/spectra/M1/p_rigid/freqs_summary.txt` — SHA-256 `aa3654b390e28541ee2a32b25d93ed699e0e26a725b008b67a2488edb4ebc300`

- `exp/runs/verificacao-20261217/spectra/M2/g_normal/freqs_summary.txt` — SHA-256 `7b6664ea5e9badbb34d02a9f68b85e897f47f923c110d8a20383eb83526fd342`

- `exp/runs/verificacao-20261217/spectra/M2/p_normal/freqs_summary.txt` — SHA-256 `85d6a76a7d478697ffa97286f39aea4d22fbd6a52d6964355e0ed84c1a1a9aec`

- `exp/runs/verificacao-20261217/spectra/M3/g_normal/freqs_summary.txt` — SHA-256 `4e03540f227eaab686cf2b1988e6db0e70f52724b970725a598ecd6190479cdd`

- `exp/runs/verificacao-20261217/spectra/M3/p_normal/freqs_summary.txt` — SHA-256 `ab7f73f5136482a870f8b289b6674a9679958d2d8703badaa77a5b48f95fc726`

- `exp/runs/verificacao-20261217/spectra/M4/g_normal/freqs_summary.txt` — SHA-256 `1948e7bba1e3849799b682b1671bf1ca2eb898b6742e1b33b874f52849904bc2`

- `exp/runs/verificacao-20261217/spectra/M4/p_normal/freqs_summary.txt` — SHA-256 `e1a560add5a2cbc7eb5cfc6a60ed989c0cbaf8cd3ab25d281942215c34db7f38`

- `exp/runs/verificacao-20261217/resultados/projecao.csv` — SHA-256 `8c52ae49e4a1140d1d0b445e4d2710c9077258af4b362d0a6e111450dbfdb739`

- `exp/runs/verificacao-20261217/resultados/incertezas.csv` — SHA-256 `4573cc5f405b14641464466c0c7f5dbd66b73c71486234fdbe5a4b9d3c19fb6f`

- `exp/runs/verificacao-20261217/resultados/repeticoes.csv` — SHA-256 `a98fc99dd8cf04e6882146be49a53be8be058819b2c5b46f0739c1799f4ed5db`

- `exp/runs/verificacao-20261217/resultados/omissoes.csv` — SHA-256 `e440f09b611d243c394ffd4f86de866433b8663d6f01e8a5736ef98f06718c9a`

- `exp/runs/verificacao-20261217/resultados/bandas.csv` — SHA-256 `93b0c6c0fd07c8bf8c12589c697c73e1d388ce6e2a3637e4fc738cfffb114a21`

- `exp/runs/verificacao-20261217/resultados/nucleo.csv` — SHA-256 `a0c7b4818359be4d48d48338304b92c9eea8b797221285db20976433abc95f37`

## AST-20261217T161228-8f99df — Separações corrigidas e discriminação a três perfis

**Registo:** 2026-12-17T16:12:28+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Testar a forma dos intervalos radiais depois de corrigir a superfície e incluir um controlo de desdobramento constante.

**Método e parâmetros:** Oito diferenças consecutivas para n=15 a 23. Ajuste aos 14 dipolos BiSON. 300 perturbações conjuntas. Comparação de três previsões em 200 triplos com ruído comum. Reamostragem de triplos 20000 vezes, semente 17122026.

**Resultado e limitações:** Tabelas geradas. A incerteza é condicional ao ajuste e ao ruído simulados. A escolha em espectros sintéticos não é um teste de deteção no Sol.

**Impacto no artigo:** Separar a capacidade de representar os dados da capacidade de identificar a física.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/extended.py` — SHA-256 `10a9a561187699d3696e9d681350c55c4b5a2d310216259f42af906f484fbd77`

- `exp/analysis/hipoteses/metrics.py` — SHA-256 `22a8f5a1f6606491ac3155a01f73de47cfcec8f59a5f796b2dbc535f075b7f90`

- `exp/analysis/hipoteses/shape.py` — SHA-256 `7dbf2494e268ee76a427638a47bd23a8c0d7cea6ded0a93862c4b2fafc01c193`

- `exp/runs/golf-t2yv3pt9/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/runs/golf-t2yv3pt9/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `exp/runs/verificacao-20261217/spectra/M1/p_normal/freqs_summary.txt` — SHA-256 `1ae82dca1ae304d52716a4dfc49f39de6e43a9c3b72b7dc87b65785b9a36657a`

- `exp/runs/verificacao-20261217/spectra/M2/p_normal/freqs_summary.txt` — SHA-256 `85d6a76a7d478697ffa97286f39aea4d22fbd6a52d6964355e0ed84c1a1a9aec`

- `exp/runs/verificacao-20261217/spectra/M3/p_normal/freqs_summary.txt` — SHA-256 `ab7f73f5136482a870f8b289b6674a9679958d2d8703badaa77a5b48f95fc726`

- `exp/runs/verificacao-20261217/spectra/M4/p_normal/freqs_summary.txt` — SHA-256 `e1a560add5a2cbc7eb5cfc6a60ed989c0cbaf8cd3ab25d281942215c34db7f38`

- `exp/runs/verificacao-20261217/resultados/same_amplitude.csv` — SHA-256 `e780d8e0b39b0528c5ad520e0897fd814c219be6f2937c4ed6020dd7778aca9f`

- `exp/runs/verificacao-20261217/resultados/confusao.csv` — SHA-256 `9f6affe2322ebc4beefc0c2753df517e451be0a25d121360e301e0d9bbdd4b29`

- `exp/runs/verificacao-20261217/resultados/acerto_conjunto.csv` — SHA-256 `9b18ec39305bbb33705c609b0f4b69c61cbfc9c132876e424f7eed2675ce94c4`

- `exp/runs/verificacao-20261217/resultados/intervalos_corrigidos.csv` — SHA-256 `a9efc6d29df2aa10716ca20d5c2f116a98d03edefbacc25f2b652e42502156c5`

- `exp/runs/verificacao-20261217/resultados/separacao_corrigida.csv` — SHA-256 `44ec056751503c732407e3a362d6c1dc739aef18a55d710845fce5ce7646e96c`

## AST-20261217T161353-26f390 — Primeira prova da nova análise de base

**Registo:** 2026-12-17T16:13:53+00:00 · **Tipo:** editorial · **Estado:** failed

**Motivo:** Verificar a composição de 28 hipóteses antes de acrescentar os testes de malha e tempo.

**Método e parâmetros:** Tectonic em modo local, 11,3 pt. A nova ordem reúne a classificação e as separações após os testes de sensibilidade.

**Resultado e limitações:** Falta a métrica rm-lmr12 na cache de TeX. Não foi produzido PDF nesta tentativa.

**Impacto no artigo:** Sem impacto nos cálculos. Definir tamanhos matemáticos compatíveis.

**Ficheiros no momento do registo:**

- `exp/analysis/hipoteses/book.py` — SHA-256 `96995d9a679eb905fa07038e9568e77cadbd32cbacd2847151e42bbaed832b59`

- `exp/analysis/hipoteses/more.py` — SHA-256 `6e6c60c2a5cf282d2372c0e6efae45e67f589d7ec7ad387b6091ae72ba9ea0cd`

- `exp/analysis/hipoteses/validation.py` — SHA-256 `9a1531c283e9ace887149a484352b8a571e0454ca81881a980e86d91dc02732e`

- `exp/runs/verificacao-20261217/estudo-base/caderno.tex` — SHA-256 `8a0e00d7d63cf6a13c21b6d88aad3c5fd68221472038f9c64a67c55539b7ff93`

- `exp/runs/verificacao-20261217/estudo-base/caderno.log` — SHA-256 `4771d39bbbace6f450b19e1994cd4cecd8d666aaf435b215f41bafe5dd9bcee9`

- `exp/runs/verificacao-20261217/paginas.log` — SHA-256 `4511dc4b3688833e458e850d3f014460a5a6add396e9f0deabea63ba5f1bb866`

## AST-20261217T161507-481923 — Confirmação das frequências, separações radiais e informação rotacional

**Registo:** 2026-12-17T16:15:07+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Interpretar a nova evolução dos quatro modelos e os testes com observações e ruído.

**Método e parâmetros:** Comparação binária dos quatro solar.mesa e catálogos nativos. Grande separação n=15 a 23 e RMS em 37 raios. Correção por 14 dipolos e validação em 27 modos. Tripletos de 200 campos de ruído comuns e 20000 reamostragens.

**Resultado e limitações:** Todos os perfis e espectros nativos idênticos à referência. Restam diferenças inferiores a 1e-12 nas tabelas numéricas de base da campanha anterior. RMS do som M1/M2 de 0,251 e 0,528 por cento. Excesso médio de M1 diminui de 0,704 para 0,086 microHz, mas o intervalo 17–18 piora. A escala prevista favorece M4. Só 45/200 injeções de M4 são identificadas no teste de três perfis a média igual. Sem deteção do mecanismo magnético.

**Impacto no artigo:** A separação média isolada favorece M2. A informação estrutural distingue M1. A ordem de M3 e M4 depende da liberdade de reescalar a rotação.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/base/M1/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/runs/verificacao-20261217/base/M2/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/runs/verificacao-20261217/base/M3/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

- `exp/runs/verificacao-20261217/base/M4/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

- `exp/runs/verificacao-20261217/base/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/runs/verificacao-20261217/base/M2/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/runs/verificacao-20261217/base/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/verificacao-20261217/base/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/models/M1/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/models/M2/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/models/M3/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

- `exp/models/M4/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

- `exp/models/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/models/M2/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/models/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/models/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/runs/verificacao-20261217/resultados/acerto_conjunto.csv` — SHA-256 `9b18ec39305bbb33705c609b0f4b69c61cbfc9c132876e424f7eed2675ce94c4`

- `exp/runs/verificacao-20261217/resultados/acf.csv` — SHA-256 `4d4e635f88b4efb666f9892feb48f529cf1f3474ac8c8edbee9311aa1000d679`

- `exp/runs/verificacao-20261217/resultados/bandas.csv` — SHA-256 `93b0c6c0fd07c8bf8c12589c697c73e1d388ce6e2a3637e4fc738cfffb114a21`

- `exp/runs/verificacao-20261217/resultados/confusao.csv` — SHA-256 `9f6affe2322ebc4beefc0c2753df517e451be0a25d121360e301e0d9bbdd4b29`

- `exp/runs/verificacao-20261217/resultados/correlation.csv` — SHA-256 `3ce6e59aef446655c6b74142c96be55ec98b2d3cee521646c56f4f570add04c8`

- `exp/runs/verificacao-20261217/resultados/covariance.csv` — SHA-256 `664616796b1b6647ae73b98364b8bf20a9e6b55bb3cba92385518ddab02d0961`

- `exp/runs/verificacao-20261217/resultados/graus.csv` — SHA-256 `6ba48717b1e30fc7ab35251322571871a929f01b55845b64b92129ea23e12705`

- `exp/runs/verificacao-20261217/resultados/incertezas.csv` — SHA-256 `4573cc5f405b14641464466c0c7f5dbd66b73c71486234fdbe5a4b9d3c19fb6f`

- `exp/runs/verificacao-20261217/resultados/injections.csv` — SHA-256 `c811895f8b584f8796cfa817a2613e2310eee7869af45193a721b1ca40181e32`

- `exp/runs/verificacao-20261217/resultados/intervalos.csv` — SHA-256 `5f27309592fccc350e2356918815523c9c80c9d3b3b3d8d1bf13dfb77f3a2bfe`

- `exp/runs/verificacao-20261217/resultados/intervalos_corrigidos.csv` — SHA-256 `a9efc6d29df2aa10716ca20d5c2f116a98d03edefbacc25f2b652e42502156c5`

- `exp/runs/verificacao-20261217/resultados/larguras.csv` — SHA-256 `adb374fc09c8ead87988302bb6c70024b3c1be0429d6f25a83f27ec8514205d2`

- `exp/runs/verificacao-20261217/resultados/mascaras.csv` — SHA-256 `d8bdba77bba45c97cd0e8f1cb7711bd76a65fd83fd33eb71f5603ad37986e447`

- `exp/runs/verificacao-20261217/resultados/modelos_base.csv` — SHA-256 `5c922b8637801fd2258b003ac51e713c6866483617077f454e8212182ad37c02`

- `exp/runs/verificacao-20261217/resultados/modos_base.csv` — SHA-256 `8e9fdb598ce7e9b8caad8021873a3e270a1cfa758a71e7a40bdb1005b7ed1dad`

- `exp/runs/verificacao-20261217/resultados/nucleo.csv` — SHA-256 `a0c7b4818359be4d48d48338304b92c9eea8b797221285db20976433abc95f37`

- `exp/runs/verificacao-20261217/resultados/omissoes.csv` — SHA-256 `e440f09b611d243c394ffd4f86de866433b8663d6f01e8a5736ef98f06718c9a`

- `exp/runs/verificacao-20261217/resultados/picos_acf.csv` — SHA-256 `5eecec279f78893b60dfa4971b56a93bc54b895a212dffe0cc0443ba86d25973`

- `exp/runs/verificacao-20261217/resultados/projecao.csv` — SHA-256 `8c52ae49e4a1140d1d0b445e4d2710c9077258af4b362d0a6e111450dbfdb739`

- `exp/runs/verificacao-20261217/resultados/razoes_base.csv` — SHA-256 `2818af652068b7769c493dc5c85e0ba93dbede0ac6f31b6e090bdacbdd253226`

- `exp/runs/verificacao-20261217/resultados/repeticoes.csv` — SHA-256 `a98fc99dd8cf04e6882146be49a53be8be058819b2c5b46f0739c1799f4ed5db`

- `exp/runs/verificacao-20261217/resultados/rotation_base.csv` — SHA-256 `dd923cd80f9cf126416de7a8493bd0146f6f3cfceb4b1c0f7fbe492d0f509ac8`

- `exp/runs/verificacao-20261217/resultados/same_amplitude.csv` — SHA-256 `e780d8e0b39b0528c5ad520e0897fd814c219be6f2937c4ed6020dd7778aca9f`

- `exp/runs/verificacao-20261217/resultados/separacao_corrigida.csv` — SHA-256 `44ec056751503c732407e3a362d6c1dc739aef18a55d710845fce5ce7646e96c`

- `exp/runs/verificacao-20261217/resultados/som_base.csv` — SHA-256 `b9fe2977238f36ce7ed21039820143f214bcf133458ac033b8cb5530cf745fec`

- `exp/runs/verificacao-20261217/resultados/superficie_base.csv` — SHA-256 `733d3f88933c66beaac40813182f7d9b0a580f24b6b281dc86d67cbe8113bbbf`

- `exp/runs/verificacao-20261217/check.log` — SHA-256 `ca15183574a31811467838d7bea1ab60673bb35e4c6090c07378e1fcf588d520`

- `exp/analysis/hipoteses/extended.py` — SHA-256 `10a9a561187699d3696e9d681350c55c4b5a2d310216259f42af906f484fbd77`

- `exp/analysis/hipoteses/check.py` — SHA-256 `b8e90a15c7b996da7c49d5d223e2dc85f67d68b468fce088ca8add486ad203a3`

## AST-20261217T161507-8eb89e — Caderno da campanha de base com 28 hipóteses

**Registo:** 2026-12-17T16:15:07+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Disponibilizar os resultados dos quatro modelos enquanto avançam os controlos de discretização.

**Método e parâmetros:** Tamanhos matemáticos explícitos para 11,3 pt em Tectonic. Gráficos vetoriais, duas colunas para física e método, um título e hipótese a toda a largura por página. Inspeção da montagem de 28 páginas.

**Resultado e limitações:** Compilação bem sucedida após AST-20261217T161353-26f390. Sem caixas em excesso. As páginas 27 e 28 discutem a matriz de identificação e as separações corrigidas. Controlos de malha e tempo em curso.

**Impacto no artigo:** Documento de base autónomo. O texto principal mantém-se intacto.

**Ficheiros no momento do registo:**

- `exp/analysis/hipoteses/make_book.py` — SHA-256 `46ff14fee596780067827e9ed46e55c312536419e2678010bae24c4835316c87`

- `exp/analysis/hipoteses/book.py` — SHA-256 `f851453402dc78945981b9d348556f45d900e867c960c42db4e343677f6fed96`

- `exp/analysis/hipoteses/structure.py` — SHA-256 `1e4e5aa8ffd375b30e5b07ccac3a43b29168e3df963bd2897493ea2ee92e5617`

- `exp/analysis/hipoteses/observed.py` — SHA-256 `25a900f967a7c5951c99162405819a73895167b2fb91e04eed3a98aa5e259273`

- `exp/analysis/hipoteses/more.py` — SHA-256 `6e6c60c2a5cf282d2372c0e6efae45e67f589d7ec7ad387b6091ae72ba9ea0cd`

- `exp/analysis/hipoteses/validation.py` — SHA-256 `9a1531c283e9ace887149a484352b8a571e0454ca81881a980e86d91dc02732e`

- `exp/analysis/hipoteses/equations.py` — SHA-256 `083e83d07355faed0f165f6d4c2b26907b42049c140e897e7cfae64e2668eb75`

- `exp/runs/verificacao-20261217/base28/indice.csv` — SHA-256 `eddc58bd942d2fc9c948d0ed534d7bb6796f919e2cad491b05a990e5a5bbc180`

- `exp/runs/verificacao-20261217/base28/caderno.pdf` — SHA-256 `ace08677a35d72b291f1c1e24dfdb143ab619d97f8436678b42c20a637f50923`

- `exp/runs/verificacao-20261217/base28/caderno.log` — SHA-256 `d68c7980d6d6c9f5522cbf67d5633d966fc15557d4612df6e241c4d57f0a6bff`

- `exp/runs/verificacao-20261217/base28/caderno.tex` — SHA-256 `f906599734bd5cee9218cf114482e31030fa9d9f11b7bf1add3b55319de9b88f`

- `exp/runs/verificacao-20261217/base28/hipoteses.tex` — SHA-256 `375460ff3adae133c16af047fc3d9c79c1c4327aac4b4130868f3d452713089a`

- `exp/runs/verificacao-20261217/base28/figuras/h01.pdf` — SHA-256 `f41ffb73b2a4bcf31b53228dc35e36c408afd9a963d6ab3ad4640f38ffc30ef9`

- `exp/runs/verificacao-20261217/base28/figuras/h02.pdf` — SHA-256 `0e9870f166c7620a733c5f8a5152cc495273b82ff8abf85cc11e41c71f9bc14e`

- `exp/runs/verificacao-20261217/base28/figuras/h03.pdf` — SHA-256 `c45c85ab318f25e85dece449253b3466639f0c8fd6144aee7fdba85bf0183e8a`

- `exp/runs/verificacao-20261217/base28/figuras/h04.pdf` — SHA-256 `fa54074f2f016ac63d6dbdeef993cf283bcc5c116c65a9a44392de14b699f33d`

- `exp/runs/verificacao-20261217/base28/figuras/h05.pdf` — SHA-256 `8ea26817b946eeacc388af9c06bb99cfda32120edfb57400aa37b24e5cb82b11`

- `exp/runs/verificacao-20261217/base28/figuras/h06.pdf` — SHA-256 `42e205a4314d9f1ff6ac5874f6a87c530fb89920a7c112e1d9fd16626e35a256`

- `exp/runs/verificacao-20261217/base28/figuras/h07.pdf` — SHA-256 `ddd47477092fe07ce282a101d55a8e599c3fb995061a4c91d62b6fd7c3cf98ab`

- `exp/runs/verificacao-20261217/base28/figuras/h08.pdf` — SHA-256 `f27e32227825a76387ecc7d044da14444d97e8b909372d47544aa3f17002e17c`

- `exp/runs/verificacao-20261217/base28/figuras/h09.pdf` — SHA-256 `8bf808444a17cae3508139dbf99fc9c6011801f809b1bbcbee05f29500aa3bfe`

- `exp/runs/verificacao-20261217/base28/figuras/h10.pdf` — SHA-256 `15ebdec8dd65666db725267d67e797fecee046c27532f34d38138fdaadba0144`

- `exp/runs/verificacao-20261217/base28/figuras/h11.pdf` — SHA-256 `27a459a1ad76b111fef6358339e17fbd1ba0af882c6eab9ad3def02031c3d8cd`

- `exp/runs/verificacao-20261217/base28/figuras/h12.pdf` — SHA-256 `2fb37ed5738ef0c3d30bebda4334dfa529ae5c560130833c11c286007926a64d`

- `exp/runs/verificacao-20261217/base28/figuras/h13.pdf` — SHA-256 `44f221fad95c5bf9349c98dc306e5799af99dec04ca2c0a18fdabc1ac0d3f78b`

- `exp/runs/verificacao-20261217/base28/figuras/h14.pdf` — SHA-256 `baf4a65dbd47746be2e3b3526639e7d8a32e448356c2d9a9fa9ecc51264dee16`

- `exp/runs/verificacao-20261217/base28/figuras/h15.pdf` — SHA-256 `5f03d33c814e93e5598cf7ed9db7d968cfb09585f3d667e1201733699b257cfa`

- `exp/runs/verificacao-20261217/base28/figuras/h16.pdf` — SHA-256 `f3f80b9bfbfce16b5472815f9ed1c532d1d62953ecea30ff37530091ecb48ada`

- `exp/runs/verificacao-20261217/base28/figuras/h17.pdf` — SHA-256 `8b0c4cda6e30811f0f07509f7da8f9833abb39217421d5109660cba7e27f55a9`

- `exp/runs/verificacao-20261217/base28/figuras/h18.pdf` — SHA-256 `fee978571645fa670ca733f31862f60caeabd51ce1e7e919509c2ec6ecb59b0d`

- `exp/runs/verificacao-20261217/base28/figuras/h19.pdf` — SHA-256 `3a87a703d2e4b3c6f9cee70c0755d956c491eb349443ea1b102824660ff0186c`

- `exp/runs/verificacao-20261217/base28/figuras/h20.pdf` — SHA-256 `387a5ed81b2f0ce84b53e94ea729603c96d5857eeec11b6ee15f90a84661661e`

- `exp/runs/verificacao-20261217/base28/figuras/h21.pdf` — SHA-256 `b1144525793c97c7498ec7343c448a62d8b38f16a4a47540924f7e6a9bfdd033`

- `exp/runs/verificacao-20261217/base28/figuras/h22.pdf` — SHA-256 `3ea90350e3f6366f8585ad32b4f55d57cf51148dd8788028ba59279909e4bf3a`

- `exp/runs/verificacao-20261217/base28/figuras/h23.pdf` — SHA-256 `24c1217e4e307675ac5057467a72600de7adc4aff6a5a70b4cad293782202f7c`

- `exp/runs/verificacao-20261217/base28/figuras/h24.pdf` — SHA-256 `ce8ebbe8da557e56fc4a1b56de2f4decc03cfe82bb93b6394ece9a8fb6bb7e9d`

- `exp/runs/verificacao-20261217/base28/figuras/h25.pdf` — SHA-256 `da3d6f507716b45d46b5eaa237b7305c2cd40f36f176795f1fcd4c7db326296d`

- `exp/runs/verificacao-20261217/base28/figuras/h26.pdf` — SHA-256 `d8d6a3868b36f0df16d71eab256ae7d5ed9d946c45db2979c9978ce597852776`

- `exp/runs/verificacao-20261217/base28/figuras/h27.pdf` — SHA-256 `757f5b61ee51d8e8a88a7513519fdd866118b8de694faf5393b6ee8f6a9699d0`

- `exp/runs/verificacao-20261217/base28/figuras/h28.pdf` — SHA-256 `f7c39ee6ff0ccd29fc10a1ab48b2077d22f83cfb2b9ba09e0ae9b03f16cff6d3`

## AST-20261217T161605-6fcb60 — Arquivo reproduzível do estudo intensivo

**Registo:** 2026-12-17T16:16:05+00:00 · **Tipo:** software · **Estado:** completed

**Motivo:** Entregar as fontes e ligar os valores a cálculos inspecionáveis.

**Método e parâmetros:** Preparar pacote com LaTeX e gráficos vetoriais, saídas MESA e GYRE, tabelas, código, observações tratadas e verificação SHA-256 após leitura do ZIP.

**Resultado e limitações:** Gerador preparado. A recompilação do artigo será independente do MESA. Repetir a ciência requer os dados originais do projeto privado.

**Impacto no artigo:** Acompanhar o PDF com um arquivo de dados e a sequência de reprodução.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/reproduzir.md` — SHA-256 `19eb0387a950cd7c06eac3cabbc6185c53f8b469dfbd7b0a968b0a95e1da59ad`

- `exp/analysis/hipoteses/package_book.py` — SHA-256 `6a7f21e0d4b231e387d187dd0115113d3a33a9d913926cbaaa3b0c29f093ee15`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

## AST-20261217T164448-86abbf — M3 · teste de malha

**Registo:** 2026-12-17T16:44:48+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Distinguir a dependência espacial da sensibilidade ao teto temporal.

**Método e parâmetros:** mesh_delta_coeff=.55d0, MESA e GYRE com uma thread. Manter as entradas físicas e o precursor nos rotativos.

**Resultado e limitações:** completed em 2319.4 s. Sem recalibração. O passo efetivo é adaptativo.

**Impacto no artigo:** Controlo de discretização para o caderno de hipóteses.

**Ficheiros no momento do registo:**

- `exp/models/M3/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `exp/runs/verificacao-20261217/base/rotation/star` — SHA-256 `2c6eadcda50be11602eecddcc75603d308419e3cbbdf2ae7cb8a24c2ff36080f`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/analysis/hipoteses/refine.py` — SHA-256 `ad32d99ef4d294d1968cefae62748f449fff9757971d9a0ddd0a0c891c32ecd3`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/models/M3/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/models/M3/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/models/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/models/M3/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/runs/verificacao-20261217/malha/M3/solar.mod` — SHA-256 `8c6caa7b1f764229c87507d520029849e892fd92d3edc0a9d598e731c8405cd5`

- `exp/runs/verificacao-20261217/malha/M3/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/runs/verificacao-20261217/malha/M3/run.log` — SHA-256 `30c6ef0e963d72c56400251f68e4af147ade1d5a7d78ddadfa259cdc346fe679`

- `exp/runs/verificacao-20261217/malha/M3/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/runs/verificacao-20261217/malha/M3/solar.mesa` — SHA-256 `4119ff30c7e5a4b7a96a29cd9f63c732527ef906621d12fea10c364dccc4d653`

- `exp/runs/verificacao-20261217/malha/M3/inlist` — SHA-256 `5809787bab407a4ffa5f5fd522e43fc980e8644f75bc8aee391b0f1d10fdadd4`

- `exp/runs/verificacao-20261217/malha/M3/freqs_summary.txt` — SHA-256 `72b4955355b8e7f49d99713ac5ca7134d08225f6ce73209d12cb339eaae8cd1d`

- `exp/runs/verificacao-20261217/malha/M3/solar.profile` — SHA-256 `06dfd22047ef951dd1067ffe56c6eb04e27ac9815281b0c8b2e767d3a49e3ac6`

- `exp/runs/verificacao-20261217/malha/M3/gyre.log` — SHA-256 `043d794294fbea69d59f3a330610768283500d4dc096fd978db0a7fe8e503f7e`

- `exp/runs/verificacao-20261217/malha/M3/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/runs/verificacao-20261217/malha/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/malha/M3/LOGS/history.data` — SHA-256 `604d2a39fc4c1f9898fb0737292d7ab5f37e8045fa772f38351a482e03d12355`

## AST-20261217T164708-6bc539 — M1 · teste de tempo

**Registo:** 2026-12-17T16:47:08+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Distinguir a dependência espacial da sensibilidade ao teto temporal.

**Método e parâmetros:** max_years_for_timestep=5d7, MESA e GYRE com uma thread. Manter as entradas físicas e o precursor nos rotativos.

**Resultado e limitações:** completed em 2459.2 s. Sem recalibração. O passo efetivo é adaptativo.

**Impacto no artigo:** Controlo de discretização para o caderno de hipóteses.

**Ficheiros no momento do registo:**

- `exp/models/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/analysis/hipoteses/refine.py` — SHA-256 `ad32d99ef4d294d1968cefae62748f449fff9757971d9a0ddd0a0c891c32ecd3`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/models/M1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/models/M1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/models/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/tempo/M1/solar.mod` — SHA-256 `4e84966a565004c1665be4388bf7e78f67a431fcea578143c69caa021a4c5426`

- `exp/runs/verificacao-20261217/tempo/M1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/verificacao-20261217/tempo/M1/run.log` — SHA-256 `3131cefecc537cd7108a68f87bb938ef86e12f06ac1a7932035806f3f92500c5`

- `exp/runs/verificacao-20261217/tempo/M1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/verificacao-20261217/tempo/M1/solar.mesa` — SHA-256 `37284f3e01e6d00c3de8314da827766c13208e25456e355bd73294d4be122a2e`

- `exp/runs/verificacao-20261217/tempo/M1/inlist` — SHA-256 `94a777257a61a52769ee247cc9709f3f2ad83cc52ec5bfbc2e62ca93a27faefd`

- `exp/runs/verificacao-20261217/tempo/M1/freqs_summary.txt` — SHA-256 `7ad624cffd38d7a652daeee520c8f406d7f6307ebf9f6f36855630b82493afae`

- `exp/runs/verificacao-20261217/tempo/M1/solar.profile` — SHA-256 `dfe7623ee49cac93617037bc32475fabbf80ff2b5537023107a23541648877ce`

- `exp/runs/verificacao-20261217/tempo/M1/gyre.log` — SHA-256 `3f5763040cf4355ad8a3bdccb51f662abcf9d2839b62671cac770b8838caf710`

- `exp/runs/verificacao-20261217/tempo/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/tempo/M1/LOGS/history.data` — SHA-256 `a6d310cc84abedc733c65b5f6cdeb8d88dbcfaf385c6c512e80101f0e7f3ad5a`

## AST-20261217T164743-0b4762 — M2 · teste de tempo

**Registo:** 2026-12-17T16:47:43+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Distinguir a dependência espacial da sensibilidade ao teto temporal.

**Método e parâmetros:** max_years_for_timestep=5d7, MESA e GYRE com uma thread. Manter as entradas físicas e o precursor nos rotativos.

**Resultado e limitações:** completed em 2494.8 s. Sem recalibração. O passo efetivo é adaptativo.

**Impacto no artigo:** Controlo de discretização para o caderno de hipóteses.

**Ficheiros no momento do registo:**

- `exp/models/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/analysis/hipoteses/refine.py` — SHA-256 `ad32d99ef4d294d1968cefae62748f449fff9757971d9a0ddd0a0c891c32ecd3`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/models/M2/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/models/M2/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/models/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/tempo/M2/solar.mod` — SHA-256 `7b2def26e6edac0b9e2ebbd6ba2d345e92842e06a1e2086cde1dae3a6c65a125`

- `exp/runs/verificacao-20261217/tempo/M2/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/verificacao-20261217/tempo/M2/run.log` — SHA-256 `22d3cc89be66a2c9fd5b5639a4cedd4f89a51df51112633b60c14f9ac47d77a6`

- `exp/runs/verificacao-20261217/tempo/M2/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/verificacao-20261217/tempo/M2/solar.mesa` — SHA-256 `061fcccf82e47171f01b0e40bded1a503c7e600471b8e2e5fbfaca2cf6f6d12f`

- `exp/runs/verificacao-20261217/tempo/M2/inlist` — SHA-256 `14688b7b39edaeb3440e6f5034f1d6f3775b54bfb83d8bbf44eaf4523fbfebea`

- `exp/runs/verificacao-20261217/tempo/M2/freqs_summary.txt` — SHA-256 `3bb5e877b28ee8ace26934e13ff5e0c9a2b5f1312f733da2d1fdcd7f5173d891`

- `exp/runs/verificacao-20261217/tempo/M2/solar.profile` — SHA-256 `2fc892cb3143f907309a65d87c04d376e23bd46895a5dee2e194f3c1a04cdef7`

- `exp/runs/verificacao-20261217/tempo/M2/gyre.log` — SHA-256 `18bb1e02c86640286d3091eaf507accd03cc1ef6efa0302e5f9974e35443d4ed`

- `exp/runs/verificacao-20261217/tempo/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/tempo/M2/LOGS/history.data` — SHA-256 `5bae7b0fa8e885884a2c7cc12b920919cca7e2884d0ca47c61036d8faf6f95fe`

## AST-20261217T164749-5aedcb — Critério de conclusão do catálogo nativo

**Registo:** 2026-12-17T16:47:49+00:00 · **Tipo:** software · **Estado:** completed

**Motivo:** Uma consulta de progresso do controlo temporal M2 falhou porque o cronómetro de um grau já estava no registo, mas ainda não existia freqs_summary.txt.

**Método e parâmetros:** Requerer as oito linhas de tempo e 74 ou 116 modos além das seis linhas de cabeçalho antes de lançar espectros auxiliares. Conferir os oito temporizadores na auditoria final.

**Resultado e limitações:** Nenhum resultado parcial foi lido ou usado. A validação anterior de todos os catálogos de base já tinha confirmado as contagens e a igualdade byte a byte. A alteração reforça a condição de espera em futuras execuções.

**Impacto no artigo:** Sem alteração da física ou dos valores das tabelas.

**Ficheiros no momento do registo:**

- `exp/analysis/hipoteses/audit_run.py` — SHA-256 `1139eaa56a9e39fc89bb756ce260efb03846520d2bf03e19568e975ac3941afc`

- `exp/analysis/hipoteses/spectra.py` — SHA-256 `04368b00181c4743d4738bd7312f5309de1581276becb9f07bb0c2c5cef087a0`

- `exp/runs/verificacao-20261217/audit_run.before.py` — SHA-256 `7444e81758bab62056cd3a5b2986c3ce91a46ebfdd47979c619201602996c363`

- `exp/runs/verificacao-20261217/spectra.before.py` — SHA-256 `40ae67bc6c23e29a2df9ae0e4ac8181c9641e0c5196c67f86620773db272fe84`

- `exp/runs/verificacao-20261217/base/M1/gyre.log` — SHA-256 `3b14466223a659f94561dcdd77a07b64a9f6098e2091a91a32840e6d336c6988`

- `exp/runs/verificacao-20261217/base/M2/gyre.log` — SHA-256 `a68466a7ea008ba66c8a60f6926905f8ede05bd12d116791d05dd437fa831424`

- `exp/runs/verificacao-20261217/base/M3/gyre.log` — SHA-256 `658a034c0d330b9ca6e8ddc9bc3784bebdd1821b67f0dda2f5bf24938e47e948`

- `exp/runs/verificacao-20261217/base/M4/gyre.log` — SHA-256 `4c0ae7c5c0495728fdfe52b0460e6aa203172ba8bf78086030ad34d89d6999ce`

- `exp/runs/verificacao-20261217/tempo/M2/gyre.log` — SHA-256 `18bb1e02c86640286d3091eaf507accd03cc1ef6efa0302e5f9974e35443d4ed`

## AST-20261217T165325-a28850 — M2 · teste de malha

**Registo:** 2026-12-17T16:53:25+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Distinguir a dependência espacial da sensibilidade ao teto temporal.

**Método e parâmetros:** mesh_delta_coeff=.70d0, MESA e GYRE com uma thread. Manter as entradas físicas e o precursor nos rotativos.

**Resultado e limitações:** completed em 2836.1 s. Sem recalibração. O passo efetivo é adaptativo.

**Impacto no artigo:** Controlo de discretização para o caderno de hipóteses.

**Ficheiros no momento do registo:**

- `exp/models/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/analysis/hipoteses/refine.py` — SHA-256 `ad32d99ef4d294d1968cefae62748f449fff9757971d9a0ddd0a0c891c32ecd3`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/models/M2/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/models/M2/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/models/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/malha/M2/solar.mod` — SHA-256 `7ac98872f834b1dada20933fa31a664e77659bac003d2210bd1d09f32b707812`

- `exp/runs/verificacao-20261217/malha/M2/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/verificacao-20261217/malha/M2/run.log` — SHA-256 `505004e0949d26afea90f51f0f3eb38353782dbb7dad8ef5cb66a8c8b254a5aa`

- `exp/runs/verificacao-20261217/malha/M2/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/verificacao-20261217/malha/M2/solar.mesa` — SHA-256 `b825f2761601293c1c438d4704c5f8b6d0d50ba0c89ae84588413fdb1c66845e`

- `exp/runs/verificacao-20261217/malha/M2/inlist` — SHA-256 `c1e3884e81305dd558cf2c75043bee2054fbf30436cdeee66e6e4abdac7f68e2`

- `exp/runs/verificacao-20261217/malha/M2/freqs_summary.txt` — SHA-256 `c9b657526c3fd2af69de4a8a1437164ca2f17f03aba88e0d241a89367dfcb0da`

- `exp/runs/verificacao-20261217/malha/M2/solar.profile` — SHA-256 `07c7340a97caffbac7a043184ace141e385fbb1f491c163dcae2c8717a529c60`

- `exp/runs/verificacao-20261217/malha/M2/gyre.log` — SHA-256 `53072c8a1d0e761bfc5fb5d133fe0d35b8f68fd6eaf7d2abdd0eaf6466b8a398`

- `exp/runs/verificacao-20261217/malha/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/malha/M2/LOGS/history.data` — SHA-256 `18eded3c7247d09dc3caa27744ac43bf30284b661a1050f4a887db8674bbf855`

## AST-20261217T165353-812ead — M1 · teste de malha

**Registo:** 2026-12-17T16:53:53+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Distinguir a dependência espacial da sensibilidade ao teto temporal.

**Método e parâmetros:** mesh_delta_coeff=.70d0, MESA e GYRE com uma thread. Manter as entradas físicas e o precursor nos rotativos.

**Resultado e limitações:** completed em 2864.1 s. Sem recalibração. O passo efetivo é adaptativo.

**Impacto no artigo:** Controlo de discretização para o caderno de hipóteses.

**Ficheiros no momento do registo:**

- `exp/models/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/analysis/hipoteses/refine.py` — SHA-256 `ad32d99ef4d294d1968cefae62748f449fff9757971d9a0ddd0a0c891c32ecd3`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/models/M1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/models/M1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/models/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/malha/M1/solar.mod` — SHA-256 `880bca1061c1d34e3d1dc62a21ca11b0abbc0a9c51b89b2d66918a819e29a36e`

- `exp/runs/verificacao-20261217/malha/M1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/verificacao-20261217/malha/M1/run.log` — SHA-256 `9ee5bbe63008a88ba395970c111a5570768009a7b3057ac3b67f99d73024851f`

- `exp/runs/verificacao-20261217/malha/M1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/verificacao-20261217/malha/M1/solar.mesa` — SHA-256 `95489f36915d19cd0079feaaa5fbe24183345b23bcc158aa1b52a7ebcba0abfd`

- `exp/runs/verificacao-20261217/malha/M1/inlist` — SHA-256 `717d74abeb2706b35f12c557c7908bde90dfa4518979874271b3879eedcccdbf`

- `exp/runs/verificacao-20261217/malha/M1/freqs_summary.txt` — SHA-256 `bed425918007ddc76b6e6baf6694febb0dfdc578cbbef32da574403aa6937891`

- `exp/runs/verificacao-20261217/malha/M1/solar.profile` — SHA-256 `b4b454a55d366cac39679c1a494bf831c53f1f84efc24664929e55f50fdad182`

- `exp/runs/verificacao-20261217/malha/M1/gyre.log` — SHA-256 `3015701eac3c7b8d24f0665ab5828e62a7d5c8dcf13eef3c515fc0b65ae05e29`

- `exp/runs/verificacao-20261217/malha/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/malha/M1/LOGS/history.data` — SHA-256 `7ab85c91255ad67f8fbe0ae169bfd218148e1953adc6919f78e4fde1e98f797b`

## AST-20261217T171425-60b53a — M4 · teste de malha

**Registo:** 2026-12-17T17:14:25+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Distinguir a dependência espacial da sensibilidade ao teto temporal.

**Método e parâmetros:** mesh_delta_coeff=.55d0, MESA e GYRE com uma thread. Manter as entradas físicas e o precursor nos rotativos.

**Resultado e limitações:** completed em 1636.8 s. Sem recalibração. O passo efetivo é adaptativo.

**Impacto no artigo:** Controlo de discretização para o caderno de hipóteses.

**Ficheiros no momento do registo:**

- `exp/models/M4/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `exp/runs/verificacao-20261217/base/rotation/star` — SHA-256 `2c6eadcda50be11602eecddcc75603d308419e3cbbdf2ae7cb8a24c2ff36080f`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/analysis/hipoteses/refine.py` — SHA-256 `ad32d99ef4d294d1968cefae62748f449fff9757971d9a0ddd0a0c891c32ecd3`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/models/M4/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/models/M4/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/models/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/models/M4/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/runs/verificacao-20261217/malha/M4/solar.mod` — SHA-256 `1789cce325adaeacedfa44f9e32a24f28864e55bb8e0b2d7625fe1d510e8c94e`

- `exp/runs/verificacao-20261217/malha/M4/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/runs/verificacao-20261217/malha/M4/run.log` — SHA-256 `9586791ea0d8ad600ffcc890bf0109ccb341f9d0612fe842a258f39b3dc6c1fb`

- `exp/runs/verificacao-20261217/malha/M4/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/runs/verificacao-20261217/malha/M4/solar.mesa` — SHA-256 `e585807bc73beb0342e41265bf7e17309979666ee80f82936107ff8b50058ddf`

- `exp/runs/verificacao-20261217/malha/M4/inlist` — SHA-256 `90474891c0eded3cfea57160474983d523c6f5ac11b4f6cfb3e5ceb36a5f0237`

- `exp/runs/verificacao-20261217/malha/M4/freqs_summary.txt` — SHA-256 `7d61a0e881a0171dcec140131d3f944b7156545b195473b1c06f86dbec45ce6f`

- `exp/runs/verificacao-20261217/malha/M4/solar.profile` — SHA-256 `eef0c2f79172fa79d3329553b2e7530c1c68f909e01769b74a13bc43dcaa7191`

- `exp/runs/verificacao-20261217/malha/M4/gyre.log` — SHA-256 `0d07634b981db55e329f36a4f0d9ed5f0fe3fdace27b8d338180d2cef9c73edb`

- `exp/runs/verificacao-20261217/malha/M4/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/runs/verificacao-20261217/malha/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/malha/M4/LOGS/history.data` — SHA-256 `337d74a2850f1c81fa8b42d5065846e86e0678d799edf858ec06036ebc1599da`

## AST-20261217T171426-fb758b — Análise de quatro modelos · malha

**Registo:** 2026-12-17T17:14:26+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Recalcular os diagnósticos diretamente dos perfis e espectros da campanha.

**Método e parâmetros:** Basu com PCHIP, 36 centros, razões 16–22 em frequência, coeficientes Ball–Gizon por dipolos BiSON e 27 modos de teste onde há inércias. Rotação sideral e sinódica separadas.

**Resultado e limitações:** Verificações de idade, massa e som concluídas. Os resultados de cada resolução ficam em tabelas distintas.

**Impacto no artigo:** As comparações válidas são internas aos pares. A dispersão entre resoluções não é um intervalo de confiança.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/metrics.py` — SHA-256 `22a8f5a1f6606491ac3155a01f73de47cfcec8f59a5f796b2dbc535f075b7f90`

- `exp/runs/verificacao-20261217/malha/M1/inlist` — SHA-256 `717d74abeb2706b35f12c557c7908bde90dfa4518979874271b3879eedcccdbf`

- `exp/runs/verificacao-20261217/malha/M1/solar.mesa` — SHA-256 `95489f36915d19cd0079feaaa5fbe24183345b23bcc158aa1b52a7ebcba0abfd`

- `exp/runs/verificacao-20261217/malha/M1/run.log` — SHA-256 `9ee5bbe63008a88ba395970c111a5570768009a7b3057ac3b67f99d73024851f`

- `exp/runs/verificacao-20261217/malha/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/malha/M1/LOGS/history.data` — SHA-256 `7ab85c91255ad67f8fbe0ae169bfd218148e1953adc6919f78e4fde1e98f797b`

- `exp/runs/verificacao-20261217/malha/M1/solar.profile` — SHA-256 `b4b454a55d366cac39679c1a494bf831c53f1f84efc24664929e55f50fdad182`

- `exp/runs/verificacao-20261217/malha/M1/freqs_summary.txt` — SHA-256 `bed425918007ddc76b6e6baf6694febb0dfdc578cbbef32da574403aa6937891`

- `exp/runs/verificacao-20261217/malha/M2/inlist` — SHA-256 `c1e3884e81305dd558cf2c75043bee2054fbf30436cdeee66e6e4abdac7f68e2`

- `exp/runs/verificacao-20261217/malha/M2/solar.mesa` — SHA-256 `b825f2761601293c1c438d4704c5f8b6d0d50ba0c89ae84588413fdb1c66845e`

- `exp/runs/verificacao-20261217/malha/M2/run.log` — SHA-256 `505004e0949d26afea90f51f0f3eb38353782dbb7dad8ef5cb66a8c8b254a5aa`

- `exp/runs/verificacao-20261217/malha/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/malha/M2/LOGS/history.data` — SHA-256 `18eded3c7247d09dc3caa27744ac43bf30284b661a1050f4a887db8674bbf855`

- `exp/runs/verificacao-20261217/malha/M2/solar.profile` — SHA-256 `07c7340a97caffbac7a043184ace141e385fbb1f491c163dcae2c8717a529c60`

- `exp/runs/verificacao-20261217/malha/M2/freqs_summary.txt` — SHA-256 `c9b657526c3fd2af69de4a8a1437164ca2f17f03aba88e0d241a89367dfcb0da`

- `exp/runs/verificacao-20261217/malha/M3/inlist` — SHA-256 `5809787bab407a4ffa5f5fd522e43fc980e8644f75bc8aee391b0f1d10fdadd4`

- `exp/runs/verificacao-20261217/malha/M3/solar.mesa` — SHA-256 `4119ff30c7e5a4b7a96a29cd9f63c732527ef906621d12fea10c364dccc4d653`

- `exp/runs/verificacao-20261217/malha/M3/run.log` — SHA-256 `30c6ef0e963d72c56400251f68e4af147ade1d5a7d78ddadfa259cdc346fe679`

- `exp/runs/verificacao-20261217/malha/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/malha/M3/LOGS/history.data` — SHA-256 `604d2a39fc4c1f9898fb0737292d7ab5f37e8045fa772f38351a482e03d12355`

- `exp/runs/verificacao-20261217/malha/M3/solar.profile` — SHA-256 `06dfd22047ef951dd1067ffe56c6eb04e27ac9815281b0c8b2e767d3a49e3ac6`

- `exp/runs/verificacao-20261217/malha/M3/freqs_summary.txt` — SHA-256 `72b4955355b8e7f49d99713ac5ca7134d08225f6ce73209d12cb339eaae8cd1d`

- `exp/runs/verificacao-20261217/malha/M4/inlist` — SHA-256 `90474891c0eded3cfea57160474983d523c6f5ac11b4f6cfb3e5ceb36a5f0237`

- `exp/runs/verificacao-20261217/malha/M4/solar.mesa` — SHA-256 `e585807bc73beb0342e41265bf7e17309979666ee80f82936107ff8b50058ddf`

- `exp/runs/verificacao-20261217/malha/M4/run.log` — SHA-256 `9586791ea0d8ad600ffcc890bf0109ccb341f9d0612fe842a258f39b3dc6c1fb`

- `exp/runs/verificacao-20261217/malha/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/malha/M4/LOGS/history.data` — SHA-256 `337d74a2850f1c81fa8b42d5065846e86e0678d799edf858ec06036ebc1599da`

- `exp/runs/verificacao-20261217/malha/M4/solar.profile` — SHA-256 `eef0c2f79172fa79d3329553b2e7530c1c68f909e01769b74a13bc43dcaa7191`

- `exp/runs/verificacao-20261217/malha/M4/freqs_summary.txt` — SHA-256 `7d61a0e881a0171dcec140131d3f944b7156545b195473b1c06f86dbec45ce6f`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `meta/student_project-package_26-27/SoundSpeed/basu_09.txt` — SHA-256 `accb9f0df84adf868b139f4a2f746e10bd02cd56290f42b60fec7e270c30cb78`

- `exp/runs/golf-t2yv3pt9/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/analysis/diagnostics.py` — SHA-256 `8709796f789a6f297eec501a533dd4e73c971af3420a97a8921c012cdef56cee`

- `exp/runs/verificacao-20261217/resultados/modelos_malha.csv` — SHA-256 `50a8f769f3772037063ee5af6e54816fdf715d9b39f36fcbaaee4bf33adc5f3f`

- `exp/runs/verificacao-20261217/resultados/modos_malha.csv` — SHA-256 `9237f26dafe7a531684529e458784cd408182f6ac812b6a6d126548d2ecfca28`

- `exp/runs/verificacao-20261217/resultados/razoes_malha.csv` — SHA-256 `ad19002ac665ca20f1364c4e251fa2ab4db6212932cb454c9ce4ee30a8bf5062`

- `exp/runs/verificacao-20261217/resultados/som_malha.csv` — SHA-256 `d36b206cae64460d56fa839c0d587e3c0545ed52aa32e0a8eb1143bd4cf30ff5`

- `exp/runs/verificacao-20261217/resultados/superficie_malha.csv` — SHA-256 `67d03ad9f3b3378d6fe09dcece3803da6be8a8c83598b9ff0a8bab2076504232`

## AST-20261217T171433-ab350e — Desdobramento com amplitude livre · malha

**Registo:** 2026-12-17T17:14:33+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Distinguir a taxa média da forma prevista por M3 e M4.

**Método e parâmetros:** Otimização do espectro em 18 pares e 27 modos não radiais com componentes fixas ou fator de escala sideral positivo. Na referência, 100 pares de injeções com a mesma realização de ruído por par, máscara de quatro dias, 2 hipóteses por perfil.

**Resultado e limitações:** Ajustes terminados. Os testes de recuperação são condicionais ao modelo simétrico de picos. Não equivalem a observações independentes.

**Impacto no artigo:** A comparação física com parâmetros fixos é distinta de ajustar posteriormente a amplitude.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/rotation.py` — SHA-256 `d3bfac0c51e179b71fd632300573f49bc4b8fbe060c36d871fd63090bef5329d`

- `exp/runs/verificacao-20261217/malha/M3/freqs_summary.txt` — SHA-256 `72b4955355b8e7f49d99713ac5ca7134d08225f6ce73209d12cb339eaae8cd1d`

- `exp/runs/verificacao-20261217/malha/M4/freqs_summary.txt` — SHA-256 `7d61a0e881a0171dcec140131d3f944b7156545b195473b1c06f86dbec45ce6f`

- `exp/runs/golf-t2yv3pt9/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/runs/golf-t2yv3pt9/obs/primary.npz` — SHA-256 `75666614bf55a5becae42617fb7aa3d19f45357ba8ba697e144f9f2d9222e4f5`

- `exp/runs/verificacao-20261217/resultados/rotation_malha.csv` — SHA-256 `572a62a57757cf556f4cac9a957ef865c88f36d1073efe5470fbacc9749f2888`

## AST-20261217T171743-b41c49 — M3 · teste de tempo

**Registo:** 2026-12-17T17:17:43+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Distinguir a dependência espacial da sensibilidade ao teto temporal.

**Método e parâmetros:** max_years_for_timestep=1.25d7, MESA e GYRE com uma thread. Manter as entradas físicas e o precursor nos rotativos.

**Resultado e limitações:** completed em 1974.4 s. Sem recalibração. O passo efetivo é adaptativo.

**Impacto no artigo:** Controlo de discretização para o caderno de hipóteses.

**Ficheiros no momento do registo:**

- `exp/models/M3/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `exp/runs/verificacao-20261217/base/rotation/star` — SHA-256 `2c6eadcda50be11602eecddcc75603d308419e3cbbdf2ae7cb8a24c2ff36080f`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/analysis/hipoteses/refine.py` — SHA-256 `ad32d99ef4d294d1968cefae62748f449fff9757971d9a0ddd0a0c891c32ecd3`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/models/M3/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/models/M3/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/models/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/models/M3/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/runs/verificacao-20261217/tempo/M3/solar.mod` — SHA-256 `f13aee05af9126efda7e46526e87f0ba890e745c5aa8a28b940d51f89d7187aa`

- `exp/runs/verificacao-20261217/tempo/M3/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/runs/verificacao-20261217/tempo/M3/run.log` — SHA-256 `dc74c75f3eeb4e1647122ab8eae50dd2c4de40669747771d51940239b08acbd2`

- `exp/runs/verificacao-20261217/tempo/M3/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/runs/verificacao-20261217/tempo/M3/solar.mesa` — SHA-256 `0c7b8b97a2ccb85266411e82168d577a8f982f23b7840101362c509ba763189c`

- `exp/runs/verificacao-20261217/tempo/M3/inlist` — SHA-256 `c1f49b7bb06d4969eae8dd425b2e622a570f0678bdafdaaca043a846c4c14687`

- `exp/runs/verificacao-20261217/tempo/M3/freqs_summary.txt` — SHA-256 `245cf397feac253b81b15765e0b704279fce3fdfe8f0f861de643774f9fbbdc7`

- `exp/runs/verificacao-20261217/tempo/M3/solar.profile` — SHA-256 `5ca93979710e78d4e248efe9596d94f8332abf2a3d7109cbfa964b1c6a0b627f`

- `exp/runs/verificacao-20261217/tempo/M3/gyre.log` — SHA-256 `a0be9f25f14c5817a9facdf75414a689b804c17016cc422b289f87077986c295`

- `exp/runs/verificacao-20261217/tempo/M3/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/runs/verificacao-20261217/tempo/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/tempo/M3/LOGS/history.data` — SHA-256 `bb8f4a89fa52ccea94b55e04d8c221b7f881089c5dd54cbfe4dcd5ea62644968`

## AST-20261217T171927-b53127 — M4 · teste de tempo

**Registo:** 2026-12-17T17:19:27+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Distinguir a dependência espacial da sensibilidade ao teto temporal.

**Método e parâmetros:** max_years_for_timestep=1.25d7, MESA e GYRE com uma thread. Manter as entradas físicas e o precursor nos rotativos.

**Resultado e limitações:** completed em 1902.9 s. Sem recalibração. O passo efetivo é adaptativo.

**Impacto no artigo:** Controlo de discretização para o caderno de hipóteses.

**Ficheiros no momento do registo:**

- `exp/models/M4/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `exp/runs/verificacao-20261217/base/rotation/star` — SHA-256 `2c6eadcda50be11602eecddcc75603d308419e3cbbdf2ae7cb8a24c2ff36080f`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/analysis/hipoteses/refine.py` — SHA-256 `ad32d99ef4d294d1968cefae62748f449fff9757971d9a0ddd0a0c891c32ecd3`

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/models/M4/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/models/M4/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/models/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/models/M4/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/runs/verificacao-20261217/tempo/M4/solar.mod` — SHA-256 `db775d6dad690c878c56298a5d7726ca04676206b78db3d225f12c5d0af1f102`

- `exp/runs/verificacao-20261217/tempo/M4/history_columns.list` — SHA-256 `23df3ecf64cc1629f9916ec88a71858cc499562ddb2fb44ef8c03c37ae3378af`

- `exp/runs/verificacao-20261217/tempo/M4/run.log` — SHA-256 `610b0c99b522d99b68038e70c3e984cdb2f746d0dfcd5410551f975e5790c375`

- `exp/runs/verificacao-20261217/tempo/M4/profile_columns.list` — SHA-256 `b6277ed567759e386b82b85ed6b0ec81f6aa0fbc86da61ec56d77808bee7c981`

- `exp/runs/verificacao-20261217/tempo/M4/solar.mesa` — SHA-256 `a820cfca9c76e43e2db6d07c204b852c764ec3d292aa882a67c922ac0cd85d19`

- `exp/runs/verificacao-20261217/tempo/M4/inlist` — SHA-256 `e41ccdc1439872edfdd64b760792b2b26bbdb55c60eb3cab83d967bf38c6b6fc`

- `exp/runs/verificacao-20261217/tempo/M4/freqs_summary.txt` — SHA-256 `5697b8739f84a6bf98fafaa04fbedbba92d3f140957d732675dd954d18ba263e`

- `exp/runs/verificacao-20261217/tempo/M4/solar.profile` — SHA-256 `a9180ba28732825a62ab9bf65409d7be3c15fb0ae0b9ac0e51b7f8924f086714`

- `exp/runs/verificacao-20261217/tempo/M4/gyre.log` — SHA-256 `8f94edbe12fa66dc27e56f429a670dc61c43108e73f0e5c05c74350fb69c3094`

- `exp/runs/verificacao-20261217/tempo/M4/initial.mod` — SHA-256 `da3d904b5197ee6a82f4496e0ba8a565c5d6088092aa8511cfc7611f618c4f85`

- `exp/runs/verificacao-20261217/tempo/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/tempo/M4/LOGS/history.data` — SHA-256 `cf43221a786b585b5a09be386aec248da2f2406b9eecebf1622c73a1d29d9619`

## AST-20261217T171938-c711e4 — Análise de quatro modelos · tempo

**Registo:** 2026-12-17T17:19:38+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Recalcular os diagnósticos diretamente dos perfis e espectros da campanha.

**Método e parâmetros:** Basu com PCHIP, 36 centros, razões 16–22 em frequência, coeficientes Ball–Gizon por dipolos BiSON e 27 modos de teste onde há inércias. Rotação sideral e sinódica separadas.

**Resultado e limitações:** Verificações de idade, massa e som concluídas. Os resultados de cada resolução ficam em tabelas distintas.

**Impacto no artigo:** As comparações válidas são internas aos pares. A dispersão entre resoluções não é um intervalo de confiança.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/metrics.py` — SHA-256 `22a8f5a1f6606491ac3155a01f73de47cfcec8f59a5f796b2dbc535f075b7f90`

- `exp/runs/verificacao-20261217/tempo/M1/inlist` — SHA-256 `94a777257a61a52769ee247cc9709f3f2ad83cc52ec5bfbc2e62ca93a27faefd`

- `exp/runs/verificacao-20261217/tempo/M1/solar.mesa` — SHA-256 `37284f3e01e6d00c3de8314da827766c13208e25456e355bd73294d4be122a2e`

- `exp/runs/verificacao-20261217/tempo/M1/run.log` — SHA-256 `3131cefecc537cd7108a68f87bb938ef86e12f06ac1a7932035806f3f92500c5`

- `exp/runs/verificacao-20261217/tempo/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/tempo/M1/LOGS/history.data` — SHA-256 `a6d310cc84abedc733c65b5f6cdeb8d88dbcfaf385c6c512e80101f0e7f3ad5a`

- `exp/runs/verificacao-20261217/tempo/M1/solar.profile` — SHA-256 `dfe7623ee49cac93617037bc32475fabbf80ff2b5537023107a23541648877ce`

- `exp/runs/verificacao-20261217/tempo/M1/freqs_summary.txt` — SHA-256 `7ad624cffd38d7a652daeee520c8f406d7f6307ebf9f6f36855630b82493afae`

- `exp/runs/verificacao-20261217/tempo/M2/inlist` — SHA-256 `14688b7b39edaeb3440e6f5034f1d6f3775b54bfb83d8bbf44eaf4523fbfebea`

- `exp/runs/verificacao-20261217/tempo/M2/solar.mesa` — SHA-256 `061fcccf82e47171f01b0e40bded1a503c7e600471b8e2e5fbfaca2cf6f6d12f`

- `exp/runs/verificacao-20261217/tempo/M2/run.log` — SHA-256 `22d3cc89be66a2c9fd5b5639a4cedd4f89a51df51112633b60c14f9ac47d77a6`

- `exp/runs/verificacao-20261217/tempo/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/tempo/M2/LOGS/history.data` — SHA-256 `5bae7b0fa8e885884a2c7cc12b920919cca7e2884d0ca47c61036d8faf6f95fe`

- `exp/runs/verificacao-20261217/tempo/M2/solar.profile` — SHA-256 `2fc892cb3143f907309a65d87c04d376e23bd46895a5dee2e194f3c1a04cdef7`

- `exp/runs/verificacao-20261217/tempo/M2/freqs_summary.txt` — SHA-256 `3bb5e877b28ee8ace26934e13ff5e0c9a2b5f1312f733da2d1fdcd7f5173d891`

- `exp/runs/verificacao-20261217/tempo/M3/inlist` — SHA-256 `c1f49b7bb06d4969eae8dd425b2e622a570f0678bdafdaaca043a846c4c14687`

- `exp/runs/verificacao-20261217/tempo/M3/solar.mesa` — SHA-256 `0c7b8b97a2ccb85266411e82168d577a8f982f23b7840101362c509ba763189c`

- `exp/runs/verificacao-20261217/tempo/M3/run.log` — SHA-256 `dc74c75f3eeb4e1647122ab8eae50dd2c4de40669747771d51940239b08acbd2`

- `exp/runs/verificacao-20261217/tempo/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/tempo/M3/LOGS/history.data` — SHA-256 `bb8f4a89fa52ccea94b55e04d8c221b7f881089c5dd54cbfe4dcd5ea62644968`

- `exp/runs/verificacao-20261217/tempo/M3/solar.profile` — SHA-256 `5ca93979710e78d4e248efe9596d94f8332abf2a3d7109cbfa964b1c6a0b627f`

- `exp/runs/verificacao-20261217/tempo/M3/freqs_summary.txt` — SHA-256 `245cf397feac253b81b15765e0b704279fce3fdfe8f0f861de643774f9fbbdc7`

- `exp/runs/verificacao-20261217/tempo/M4/inlist` — SHA-256 `e41ccdc1439872edfdd64b760792b2b26bbdb55c60eb3cab83d967bf38c6b6fc`

- `exp/runs/verificacao-20261217/tempo/M4/solar.mesa` — SHA-256 `a820cfca9c76e43e2db6d07c204b852c764ec3d292aa882a67c922ac0cd85d19`

- `exp/runs/verificacao-20261217/tempo/M4/run.log` — SHA-256 `610b0c99b522d99b68038e70c3e984cdb2f746d0dfcd5410551f975e5790c375`

- `exp/runs/verificacao-20261217/tempo/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/tempo/M4/LOGS/history.data` — SHA-256 `cf43221a786b585b5a09be386aec248da2f2406b9eecebf1622c73a1d29d9619`

- `exp/runs/verificacao-20261217/tempo/M4/solar.profile` — SHA-256 `a9180ba28732825a62ab9bf65409d7be3c15fb0ae0b9ac0e51b7f8924f086714`

- `exp/runs/verificacao-20261217/tempo/M4/freqs_summary.txt` — SHA-256 `5697b8739f84a6bf98fafaa04fbedbba92d3f140957d732675dd954d18ba263e`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `meta/student_project-package_26-27/SoundSpeed/basu_09.txt` — SHA-256 `accb9f0df84adf868b139f4a2f746e10bd02cd56290f42b60fec7e270c30cb78`

- `exp/runs/golf-t2yv3pt9/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/analysis/diagnostics.py` — SHA-256 `8709796f789a6f297eec501a533dd4e73c971af3420a97a8921c012cdef56cee`

- `exp/runs/verificacao-20261217/resultados/modelos_tempo.csv` — SHA-256 `a580bbeda3841977994798e9749af0ffdd64315c9951d32ace799410e4d137c4`

- `exp/runs/verificacao-20261217/resultados/modos_tempo.csv` — SHA-256 `1738aa7952e99a8f14757e03bc8bc1c755f193f715312a635449313f20ceeca6`

- `exp/runs/verificacao-20261217/resultados/razoes_tempo.csv` — SHA-256 `2bcd611640387ad9020263765803e684948f527ce947c928fa4fdfdb0df4ee47`

- `exp/runs/verificacao-20261217/resultados/som_tempo.csv` — SHA-256 `20c8e2ac02145fbe5a1e9dc210edbc080fb92fafc513e99070ffdb91d412be1d`

- `exp/runs/verificacao-20261217/resultados/superficie_tempo.csv` — SHA-256 `f951eedc0c01434d34e7342e5c6c36de9be02b3dde86376ec0e21fc8d9ab28f5`

## AST-20261217T171942-92ee63 — Desdobramento com amplitude livre · tempo

**Registo:** 2026-12-17T17:19:42+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Distinguir a taxa média da forma prevista por M3 e M4.

**Método e parâmetros:** Otimização do espectro em 18 pares e 27 modos não radiais com componentes fixas ou fator de escala sideral positivo. Na referência, 100 pares de injeções com a mesma realização de ruído por par, máscara de quatro dias, 2 hipóteses por perfil.

**Resultado e limitações:** Ajustes terminados. Os testes de recuperação são condicionais ao modelo simétrico de picos. Não equivalem a observações independentes.

**Impacto no artigo:** A comparação física com parâmetros fixos é distinta de ajustar posteriormente a amplitude.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/rotation.py` — SHA-256 `d3bfac0c51e179b71fd632300573f49bc4b8fbe060c36d871fd63090bef5329d`

- `exp/runs/verificacao-20261217/tempo/M3/freqs_summary.txt` — SHA-256 `245cf397feac253b81b15765e0b704279fce3fdfe8f0f861de643774f9fbbdc7`

- `exp/runs/verificacao-20261217/tempo/M4/freqs_summary.txt` — SHA-256 `5697b8739f84a6bf98fafaa04fbedbba92d3f140957d732675dd954d18ba263e`

- `exp/runs/golf-t2yv3pt9/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/runs/golf-t2yv3pt9/obs/primary.npz` — SHA-256 `75666614bf55a5becae42617fb7aa3d19f45357ba8ba697e144f9f2d9222e4f5`

- `exp/runs/verificacao-20261217/resultados/rotation_tempo.csv` — SHA-256 `297a87fcddfc19d2fd564f515ed91998048ca0dd75b95dc2c98e55d069879097`

## AST-20261217T171943-565a73 — Auditoria dos doze cálculos solares

**Registo:** 2026-12-17T17:19:43+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Evitar a mistura de conjuntos incompletos e de valores anteriores.

**Método e parâmetros:** Verificar versões, ficheiros, idades, massas, chaves de modos, dois extremos radiais, igualdade dos perfis usados pelo GYRE, precursor, alterações de parâmetros e catálogo GOLF.

**Resultado e limitações:** Verificações concluídas. Os desvios de frequência são máximos absolutos em relação à base arquivada, não limites de erro físico.

**Impacto no artigo:** Os controlos de malha e tempo ficam identificados separadamente.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/audit_run.py` — SHA-256 `1139eaa56a9e39fc89bb756ce260efb03846520d2bf03e19568e975ac3941afc`

- `exp/runs/golf-t2yv3pt9/obs/catalog.csv` — SHA-256 `cdab824a89c7d6753ae27b0bb45726799d5511113b58fbb6f04cb19e2cebde93`

- `exp/runs/golf-l0i6iw58/obs/catalog.csv` — SHA-256 `cdab824a89c7d6753ae27b0bb45726799d5511113b58fbb6f04cb19e2cebde93`

- `exp/runs/golf-t2yv3pt9/obs/mc.csv` — SHA-256 `750090a5d56612000ec2084b6fa56565c15dfd86a3ee71294b3cedfe3ee20bfb`

- `exp/runs/golf-l0i6iw58/obs/mc.csv` — SHA-256 `750090a5d56612000ec2084b6fa56565c15dfd86a3ee71294b3cedfe3ee20bfb`

- `exp/runs/golf-t2yv3pt9/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/runs/golf-l0i6iw58/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/runs/verificacao-20261217/base/M1/solar.profile` — SHA-256 `e70aa5cbc0c04b7953f7213157b55510ba886c4bb3bd47c647fff0614c4256ad`

- `exp/runs/verificacao-20261217/base/M1/solar.mod` — SHA-256 `5c68c09615f04d1dc70267732a151e6deb738b0d083cc973450614ca22654dcf`

- `exp/runs/verificacao-20261217/base/M1/solar.mesa` — SHA-256 `d7386c1acbf4e962095af9c881af2527b8a65c0a1007684f2aa449fe118caf4c`

- `exp/runs/verificacao-20261217/base/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/base/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/runs/verificacao-20261217/base/M1/LOGS/history.data` — SHA-256 `0786693e0454ab3be60ee0345f6614b34285d63fe1bbb1ef792edd9d91ebe489`

- `exp/runs/verificacao-20261217/base/M1/run.log` — SHA-256 `f1210189358152a327cd764ee8bd79d2db0eb1a2374173b514222069908fcfa3`

- `exp/runs/verificacao-20261217/base/M1/gyre.log` — SHA-256 `3b14466223a659f94561dcdd77a07b64a9f6098e2091a91a32840e6d336c6988`

- `exp/runs/verificacao-20261217/base/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/runs/verificacao-20261217/spectra/M1/p_normal/gyre.log` — SHA-256 `d067d112f627fb910fd6a212940e40e08d713ad6b103aef7a4cc5d3f4ee99e7b`

- `exp/runs/verificacao-20261217/spectra/M1/p_normal/freqs_summary.txt` — SHA-256 `1ae82dca1ae304d52716a4dfc49f39de6e43a9c3b72b7dc87b65785b9a36657a`

- `exp/runs/verificacao-20261217/spectra/M1/g_normal/gyre.log` — SHA-256 `5b29e365fc930f72acfae78a0b60cad8b851091e80d68849d2b9b3fa0c54165c`

- `exp/runs/verificacao-20261217/spectra/M1/g_normal/freqs_summary.txt` — SHA-256 `94743a42e7ef7bfd74d12bd6b7ff4e646b2760fcabf5f9b87138a6ed33bbb18c`

- `exp/runs/mesa-1ldkqzlh/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/runs/verificacao-20261217/base/M2/solar.profile` — SHA-256 `8ebb8753d47a1f5d4aa1fdd1849a211f150f9477294a485d0883cde36df3407e`

- `exp/runs/verificacao-20261217/base/M2/solar.mod` — SHA-256 `92e2a465fa022f6465d490b7f9ffc60ebc8b69464c3e2e86bc8eb61bd5acd672`

- `exp/runs/verificacao-20261217/base/M2/solar.mesa` — SHA-256 `05298e58a628fe18e7bace6ed5f63c24e656d7d52e742c76be7ed05c1a3867cb`

- `exp/runs/verificacao-20261217/base/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/base/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/runs/verificacao-20261217/base/M2/LOGS/history.data` — SHA-256 `a1771f2dbd9a66f74252c44a05bed0cdb3144e63d729b3b114ae72fc09a2b8de`

- `exp/runs/verificacao-20261217/base/M2/run.log` — SHA-256 `ad5f6166a38787a5973431c11e9d90b0f34109e70b88cdfec00a0a3f37d013c0`

- `exp/runs/verificacao-20261217/base/M2/gyre.log` — SHA-256 `a68466a7ea008ba66c8a60f6926905f8ede05bd12d116791d05dd437fa831424`

- `exp/runs/verificacao-20261217/base/M2/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/runs/verificacao-20261217/spectra/M2/p_normal/gyre.log` — SHA-256 `54db2dafed98cf2b3caecdcaf39d1982503b636b958a930585156f2cf6852542`

- `exp/runs/verificacao-20261217/spectra/M2/p_normal/freqs_summary.txt` — SHA-256 `85d6a76a7d478697ffa97286f39aea4d22fbd6a52d6964355e0ed84c1a1a9aec`

- `exp/runs/verificacao-20261217/spectra/M2/g_normal/gyre.log` — SHA-256 `a8ff2bf28edbd7482eb427c08bdf7a8b1c59024519c0e5e2f15e5f11ed58c677`

- `exp/runs/verificacao-20261217/spectra/M2/g_normal/freqs_summary.txt` — SHA-256 `7b6664ea5e9badbb34d02a9f68b85e897f47f923c110d8a20383eb83526fd342`

- `exp/runs/mesa-e_6g_6eq/M2/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/runs/verificacao-20261217/base/M3/solar.profile` — SHA-256 `b4910bdf75e50a04bf234dae506c54c38ce571d33097fd0ff28fba8609823dcb`

- `exp/runs/verificacao-20261217/base/M3/solar.mod` — SHA-256 `105bc2c5f85a618bbff6ef47ef613d3836129d98074e1772a78823be374cb2d1`

- `exp/runs/verificacao-20261217/base/M3/solar.mesa` — SHA-256 `2aeac648c2b644b06d63cb4da520a4f49e622d1c3d8f267e574c71f304e3dc8f`

- `exp/runs/verificacao-20261217/base/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/base/M3/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `exp/runs/verificacao-20261217/base/M3/LOGS/history.data` — SHA-256 `9791de6a65273a61fb9965d188b36de8ff3b329d981563a38e3aa0670d32ea55`

- `exp/runs/verificacao-20261217/base/M3/run.log` — SHA-256 `f6d73f2d3e7ea364e6ff8afe8b018a096e960fbd2965aecb70fca17ad04c5a56`

- `exp/runs/verificacao-20261217/base/M3/gyre.log` — SHA-256 `658a034c0d330b9ca6e8ddc9bc3784bebdd1821b67f0dda2f5bf24938e47e948`

- `exp/runs/verificacao-20261217/base/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/verificacao-20261217/spectra/M3/p_normal/gyre.log` — SHA-256 `a52acb76fd44593310f672918bd8202d21f79dc858132e5ba2468f66bce832f3`

- `exp/runs/verificacao-20261217/spectra/M3/p_normal/freqs_summary.txt` — SHA-256 `ab7f73f5136482a870f8b289b6674a9679958d2d8703badaa77a5b48f95fc726`

- `exp/runs/verificacao-20261217/spectra/M3/g_normal/gyre.log` — SHA-256 `02dfd8d1af6531d5e425e4a11cb96215e6ed78959aef9b9d6e83d9dfc6ab3ce9`

- `exp/runs/verificacao-20261217/spectra/M3/g_normal/freqs_summary.txt` — SHA-256 `4e03540f227eaab686cf2b1988e6db0e70f52724b970725a598ecd6190479cdd`

- `exp/runs/mesa-yzwb5626/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/verificacao-20261217/base/M4/solar.profile` — SHA-256 `708af53db78faabfd55e8ec29f02d75660bb73d001a1ca3e81e6da9e52a28fdd`

- `exp/runs/verificacao-20261217/base/M4/solar.mod` — SHA-256 `fe92cef85e7cf386e4311621bfb4ea2f7612200356ac8a6995036733a254d2df`

- `exp/runs/verificacao-20261217/base/M4/solar.mesa` — SHA-256 `8694ceaecfe367455beb1a61aaee9ba891f16f1c23a457a51b3084dcd3950be6`

- `exp/runs/verificacao-20261217/base/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/base/M4/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `exp/runs/verificacao-20261217/base/M4/LOGS/history.data` — SHA-256 `94dd79d7aa6625b125f8a7209f0268fd1d83577692530ce62e7595c6df843e3e`

- `exp/runs/verificacao-20261217/base/M4/run.log` — SHA-256 `c83164fc98a673076dc7de95613b1673b293da50f02e08ecfef01e04676ff249`

- `exp/runs/verificacao-20261217/base/M4/gyre.log` — SHA-256 `4c0ae7c5c0495728fdfe52b0460e6aa203172ba8bf78086030ad34d89d6999ce`

- `exp/runs/verificacao-20261217/base/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/runs/verificacao-20261217/spectra/M4/p_normal/gyre.log` — SHA-256 `31297a8dbe824462ae649619a408110612b1102d9d669ef695c889801e0bbfb3`

- `exp/runs/verificacao-20261217/spectra/M4/p_normal/freqs_summary.txt` — SHA-256 `e1a560add5a2cbc7eb5cfc6a60ed989c0cbaf8cd3ab25d281942215c34db7f38`

- `exp/runs/verificacao-20261217/spectra/M4/g_normal/gyre.log` — SHA-256 `adb7b5f6d5f580cbe5eeefc87281d9632e0a97b9408813fb80c9f6ddb131c7f4`

- `exp/runs/verificacao-20261217/spectra/M4/g_normal/freqs_summary.txt` — SHA-256 `1948e7bba1e3849799b682b1671bf1ca2eb898b6742e1b33b874f52849904bc2`

- `exp/runs/mesa-8z1nt56x/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/runs/verificacao-20261217/resultados/modelos_base.csv` — SHA-256 `5c922b8637801fd2258b003ac51e713c6866483617077f454e8212182ad37c02`

- `exp/runs/verificacao-20261217/malha/M1/solar.profile` — SHA-256 `b4b454a55d366cac39679c1a494bf831c53f1f84efc24664929e55f50fdad182`

- `exp/runs/verificacao-20261217/malha/M1/solar.mod` — SHA-256 `880bca1061c1d34e3d1dc62a21ca11b0abbc0a9c51b89b2d66918a819e29a36e`

- `exp/runs/verificacao-20261217/malha/M1/solar.mesa` — SHA-256 `95489f36915d19cd0079feaaa5fbe24183345b23bcc158aa1b52a7ebcba0abfd`

- `exp/runs/verificacao-20261217/malha/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/malha/M1/inlist` — SHA-256 `717d74abeb2706b35f12c557c7908bde90dfa4518979874271b3879eedcccdbf`

- `exp/runs/verificacao-20261217/malha/M1/LOGS/history.data` — SHA-256 `7ab85c91255ad67f8fbe0ae169bfd218148e1953adc6919f78e4fde1e98f797b`

- `exp/runs/verificacao-20261217/malha/M1/run.log` — SHA-256 `9ee5bbe63008a88ba395970c111a5570768009a7b3057ac3b67f99d73024851f`

- `exp/runs/verificacao-20261217/malha/M1/gyre.log` — SHA-256 `3015701eac3c7b8d24f0665ab5828e62a7d5c8dcf13eef3c515fc0b65ae05e29`

- `exp/runs/verificacao-20261217/malha/M1/freqs_summary.txt` — SHA-256 `bed425918007ddc76b6e6baf6694febb0dfdc578cbbef32da574403aa6937891`

- `exp/runs/verificacao-20261217/malha/M2/solar.profile` — SHA-256 `07c7340a97caffbac7a043184ace141e385fbb1f491c163dcae2c8717a529c60`

- `exp/runs/verificacao-20261217/malha/M2/solar.mod` — SHA-256 `7ac98872f834b1dada20933fa31a664e77659bac003d2210bd1d09f32b707812`

- `exp/runs/verificacao-20261217/malha/M2/solar.mesa` — SHA-256 `b825f2761601293c1c438d4704c5f8b6d0d50ba0c89ae84588413fdb1c66845e`

- `exp/runs/verificacao-20261217/malha/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/malha/M2/inlist` — SHA-256 `c1e3884e81305dd558cf2c75043bee2054fbf30436cdeee66e6e4abdac7f68e2`

- `exp/runs/verificacao-20261217/malha/M2/LOGS/history.data` — SHA-256 `18eded3c7247d09dc3caa27744ac43bf30284b661a1050f4a887db8674bbf855`

- `exp/runs/verificacao-20261217/malha/M2/run.log` — SHA-256 `505004e0949d26afea90f51f0f3eb38353782dbb7dad8ef5cb66a8c8b254a5aa`

- `exp/runs/verificacao-20261217/malha/M2/gyre.log` — SHA-256 `53072c8a1d0e761bfc5fb5d133fe0d35b8f68fd6eaf7d2abdd0eaf6466b8a398`

- `exp/runs/verificacao-20261217/malha/M2/freqs_summary.txt` — SHA-256 `c9b657526c3fd2af69de4a8a1437164ca2f17f03aba88e0d241a89367dfcb0da`

- `exp/runs/verificacao-20261217/malha/M3/solar.profile` — SHA-256 `06dfd22047ef951dd1067ffe56c6eb04e27ac9815281b0c8b2e767d3a49e3ac6`

- `exp/runs/verificacao-20261217/malha/M3/solar.mod` — SHA-256 `8c6caa7b1f764229c87507d520029849e892fd92d3edc0a9d598e731c8405cd5`

- `exp/runs/verificacao-20261217/malha/M3/solar.mesa` — SHA-256 `4119ff30c7e5a4b7a96a29cd9f63c732527ef906621d12fea10c364dccc4d653`

- `exp/runs/verificacao-20261217/malha/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/malha/M3/inlist` — SHA-256 `5809787bab407a4ffa5f5fd522e43fc980e8644f75bc8aee391b0f1d10fdadd4`

- `exp/runs/verificacao-20261217/malha/M3/LOGS/history.data` — SHA-256 `604d2a39fc4c1f9898fb0737292d7ab5f37e8045fa772f38351a482e03d12355`

- `exp/runs/verificacao-20261217/malha/M3/run.log` — SHA-256 `30c6ef0e963d72c56400251f68e4af147ade1d5a7d78ddadfa259cdc346fe679`

- `exp/runs/verificacao-20261217/malha/M3/gyre.log` — SHA-256 `043d794294fbea69d59f3a330610768283500d4dc096fd978db0a7fe8e503f7e`

- `exp/runs/verificacao-20261217/malha/M3/freqs_summary.txt` — SHA-256 `72b4955355b8e7f49d99713ac5ca7134d08225f6ce73209d12cb339eaae8cd1d`

- `exp/runs/verificacao-20261217/malha/M4/solar.profile` — SHA-256 `eef0c2f79172fa79d3329553b2e7530c1c68f909e01769b74a13bc43dcaa7191`

- `exp/runs/verificacao-20261217/malha/M4/solar.mod` — SHA-256 `1789cce325adaeacedfa44f9e32a24f28864e55bb8e0b2d7625fe1d510e8c94e`

- `exp/runs/verificacao-20261217/malha/M4/solar.mesa` — SHA-256 `e585807bc73beb0342e41265bf7e17309979666ee80f82936107ff8b50058ddf`

- `exp/runs/verificacao-20261217/malha/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/malha/M4/inlist` — SHA-256 `90474891c0eded3cfea57160474983d523c6f5ac11b4f6cfb3e5ceb36a5f0237`

- `exp/runs/verificacao-20261217/malha/M4/LOGS/history.data` — SHA-256 `337d74a2850f1c81fa8b42d5065846e86e0678d799edf858ec06036ebc1599da`

- `exp/runs/verificacao-20261217/malha/M4/run.log` — SHA-256 `9586791ea0d8ad600ffcc890bf0109ccb341f9d0612fe842a258f39b3dc6c1fb`

- `exp/runs/verificacao-20261217/malha/M4/gyre.log` — SHA-256 `0d07634b981db55e329f36a4f0d9ed5f0fe3fdace27b8d338180d2cef9c73edb`

- `exp/runs/verificacao-20261217/malha/M4/freqs_summary.txt` — SHA-256 `7d61a0e881a0171dcec140131d3f944b7156545b195473b1c06f86dbec45ce6f`

- `exp/runs/verificacao-20261217/resultados/modelos_malha.csv` — SHA-256 `50a8f769f3772037063ee5af6e54816fdf715d9b39f36fcbaaee4bf33adc5f3f`

- `exp/runs/verificacao-20261217/tempo/M1/solar.profile` — SHA-256 `dfe7623ee49cac93617037bc32475fabbf80ff2b5537023107a23541648877ce`

- `exp/runs/verificacao-20261217/tempo/M1/solar.mod` — SHA-256 `4e84966a565004c1665be4388bf7e78f67a431fcea578143c69caa021a4c5426`

- `exp/runs/verificacao-20261217/tempo/M1/solar.mesa` — SHA-256 `37284f3e01e6d00c3de8314da827766c13208e25456e355bd73294d4be122a2e`

- `exp/runs/verificacao-20261217/tempo/M1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/tempo/M1/inlist` — SHA-256 `94a777257a61a52769ee247cc9709f3f2ad83cc52ec5bfbc2e62ca93a27faefd`

- `exp/runs/verificacao-20261217/tempo/M1/LOGS/history.data` — SHA-256 `a6d310cc84abedc733c65b5f6cdeb8d88dbcfaf385c6c512e80101f0e7f3ad5a`

- `exp/runs/verificacao-20261217/tempo/M1/run.log` — SHA-256 `3131cefecc537cd7108a68f87bb938ef86e12f06ac1a7932035806f3f92500c5`

- `exp/runs/verificacao-20261217/tempo/M1/gyre.log` — SHA-256 `3f5763040cf4355ad8a3bdccb51f662abcf9d2839b62671cac770b8838caf710`

- `exp/runs/verificacao-20261217/tempo/M1/freqs_summary.txt` — SHA-256 `7ad624cffd38d7a652daeee520c8f406d7f6307ebf9f6f36855630b82493afae`

- `exp/runs/verificacao-20261217/tempo/M2/solar.profile` — SHA-256 `2fc892cb3143f907309a65d87c04d376e23bd46895a5dee2e194f3c1a04cdef7`

- `exp/runs/verificacao-20261217/tempo/M2/solar.mod` — SHA-256 `7b2def26e6edac0b9e2ebbd6ba2d345e92842e06a1e2086cde1dae3a6c65a125`

- `exp/runs/verificacao-20261217/tempo/M2/solar.mesa` — SHA-256 `061fcccf82e47171f01b0e40bded1a503c7e600471b8e2e5fbfaca2cf6f6d12f`

- `exp/runs/verificacao-20261217/tempo/M2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/verificacao-20261217/tempo/M2/inlist` — SHA-256 `14688b7b39edaeb3440e6f5034f1d6f3775b54bfb83d8bbf44eaf4523fbfebea`

- `exp/runs/verificacao-20261217/tempo/M2/LOGS/history.data` — SHA-256 `5bae7b0fa8e885884a2c7cc12b920919cca7e2884d0ca47c61036d8faf6f95fe`

- `exp/runs/verificacao-20261217/tempo/M2/run.log` — SHA-256 `22d3cc89be66a2c9fd5b5639a4cedd4f89a51df51112633b60c14f9ac47d77a6`

- `exp/runs/verificacao-20261217/tempo/M2/gyre.log` — SHA-256 `18bb1e02c86640286d3091eaf507accd03cc1ef6efa0302e5f9974e35443d4ed`

- `exp/runs/verificacao-20261217/tempo/M2/freqs_summary.txt` — SHA-256 `3bb5e877b28ee8ace26934e13ff5e0c9a2b5f1312f733da2d1fdcd7f5173d891`

- `exp/runs/verificacao-20261217/tempo/M3/solar.profile` — SHA-256 `5ca93979710e78d4e248efe9596d94f8332abf2a3d7109cbfa964b1c6a0b627f`

- `exp/runs/verificacao-20261217/tempo/M3/solar.mod` — SHA-256 `f13aee05af9126efda7e46526e87f0ba890e745c5aa8a28b940d51f89d7187aa`

- `exp/runs/verificacao-20261217/tempo/M3/solar.mesa` — SHA-256 `0c7b8b97a2ccb85266411e82168d577a8f982f23b7840101362c509ba763189c`

- `exp/runs/verificacao-20261217/tempo/M3/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/tempo/M3/inlist` — SHA-256 `c1f49b7bb06d4969eae8dd425b2e622a570f0678bdafdaaca043a846c4c14687`

- `exp/runs/verificacao-20261217/tempo/M3/LOGS/history.data` — SHA-256 `bb8f4a89fa52ccea94b55e04d8c221b7f881089c5dd54cbfe4dcd5ea62644968`

- `exp/runs/verificacao-20261217/tempo/M3/run.log` — SHA-256 `dc74c75f3eeb4e1647122ab8eae50dd2c4de40669747771d51940239b08acbd2`

- `exp/runs/verificacao-20261217/tempo/M3/gyre.log` — SHA-256 `a0be9f25f14c5817a9facdf75414a689b804c17016cc422b289f87077986c295`

- `exp/runs/verificacao-20261217/tempo/M3/freqs_summary.txt` — SHA-256 `245cf397feac253b81b15765e0b704279fce3fdfe8f0f861de643774f9fbbdc7`

- `exp/runs/verificacao-20261217/tempo/M4/solar.profile` — SHA-256 `a9180ba28732825a62ab9bf65409d7be3c15fb0ae0b9ac0e51b7f8924f086714`

- `exp/runs/verificacao-20261217/tempo/M4/solar.mod` — SHA-256 `db775d6dad690c878c56298a5d7726ca04676206b78db3d225f12c5d0af1f102`

- `exp/runs/verificacao-20261217/tempo/M4/solar.mesa` — SHA-256 `a820cfca9c76e43e2db6d07c204b852c764ec3d292aa882a67c922ac0cd85d19`

- `exp/runs/verificacao-20261217/tempo/M4/gyre.in` — SHA-256 `7fe933fc9b4d61fe7aae53e6af5127e6a0c9639030617286ae6a7b7168ee5849`

- `exp/runs/verificacao-20261217/tempo/M4/inlist` — SHA-256 `e41ccdc1439872edfdd64b760792b2b26bbdb55c60eb3cab83d967bf38c6b6fc`

- `exp/runs/verificacao-20261217/tempo/M4/LOGS/history.data` — SHA-256 `cf43221a786b585b5a09be386aec248da2f2406b9eecebf1622c73a1d29d9619`

- `exp/runs/verificacao-20261217/tempo/M4/run.log` — SHA-256 `610b0c99b522d99b68038e70c3e984cdb2f746d0dfcd5410551f975e5790c375`

- `exp/runs/verificacao-20261217/tempo/M4/gyre.log` — SHA-256 `8f94edbe12fa66dc27e56f429a670dc61c43108e73f0e5c05c74350fb69c3094`

- `exp/runs/verificacao-20261217/tempo/M4/freqs_summary.txt` — SHA-256 `5697b8739f84a6bf98fafaa04fbedbba92d3f140957d732675dd954d18ba263e`

- `exp/runs/verificacao-20261217/resultados/modelos_tempo.csv` — SHA-256 `a580bbeda3841977994798e9749af0ffdd64315c9951d32ace799410e4d137c4`

- `exp/runs/verificacao-20261217/resultados/rotation_base.csv` — SHA-256 `dd923cd80f9cf126416de7a8493bd0146f6f3cfceb4b1c0f7fbe492d0f509ac8`

- `exp/runs/verificacao-20261217/resultados/rotation_malha.csv` — SHA-256 `572a62a57757cf556f4cac9a957ef865c88f36d1073efe5470fbacc9749f2888`

- `exp/runs/verificacao-20261217/resultados/rotation_tempo.csv` — SHA-256 `297a87fcddfc19d2fd564f515ed91998048ca0dd75b95dc2c98e55d069879097`

- `exp/runs/verificacao-20261217/resultados/auditoria.csv` — SHA-256 `9181e8121c7434048feb427cc760cf76a2e0c517027eda4bfd77e9e5415b20d8`

## AST-20261217T172026-3b25f4 — Estabilidade das inferências ao refinar a malha e o passo temporal

**Registo:** 2026-12-17T17:20:26+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Distinguir a dependência numérica do contraste entre as prescrições físicas.

**Método e parâmetros:** Comparar as 12 evoluções auditadas. Sem recalibração. Os controlos usam uma thread e as evoluções de base duas. Repetir a comparação de custos na série C1–PM2 com corte de quatro dias.

**Resultado e limitações:** M1 tem o menor RMS nos três diagnósticos estruturais e nas três configurações. A grande separação de M1 varia +0,0544 microHz com malha fina e +0,0330 microHz com teto temporal reduzido, face a 0,0149 microHz de dispersão condicional GOLF. M4 prevê desdobramento sinódico médio de 423,37, 418,07 e 425,93 nHz. Com passo curto, custo M3 menos M4 de 103,602 fixo ou -0,315 livre. Não é uma demonstração de convergência.

**Impacto no artigo:** Hipóteses 29 a 31. A preferência de composição persiste. O sinal de transporte resulta sobretudo da escala de rotação e limita-se à comparação entre os dois modelos.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/resultados/modelos_base.csv` — SHA-256 `5c922b8637801fd2258b003ac51e713c6866483617077f454e8212182ad37c02`

- `exp/runs/verificacao-20261217/resultados/modelos_malha.csv` — SHA-256 `50a8f769f3772037063ee5af6e54816fdf715d9b39f36fcbaaee4bf33adc5f3f`

- `exp/runs/verificacao-20261217/resultados/modelos_tempo.csv` — SHA-256 `a580bbeda3841977994798e9749af0ffdd64315c9951d32ace799410e4d137c4`

- `exp/runs/verificacao-20261217/resultados/rotation_base.csv` — SHA-256 `dd923cd80f9cf126416de7a8493bd0146f6f3cfceb4b1c0f7fbe492d0f509ac8`

- `exp/runs/verificacao-20261217/resultados/rotation_malha.csv` — SHA-256 `572a62a57757cf556f4cac9a957ef865c88f36d1073efe5470fbacc9749f2888`

- `exp/runs/verificacao-20261217/resultados/rotation_tempo.csv` — SHA-256 `297a87fcddfc19d2fd564f515ed91998048ca0dd75b95dc2c98e55d069879097`

- `exp/runs/verificacao-20261217/resultados/auditoria.csv` — SHA-256 `9181e8121c7434048feb427cc760cf76a2e0c517027eda4bfd77e9e5415b20d8`

- `exp/runs/verificacao-20261217/resultados/intervalos.csv` — SHA-256 `5f27309592fccc350e2356918815523c9c80c9d3b3b3d8d1bf13dfb77f3a2bfe`

- `exp/runs/verificacao-20261217/audit.log` — SHA-256 `67e695c696a42f287c524213a8acf96a0d9d4161a46a6ebc8d7705e26d028a7d`

- `exp/analysis/hipoteses/metrics.py` — SHA-256 `22a8f5a1f6606491ac3155a01f73de47cfcec8f59a5f796b2dbc535f075b7f90`

- `exp/analysis/hipoteses/validation.py` — SHA-256 `b561fb2cd1f50825e1877527ba2e218eacb30f200bdb359c2556347bf5c6e46c`

- `exp/analysis/hipoteses/more.py` — SHA-256 `8a820b0ceb654c00f79b6ec74d99a9221489ae939f1b4cde86dff945814381f8`

## AST-20261218T003055-38ccf1 — Raio final, média e forma dos intervalos radiais

**Registo:** 2026-12-18T00:30:55+00:00 · **Tipo:** method · **Estado:** planned

**Motivo:** Retomar o caderno após os 12 cálculos e separar a variação da escala de densidade e a melhoria da forma dos oito intervalos.

**Método e parâmetros:** Revisão exploratória do conjunto já observado. Comparar a separação multiplicada por (R/R solar)^(3/2), os três alvos de calibração e a decomposição do erro quadrático. Conservar emparelhadas as 300 perturbações GOLF e BiSON nas duas bandas de treino e nas três resoluções.

**Resultado e limitações:** Os 299 ficheiros da campanha com hash registado conferem. Auditoria em memória de 1140 frequências e controlo por QR confirmados. Os primeiros cálculos exploratórios sugerem que retirar a média enfraquece a distinção M1–M2 em malha fina. Verificar com novo cálculo e conservar tabelas, código e caderno anterior.

**Impacto no artigo:** Extensão exploratória do caderno. Sem nova calibração ou alteração do artigo de referência.

**Ficheiros no momento do registo:**

- `meta/CONTEXTO_ASTRA.txt` — SHA-256 `60a28b3b83e66c89e313f745331806a5a0b7295f6b91bf37cb3d077942266141`

- `exp/runs/verificacao-20261217/antes-20261218/book.py` — SHA-256 `f851453402dc78945981b9d348556f45d900e867c960c42db4e343677f6fed96`

- `exp/runs/verificacao-20261217/antes-20261218/make_book.py` — SHA-256 `46ff14fee596780067827e9ed46e55c312536419e2678010bae24c4835316c87`

- `exp/runs/verificacao-20261217/antes-20261218/more.py` — SHA-256 `8a820b0ceb654c00f79b6ec74d99a9221489ae939f1b4cde86dff945814381f8`

- `exp/runs/verificacao-20261217/antes-20261218/observed.py` — SHA-256 `25a900f967a7c5951c99162405819a73895167b2fb91e04eed3a98aa5e259273`

- `exp/runs/verificacao-20261217/antes-20261218/package_book.py` — SHA-256 `6a7f21e0d4b231e387d187dd0115113d3a33a9d913926cbaaa3b0c29f093ee15`

- `exp/runs/verificacao-20261217/antes-20261218/reproduzir.md` — SHA-256 `19eb0387a950cd7c06eac3cabbc6185c53f8b469dfbd7b0a968b0a95e1da59ad`

- `exp/runs/verificacao-20261217/antes-20261218/structure.py` — SHA-256 `1e4e5aa8ffd375b30e5b07ccac3a43b29168e3df963bd2897493ea2ee92e5617`

- `exp/runs/verificacao-20261217/antes-20261218/validation.py` — SHA-256 `b561fb2cd1f50825e1877527ba2e218eacb30f200bdb359c2556347bf5c6e46c`

- `exp/runs/verificacao-20261217/artigo/caderno.pdf` — SHA-256 `28160db981bc0393223ce659bad4b985d94515e690fd7a834378ad59647d46c0`

- `exp/runs/verificacao-20261217/resultados/auditoria.csv` — SHA-256 `9181e8121c7434048feb427cc760cf76a2e0c517027eda4bfd77e9e5415b20d8`

- `exp/runs/verificacao-20261217/resultados/modelos_base.csv` — SHA-256 `5c922b8637801fd2258b003ac51e713c6866483617077f454e8212182ad37c02`

- `exp/runs/verificacao-20261217/resultados/modelos_malha.csv` — SHA-256 `50a8f769f3772037063ee5af6e54816fdf715d9b39f36fcbaaee4bf33adc5f3f`

- `exp/runs/verificacao-20261217/resultados/modelos_tempo.csv` — SHA-256 `a580bbeda3841977994798e9749af0ffdd64315c9951d32ace799410e4d137c4`

- `exp/runs/verificacao-20261217/resultados/intervalos_corrigidos.csv` — SHA-256 `a9efc6d29df2aa10716ca20d5c2f116a98d03edefbacc25f2b652e42502156c5`

- `exp/runs/verificacao-20261217/resultados/separacao_corrigida.csv` — SHA-256 `44ec056751503c732407e3a362d6c1dc739aef18a55d710845fce5ce7646e96c`

- `exp/analysis/hipoteses/metrics.py` — SHA-256 `22a8f5a1f6606491ac3155a01f73de47cfcec8f59a5f796b2dbc535f075b7f90`

- `exp/analysis/hipoteses/check.py` — SHA-256 `b8e90a15c7b996da7c49d5d223e2dc85f67d68b468fce088ca8add486ad203a3`

- `exp/analysis/hipoteses/extended.py` — SHA-256 `10a9a561187699d3696e9d681350c55c4b5a2d310216259f42af906f484fbd77`

- `exp/analysis/hipoteses/robustness.py` — SHA-256 `a36a04a61ac1a14231ec21d7ac5ec0c7e67aa6592fa198f7bf8284c0d0f2a5f0`

- `exp/analysis/hipoteses/audit_run.py` — SHA-256 `1139eaa56a9e39fc89bb756ce260efb03846520d2bf03e19568e975ac3941afc`

## AST-20261218T003150-10e17b — Escala de densidade e padrão dos intervalos radiais

**Registo:** 2026-12-18T00:31:50+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Quantificar que parte da sensibilidade à resolução acompanha o raio e separar o efeito da média na correção de superfície.

**Método e parâmetros:** Doze estruturas. Homologia a massa fixa. Teste dos três alvos só em M1 e M2. Decomposição exata do erro quadrático médio em oito intervalos. QR, bandas 12–25 e 14–23, 300 vetores GOLF centrados e erros BiSON gaussianos independentes com semente 20261217, comuns às seis comparações.

**Resultado e limitações:** Verificadas as identidades, a covariância dos oito intervalos, as dispersões e os percentis de base. Não há inércias nos catálogos nativos dos controlos rotativos. A análise da forma nesses modelos limita-se à banda principal de base. Não houve recalibração.

**Impacto no artigo:** Hipóteses 32–34 do caderno. A comparação por homologia é descritiva e as recuperações são condicionais ao ruído adotado.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/inputs.json` — SHA-256 `cdc6d0f5d75af3419d82ba2132f8f32608e9e8eb6bee477fee31c8f8351c64df`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/radial.py` — SHA-256 `892defe3364c64f901c2137513790ac04ccf45d64cedd9d5a6dc31abe1128adb`

- `exp/analysis/hipoteses/metrics.py` — SHA-256 `22a8f5a1f6606491ac3155a01f73de47cfcec8f59a5f796b2dbc535f075b7f90`

- `exp/analysis/calibration.py` — SHA-256 `d06543d8d5ed690ff4d5f84770d7f44be1701211aed7d27e0226adf71dc2cd47`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/runs/golf-t2yv3pt9/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `exp/runs/golf-t2yv3pt9/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

- `meta/baseres/sun/dados/GOLF_Lazrek1997.csv` — SHA-256 `3315a84fa8e1eea2cb831f3446a38d073b05dbc0405b753cfc03d17f53d1522d`

- `exp/runs/verificacao-20261217/resultados/covariance.csv` — SHA-256 `664616796b1b6647ae73b98364b8bf20a9e6b55bb3cba92385518ddab02d0961`

- `exp/runs/verificacao-20261217/resultados/intervalos_corrigidos.csv` — SHA-256 `a9efc6d29df2aa10716ca20d5c2f116a98d03edefbacc25f2b652e42502156c5`

- `exp/runs/verificacao-20261217/resultados/separacao_corrigida.csv` — SHA-256 `44ec056751503c732407e3a362d6c1dc739aef18a55d710845fce5ce7646e96c`

- `exp/runs/verificacao-20261217/resultados/modelos_base.csv` — SHA-256 `5c922b8637801fd2258b003ac51e713c6866483617077f454e8212182ad37c02`

- `exp/runs/verificacao-20261217/spectra/M1/p_normal/freqs_summary.txt` — SHA-256 `1ae82dca1ae304d52716a4dfc49f39de6e43a9c3b72b7dc87b65785b9a36657a`

- `exp/runs/verificacao-20261217/base/M1/LOGS/history.data` — SHA-256 `0786693e0454ab3be60ee0345f6614b34285d63fe1bbb1ef792edd9d91ebe489`

- `exp/runs/verificacao-20261217/spectra/M2/p_normal/freqs_summary.txt` — SHA-256 `85d6a76a7d478697ffa97286f39aea4d22fbd6a52d6964355e0ed84c1a1a9aec`

- `exp/runs/verificacao-20261217/base/M2/LOGS/history.data` — SHA-256 `a1771f2dbd9a66f74252c44a05bed0cdb3144e63d729b3b114ae72fc09a2b8de`

- `exp/runs/verificacao-20261217/spectra/M3/p_normal/freqs_summary.txt` — SHA-256 `ab7f73f5136482a870f8b289b6674a9679958d2d8703badaa77a5b48f95fc726`

- `exp/runs/verificacao-20261217/base/M3/LOGS/history.data` — SHA-256 `9791de6a65273a61fb9965d188b36de8ff3b329d981563a38e3aa0670d32ea55`

- `exp/runs/verificacao-20261217/spectra/M4/p_normal/freqs_summary.txt` — SHA-256 `e1a560add5a2cbc7eb5cfc6a60ed989c0cbaf8cd3ab25d281942215c34db7f38`

- `exp/runs/verificacao-20261217/base/M4/LOGS/history.data` — SHA-256 `94dd79d7aa6625b125f8a7209f0268fd1d83577692530ce62e7595c6df843e3e`

- `exp/runs/verificacao-20261217/resultados/modelos_malha.csv` — SHA-256 `50a8f769f3772037063ee5af6e54816fdf715d9b39f36fcbaaee4bf33adc5f3f`

- `exp/runs/verificacao-20261217/malha/M1/freqs_summary.txt` — SHA-256 `bed425918007ddc76b6e6baf6694febb0dfdc578cbbef32da574403aa6937891`

- `exp/runs/verificacao-20261217/malha/M1/LOGS/history.data` — SHA-256 `7ab85c91255ad67f8fbe0ae169bfd218148e1953adc6919f78e4fde1e98f797b`

- `exp/runs/verificacao-20261217/malha/M2/freqs_summary.txt` — SHA-256 `c9b657526c3fd2af69de4a8a1437164ca2f17f03aba88e0d241a89367dfcb0da`

- `exp/runs/verificacao-20261217/malha/M2/LOGS/history.data` — SHA-256 `18eded3c7247d09dc3caa27744ac43bf30284b661a1050f4a887db8674bbf855`

- `exp/runs/verificacao-20261217/malha/M3/freqs_summary.txt` — SHA-256 `72b4955355b8e7f49d99713ac5ca7134d08225f6ce73209d12cb339eaae8cd1d`

- `exp/runs/verificacao-20261217/malha/M3/LOGS/history.data` — SHA-256 `604d2a39fc4c1f9898fb0737292d7ab5f37e8045fa772f38351a482e03d12355`

- `exp/runs/verificacao-20261217/malha/M4/freqs_summary.txt` — SHA-256 `7d61a0e881a0171dcec140131d3f944b7156545b195473b1c06f86dbec45ce6f`

- `exp/runs/verificacao-20261217/malha/M4/LOGS/history.data` — SHA-256 `337d74a2850f1c81fa8b42d5065846e86e0678d799edf858ec06036ebc1599da`

- `exp/runs/verificacao-20261217/resultados/modelos_tempo.csv` — SHA-256 `a580bbeda3841977994798e9749af0ffdd64315c9951d32ace799410e4d137c4`

- `exp/runs/verificacao-20261217/tempo/M1/freqs_summary.txt` — SHA-256 `7ad624cffd38d7a652daeee520c8f406d7f6307ebf9f6f36855630b82493afae`

- `exp/runs/verificacao-20261217/tempo/M1/LOGS/history.data` — SHA-256 `a6d310cc84abedc733c65b5f6cdeb8d88dbcfaf385c6c512e80101f0e7f3ad5a`

- `exp/runs/verificacao-20261217/tempo/M2/freqs_summary.txt` — SHA-256 `3bb5e877b28ee8ace26934e13ff5e0c9a2b5f1312f733da2d1fdcd7f5173d891`

- `exp/runs/verificacao-20261217/tempo/M2/LOGS/history.data` — SHA-256 `5bae7b0fa8e885884a2c7cc12b920919cca7e2884d0ca47c61036d8faf6f95fe`

- `exp/runs/verificacao-20261217/tempo/M3/freqs_summary.txt` — SHA-256 `245cf397feac253b81b15765e0b704279fce3fdfe8f0f861de643774f9fbbdc7`

- `exp/runs/verificacao-20261217/tempo/M3/LOGS/history.data` — SHA-256 `bb8f4a89fa52ccea94b55e04d8c221b7f881089c5dd54cbfe4dcd5ea62644968`

- `exp/runs/verificacao-20261217/tempo/M4/freqs_summary.txt` — SHA-256 `5697b8739f84a6bf98fafaa04fbedbba92d3f140957d732675dd954d18ba263e`

- `exp/runs/verificacao-20261217/tempo/M4/LOGS/history.data` — SHA-256 `cf43221a786b585b5a09be386aec248da2f2406b9eecebf1622c73a1d29d9619`

- `exp/runs/verificacao-20261217/resultados/escala_raio.csv` — SHA-256 `1f4d977268e91831fe286744f330ca2a19942bef91120d64460081ac0d64397e`

- `exp/runs/verificacao-20261217/resultados/padrao_radial.csv` — SHA-256 `b978e3d610853c5ab18f77294045749a4d43c08021bcfcc7f656a10dbe03eb53`

- `exp/runs/verificacao-20261217/resultados/contraste_radial.csv` — SHA-256 `ca08fb1944576484a6effe8221c7406aebed1cbea50fb3b8b8dcffd32aedfa6d`

- `exp/runs/verificacao-20261217/resultados/ensaios_radiais.csv` — SHA-256 `dda5e7a948373dacff9db60e826f37e8530f1126bdc070f0e0a3a9e8f008ca93`

## AST-20261218T003358-5f88cf — Primeira composição do caderno de 34 hipóteses

**Registo:** 2026-12-18T00:33:58+00:00 · **Tipo:** editorial · **Estado:** failed

**Motivo:** Fechar os três diagnósticos radiais com resultados dos controlos.

**Método e parâmetros:** Gerar TeX e figuras de 34 páginas. Tectonic 0.17.0, apenas recursos locais.

**Resultado e limitações:** Foram gerados índice, texto e gráficos. A cache predefinida do Tectonic não era gravável e a compilação não arrancou. Repetir com uma cópia temporária da cache do projeto.

**Impacto no artigo:** Falha de preparação do motor do caderno, sem alteração dos resultados.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/prova34.build.log` — SHA-256 `9d759351271230b87e5af7060eafb9604092d2b1cd6d788a15bd6a39c30ca8bc`

- `exp/runs/verificacao-20261217/prova34/caderno.tex` — SHA-256 `3e6681993ec924eb502783cdafbefa3705d7cc3d00289cfeadb57b3f82f8e63b`

- `exp/runs/verificacao-20261217/prova34/indice.csv` — SHA-256 `98837aad24675f096c7aede4e243cb586411cd065d7b9db387cb78b0dddbabb2`

- `exp/runs/verificacao-20261217/prova34/hipoteses.tex` — SHA-256 `69c1691a17a62dd2a66f53095e43e72c944f9dd129a6d641af1557e233eeff7d`

- `exp/runs/verificacao-20261217/prova34/cut4_band.npz` — SHA-256 `0718fe0ac7c60cf3a77dd4a0946edf534be6b2a9208fa3f1009975e6204b014d`

- `exp/analysis/hipoteses/book.py` — SHA-256 `6dec1f8983bbad291d922ef08e51c6e4c47549ae88825c91bf1e646eeb7645a5`

- `exp/analysis/hipoteses/make_book.py` — SHA-256 `998ad2e36e20744c094a0b05041d339712e85326b0e560b8b3224ecd9a1c6e3b`

- `exp/analysis/hipoteses/structure.py` — SHA-256 `3c7c32fe147b31201968446870215a53e7f2c8fb4ecbb49219569870d29c78c7`

- `exp/analysis/hipoteses/observed.py` — SHA-256 `3f35a8c2c4a7e4185a2772ec0ac4b028df37e54e71a7fde04cec3318e27a3bb8`

- `exp/analysis/hipoteses/more.py` — SHA-256 `4b5ea11f9507fd6c6384f06f8ef718e27d51b4e4aab153d005d8337d2dbb7783`

- `exp/analysis/hipoteses/validation.py` — SHA-256 `b46709191c018fc262b01664622eedfb5db9f22546d79667d10078dbc73d7313`

- `exp/analysis/hipoteses/radial_pages.py` — SHA-256 `3d9e40a89463318b26da5996d28164e6369c07509e9a8243b2da8f21be38a960`

## AST-20261218T003753-b93a74 — Primeiro teste isolado do pacote do caderno

**Registo:** 2026-12-18T00:37:53+00:00 · **Tipo:** software · **Estado:** failed

**Motivo:** Verificar a reprodução fora da árvore de trabalho.

**Método e parâmetros:** Descompactar o arquivo num diretório novo, verificar SHA-256 e usar a opção de leitura --check da auditoria.

**Resultado e limitações:** Os 466 ficheiros conferem. A auditoria parou por ausência do gyre.log da referência histórica de M1. Adicionar os registos dos quatro catálogos históricos e testar novamente.

**Impacto no artigo:** O problema de empacotamento não afeta os números do caderno.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/teste-arquivo.EHw6TM/Astrolab-34.zip` — SHA-256 `53548c41ef8ddeb51ac6471cdd03487eaf197ddb4eec7acdeccf5898650b0ab8`

- `exp/runs/verificacao-20261217/teste-arquivo.EHw6TM/check-files.log` — SHA-256 `2699ad3048e052b38c19b8204c15915f334590fe81e43be476d908d105763018`

- `exp/analysis/hipoteses/package_book.py` — SHA-256 `480d5c32e2bd7b2038c92e740f6da16f098617749df15719d3577da10b5cb8bc`

- `exp/analysis/hipoteses/audit_run.py` — SHA-256 `33d4aab3ca3f0fc4090e4e7be8b89d4728ce74bcb06fb9bf9d36ee8bdfb45b95`

- `exp/analysis/hipoteses/observed.py` — SHA-256 `4a4440eb036db2903edb40aa511bdf135c8b08f2a5cc867d44ed4378d99e15a2`

- `exp/analysis/hipoteses/book.py` — SHA-256 `e801b29f93d2624940cd968afe05e6fc26129a39deabc166ed4a03c72139ebd2`

- `exp/runs/verificacao-20261217/reproduzir.md` — SHA-256 `af84969b9a8e4c1090779e620f6b458b633c5e2015bca980f82629fb3bcdab28`

## AST-20261218T003807-816d7d — A melhoria dos intervalos não se reduz à separação média

**Registo:** 2026-12-18T00:38:07+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Interpretar o teste exploratório AST-20261218T003150-10e17b sem confundir a resolução com uma nova calibração.

**Método e parâmetros:** Comparar os desvios a densidade média comum, contar violações da tolerância de 0,00015 em módulo logarítmico e retirar a média dos erros nas ordens 15–23. Contrastar M1 e M2 usando duas bandas de dipolos e as mesmas 300 realizações em cada variante.

**Resultado e limitações:** Em M1, a malha desloca a separação em +54,41 nHz ou −4,31 nHz à escala de raio solar. Os quatro controlos estruturais ficam fora de pelo menos duas tolerâncias. Em M1 de base, 89,5 por cento da queda do erro quadrático médio deve-se à média, mas o RMS centrado também cai de 0,331 para 0,229 microHz. Na banda 12–25, M1 supera M2 em 297, 260 e 276 dos 300 casos, respetivamente na base, malha fina e passo curto. O intervalo central de 95 por cento da diferença abrange zero nos dois controlos, mas não na banda 14–23. As seis comparações partilham as mesmas observações.

**Impacto no artigo:** Hipóteses 32–34. A escolha de M1 pelo som mantém-se. O padrão centrado é menos discriminante e depende da banda. A transformação por homologia não demonstra convergência.

**Ficheiros no momento do registo:**

- `exp/analysis/hipoteses/radial.py` — SHA-256 `892defe3364c64f901c2137513790ac04ccf45d64cedd9d5a6dc31abe1128adb`

- `exp/analysis/hipoteses/radial_pages.py` — SHA-256 `190f33c4c8374f6379ca481ec0930cdfabd114eb3691612c11fb9b71215dbe8a`

- `exp/runs/verificacao-20261217/resultados/escala_raio.csv` — SHA-256 `1f4d977268e91831fe286744f330ca2a19942bef91120d64460081ac0d64397e`

- `exp/runs/verificacao-20261217/resultados/padrao_radial.csv` — SHA-256 `b978e3d610853c5ab18f77294045749a4d43c08021bcfcc7f656a10dbe03eb53`

- `exp/runs/verificacao-20261217/resultados/contraste_radial.csv` — SHA-256 `ca08fb1944576484a6effe8221c7406aebed1cbea50fb3b8b8dcffd32aedfa6d`

- `exp/runs/verificacao-20261217/resultados/ensaios_radiais.csv` — SHA-256 `dda5e7a948373dacff9db60e826f37e8530f1126bdc070f0e0a3a9e8f008ca93`

- `exp/runs/verificacao-20261217/resultados/intervalos_corrigidos.csv` — SHA-256 `a9efc6d29df2aa10716ca20d5c2f116a98d03edefbacc25f2b652e42502156c5`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h32.pdf` — SHA-256 `4413a185669bfbe6acd8474bc9a181c28f3754eb928870f9d375570f407c2da4`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h33.pdf` — SHA-256 `c081e4eb07d38fb017790ec73df4345df7d9d30c64511b2a409d3f9c8dd0a47d`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h34.pdf` — SHA-256 `79274562c04d66c1264ef430dc194895526cd1c8c71e28796fc5a4dc66aa8d38`

## AST-20261218T003852-2692e6 — Caderno de 34 hipóteses com os controlos de resolução e a análise radial

**Registo:** 2026-12-18T00:38:52+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Fechar o documento autónomo a uma pergunta por página e verificar a versão que segue com os dados.

**Método e parâmetros:** Partir da prova de 31 hipóteses. Acrescentar as páginas 32 a 34, rever a apresentação dos controlos, corrigir o título cortado na figura 29, as marcas de ordem radial, as expressões do tempo acústico e o índice. Tectonic 0.17.0 com cache local. Inspecionar a renderização integral, margens, contornos das 34 figuras, marcadores e correspondência das secções.

**Resultado e limitações:** Após AST-20261218T003358-5f88cf, compilação concluída sem avisos de composição. Confirmadas 34 páginas A4 com 34 entradas no índice, 34 marcadores e 34 figuras. Os ficheiros anteriores foram preservados. O texto interpreta a campanha de 17 de dezembro.

**Impacto no artigo:** Caderno autónomo, com fundamento físico, método, resultados e interpretação por hipótese. Sem alteração do texto do artigo principal.

**Ficheiros no momento do registo:**

- `exp/runs/verificacao-20261217/artigo/caderno.pdf` — SHA-256 `28160db981bc0393223ce659bad4b985d94515e690fd7a834378ad59647d46c0`

- `exp/runs/verificacao-20261217/artigo/indice.csv` — SHA-256 `860c7bff9ac213b7e2315da8de2547eeb178b2c5f0d7e3e62b4b96f370b7abba`

- `exp/runs/verificacao-20261217/prova34/caderno.pdf` — SHA-256 `e61cd39588d779ecbf7a252e431e95a1b53e4b189ec2cc92f3d84c9d03a01f19`

- `exp/runs/verificacao-20261217/prova34/figuras/h29.pdf` — SHA-256 `671e409a46c2b18dc772198b693b3171b64b73e286e8f4e848dab4dbd88d6ddc`

- `exp/runs/verificacao-20261217/prova34/fontes/book.py` — SHA-256 `6dec1f8983bbad291d922ef08e51c6e4c47549ae88825c91bf1e646eeb7645a5`

- `exp/runs/verificacao-20261217/prova34/fontes/make_book.py` — SHA-256 `998ad2e36e20744c094a0b05041d339712e85326b0e560b8b3224ecd9a1c6e3b`

- `exp/runs/verificacao-20261217/prova34/fontes/more.py` — SHA-256 `4b5ea11f9507fd6c6384f06f8ef718e27d51b4e4aab153d005d8337d2dbb7783`

- `exp/runs/verificacao-20261217/prova34/fontes/observed.py` — SHA-256 `3f35a8c2c4a7e4185a2772ec0ac4b028df37e54e71a7fde04cec3318e27a3bb8`

- `exp/runs/verificacao-20261217/prova34/fontes/radial_pages.py` — SHA-256 `3d9e40a89463318b26da5996d28164e6369c07509e9a8243b2da8f21be38a960`

- `exp/runs/verificacao-20261217/prova34/fontes/structure.py` — SHA-256 `3c7c32fe147b31201968446870215a53e7f2c8fb4ecbb49219569870d29c78c7`

- `exp/runs/verificacao-20261217/prova34/fontes/validation.py` — SHA-256 `b46709191c018fc262b01664622eedfb5db9f22546d79667d10078dbc73d7313`

- `exp/analysis/hipoteses/book.py` — SHA-256 `e801b29f93d2624940cd968afe05e6fc26129a39deabc166ed4a03c72139ebd2`

- `exp/analysis/hipoteses/make_book.py` — SHA-256 `998ad2e36e20744c094a0b05041d339712e85326b0e560b8b3224ecd9a1c6e3b`

- `exp/analysis/hipoteses/structure.py` — SHA-256 `a69a35b9aa5207e150081583d88528f160125f37ae1384b45d437c5d4444e01c`

- `exp/analysis/hipoteses/observed.py` — SHA-256 `4a4440eb036db2903edb40aa511bdf135c8b08f2a5cc867d44ed4378d99e15a2`

- `exp/analysis/hipoteses/more.py` — SHA-256 `79c41baefefca3efde4c45a0bddac7457b6ab2c931528cd6490803585806afe1`

- `exp/analysis/hipoteses/validation.py` — SHA-256 `5bd2f6125681dba1645c8c8517a3fe2d258b9d968480c51abd950100d9ca4b00`

- `exp/analysis/hipoteses/radial_pages.py` — SHA-256 `190f33c4c8374f6379ca481ec0930cdfabd114eb3691612c11fb9b71215dbe8a`

- `exp/analysis/hipoteses/equations.py` — SHA-256 `083e83d07355faed0f165f6d4c2b26907b42049c140e897e7cfae64e2668eb75`

- `meta/report/main.tex` — SHA-256 `cc95e7802386e4355e4096737419f655efe2420672dbf4b60527b009b95a37e2`

- `exp/runs/verificacao-20261217/resultados/acerto_conjunto.csv` — SHA-256 `9b18ec39305bbb33705c609b0f4b69c61cbfc9c132876e424f7eed2675ce94c4`

- `exp/runs/verificacao-20261217/resultados/acf.csv` — SHA-256 `4d4e635f88b4efb666f9892feb48f529cf1f3474ac8c8edbee9311aa1000d679`

- `exp/runs/verificacao-20261217/resultados/auditoria.csv` — SHA-256 `9181e8121c7434048feb427cc760cf76a2e0c517027eda4bfd77e9e5415b20d8`

- `exp/runs/verificacao-20261217/resultados/bandas.csv` — SHA-256 `93b0c6c0fd07c8bf8c12589c697c73e1d388ce6e2a3637e4fc738cfffb114a21`

- `exp/runs/verificacao-20261217/resultados/confusao.csv` — SHA-256 `9f6affe2322ebc4beefc0c2753df517e451be0a25d121360e301e0d9bbdd4b29`

- `exp/runs/verificacao-20261217/resultados/contraste_radial.csv` — SHA-256 `ca08fb1944576484a6effe8221c7406aebed1cbea50fb3b8b8dcffd32aedfa6d`

- `exp/runs/verificacao-20261217/resultados/correlation.csv` — SHA-256 `3ce6e59aef446655c6b74142c96be55ec98b2d3cee521646c56f4f570add04c8`

- `exp/runs/verificacao-20261217/resultados/covariance.csv` — SHA-256 `664616796b1b6647ae73b98364b8bf20a9e6b55bb3cba92385518ddab02d0961`

- `exp/runs/verificacao-20261217/resultados/ensaios_radiais.csv` — SHA-256 `dda5e7a948373dacff9db60e826f37e8530f1126bdc070f0e0a3a9e8f008ca93`

- `exp/runs/verificacao-20261217/resultados/escala_raio.csv` — SHA-256 `1f4d977268e91831fe286744f330ca2a19942bef91120d64460081ac0d64397e`

- `exp/runs/verificacao-20261217/resultados/graus.csv` — SHA-256 `6ba48717b1e30fc7ab35251322571871a929f01b55845b64b92129ea23e12705`

- `exp/runs/verificacao-20261217/resultados/incertezas.csv` — SHA-256 `4573cc5f405b14641464466c0c7f5dbd66b73c71486234fdbe5a4b9d3c19fb6f`

- `exp/runs/verificacao-20261217/resultados/injections.csv` — SHA-256 `c811895f8b584f8796cfa817a2613e2310eee7869af45193a721b1ca40181e32`

- `exp/runs/verificacao-20261217/resultados/intervalos.csv` — SHA-256 `5f27309592fccc350e2356918815523c9c80c9d3b3b3d8d1bf13dfb77f3a2bfe`

- `exp/runs/verificacao-20261217/resultados/intervalos_corrigidos.csv` — SHA-256 `a9efc6d29df2aa10716ca20d5c2f116a98d03edefbacc25f2b652e42502156c5`

- `exp/runs/verificacao-20261217/resultados/larguras.csv` — SHA-256 `adb374fc09c8ead87988302bb6c70024b3c1be0429d6f25a83f27ec8514205d2`

- `exp/runs/verificacao-20261217/resultados/mascaras.csv` — SHA-256 `d8bdba77bba45c97cd0e8f1cb7711bd76a65fd83fd33eb71f5603ad37986e447`

- `exp/runs/verificacao-20261217/resultados/modelos_base.csv` — SHA-256 `5c922b8637801fd2258b003ac51e713c6866483617077f454e8212182ad37c02`

- `exp/runs/verificacao-20261217/resultados/modelos_malha.csv` — SHA-256 `50a8f769f3772037063ee5af6e54816fdf715d9b39f36fcbaaee4bf33adc5f3f`

- `exp/runs/verificacao-20261217/resultados/modelos_tempo.csv` — SHA-256 `a580bbeda3841977994798e9749af0ffdd64315c9951d32ace799410e4d137c4`

- `exp/runs/verificacao-20261217/resultados/modos_base.csv` — SHA-256 `8e9fdb598ce7e9b8caad8021873a3e270a1cfa758a71e7a40bdb1005b7ed1dad`

- `exp/runs/verificacao-20261217/resultados/modos_malha.csv` — SHA-256 `9237f26dafe7a531684529e458784cd408182f6ac812b6a6d126548d2ecfca28`

- `exp/runs/verificacao-20261217/resultados/modos_tempo.csv` — SHA-256 `1738aa7952e99a8f14757e03bc8bc1c755f193f715312a635449313f20ceeca6`

- `exp/runs/verificacao-20261217/resultados/nucleo.csv` — SHA-256 `a0c7b4818359be4d48d48338304b92c9eea8b797221285db20976433abc95f37`

- `exp/runs/verificacao-20261217/resultados/omissoes.csv` — SHA-256 `e440f09b611d243c394ffd4f86de866433b8663d6f01e8a5736ef98f06718c9a`

- `exp/runs/verificacao-20261217/resultados/padrao_radial.csv` — SHA-256 `b978e3d610853c5ab18f77294045749a4d43c08021bcfcc7f656a10dbe03eb53`

- `exp/runs/verificacao-20261217/resultados/picos_acf.csv` — SHA-256 `5eecec279f78893b60dfa4971b56a93bc54b895a212dffe0cc0443ba86d25973`

- `exp/runs/verificacao-20261217/resultados/projecao.csv` — SHA-256 `8c52ae49e4a1140d1d0b445e4d2710c9077258af4b362d0a6e111450dbfdb739`

- `exp/runs/verificacao-20261217/resultados/razoes_base.csv` — SHA-256 `2818af652068b7769c493dc5c85e0ba93dbede0ac6f31b6e090bdacbdd253226`

- `exp/runs/verificacao-20261217/resultados/razoes_malha.csv` — SHA-256 `ad19002ac665ca20f1364c4e251fa2ab4db6212932cb454c9ce4ee30a8bf5062`

- `exp/runs/verificacao-20261217/resultados/razoes_tempo.csv` — SHA-256 `2bcd611640387ad9020263765803e684948f527ce947c928fa4fdfdb0df4ee47`

- `exp/runs/verificacao-20261217/resultados/repeticoes.csv` — SHA-256 `a98fc99dd8cf04e6882146be49a53be8be058819b2c5b46f0739c1799f4ed5db`

- `exp/runs/verificacao-20261217/resultados/rotation_base.csv` — SHA-256 `dd923cd80f9cf126416de7a8493bd0146f6f3cfceb4b1c0f7fbe492d0f509ac8`

- `exp/runs/verificacao-20261217/resultados/rotation_malha.csv` — SHA-256 `572a62a57757cf556f4cac9a957ef865c88f36d1073efe5470fbacc9749f2888`

- `exp/runs/verificacao-20261217/resultados/rotation_tempo.csv` — SHA-256 `297a87fcddfc19d2fd564f515ed91998048ca0dd75b95dc2c98e55d069879097`

- `exp/runs/verificacao-20261217/resultados/same_amplitude.csv` — SHA-256 `e780d8e0b39b0528c5ad520e0897fd814c219be6f2937c4ed6020dd7778aca9f`

- `exp/runs/verificacao-20261217/resultados/separacao_corrigida.csv` — SHA-256 `44ec056751503c732407e3a362d6c1dc739aef18a55d710845fce5ce7646e96c`

- `exp/runs/verificacao-20261217/resultados/som_base.csv` — SHA-256 `b9fe2977238f36ce7ed21039820143f214bcf133458ac033b8cb5530cf745fec`

- `exp/runs/verificacao-20261217/resultados/som_malha.csv` — SHA-256 `d36b206cae64460d56fa839c0d587e3c0545ed52aa32e0a8eb1143bd4cf30ff5`

- `exp/runs/verificacao-20261217/resultados/som_tempo.csv` — SHA-256 `20c8e2ac02145fbe5a1e9dc210edbc080fb92fafc513e99070ffdb91d412be1d`

- `exp/runs/verificacao-20261217/resultados/superficie_base.csv` — SHA-256 `733d3f88933c66beaac40813182f7d9b0a580f24b6b281dc86d67cbe8113bbbf`

- `exp/runs/verificacao-20261217/resultados/superficie_malha.csv` — SHA-256 `67d03ad9f3b3378d6fe09dcece3803da6be8a8c83598b9ff0a8bab2076504232`

- `exp/runs/verificacao-20261217/resultados/superficie_tempo.csv` — SHA-256 `f951eedc0c01434d34e7342e5c6c36de9be02b3dde86376ec0e21fc8d9ab28f5`

- `exp/runs/verificacao-20261217/final-20261218.build.log` — SHA-256 `7edfdef619aa9015a0ec684bc9c6310b50a9aea46205ca876e734d9f41ac171b`

- `exp/runs/verificacao-20261217/final-20261218/caderno.pdf` — SHA-256 `ffac1d4f53f34b61c19d9d791978c1116c2c16dc5384efa270cba405a30bff76`

- `exp/runs/verificacao-20261217/final-20261218/caderno.log` — SHA-256 `11baed34f612e4208beca8ffa66d7838203619da2abf6f6ab67f4d61ed77db46`

- `exp/runs/verificacao-20261217/final-20261218/caderno.tex` — SHA-256 `c2c6965c2a9d393ce65d1bda3dae03be8dd703e465456f47bc3f36c699157dae`

- `exp/runs/verificacao-20261217/final-20261218/hipoteses.tex` — SHA-256 `0648f53c2a01bbcfd3cd0e272bbd3e3a984838ddcfe507f8fe3d032806423457`

- `exp/runs/verificacao-20261217/final-20261218/indice.csv` — SHA-256 `3f81a63744667d40599a8b1b0ba5cfa48b4b0ab172f0a030e70f28cfea7bc83e`

- `exp/runs/verificacao-20261217/final-20261218/cut4_band.npz` — SHA-256 `0718fe0ac7c60cf3a77dd4a0946edf534be6b2a9208fa3f1009975e6204b014d`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h01.pdf` — SHA-256 `328a7277cde1db81f514fd972986b2874f10170928fef896e54bf6e90ed44f08`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h02.pdf` — SHA-256 `31d24437030825dd53e88fa26aa79d589c60a26d054fbd1f2dc3a5e3f55ad9ee`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h03.pdf` — SHA-256 `41f2529c067d9d3c29f9b27379fb2b7fc3c6ed9d9f05400a214218907fb4368c`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h04.pdf` — SHA-256 `d0f62bfe2d2b2fab5e4f0a52ee5768a134dad70dfd9430c613197dc09e750738`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h05.pdf` — SHA-256 `76ce542850bc00314c26dad6f4f73ea2752904b550c376164e63183078b1f5e3`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h06.pdf` — SHA-256 `3e1e0f9a6d0d411d1177efd79a460feb7e9d0b6a47acdd210cf9c85548e1c90f`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h07.pdf` — SHA-256 `fea722d42cbf2262c1f7e05a4389807aae9861340d28fd8dac38d0ea5069e703`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h08.pdf` — SHA-256 `c3e58f0e2b6f8b9c664687734165163b2b3a59d11d0dcd7b7127127fe5c4f9bb`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h09.pdf` — SHA-256 `cc7c83cbc85acbf9f7674cea21c893acdc827255296bc26003d9406a6953c34a`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h10.pdf` — SHA-256 `89acbbae6a81c9cdccabfc13ba36beef720f7d7dcc1076a05cae0a7e7cf0828e`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h11.pdf` — SHA-256 `726787626ce23c8326cdd8dd11b1b0273bd3c7c3de31f21f4b0548f85899e1a6`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h12.pdf` — SHA-256 `2e4d01ef4ae8972100e13f7410006e5122bb938a5ba5c3e16bc7ad0eff338e86`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h13.pdf` — SHA-256 `a3f1d4a7b66bedf3af145aed0f2aacc5bd91028fdba3ea7980c03fa104459772`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h14.pdf` — SHA-256 `3aa6a6e83d88fc482e348fb65732b892457fe35917bd5b85ca013b4e34fd8d7a`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h15.pdf` — SHA-256 `ce518e8efc99a049f644e02afa4026045b58dfa3a98dfe2630e7dd12a5359281`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h16.pdf` — SHA-256 `8c5d62971449263267c251339c71985e25bba3e620b30d24365a6e5de4177422`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h17.pdf` — SHA-256 `786b95a017799b91ccf790a073fb6556a77a32612f6d61af60813aae5e8cec65`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h18.pdf` — SHA-256 `55ab742bf778e3d38b341ce00e95878beab08f31cc54aaf050d7c7e47df3a037`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h19.pdf` — SHA-256 `4092122bc7799a6b3fda9426bf5ecc6ba37b519f3813c369db191edcd7de5f99`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h20.pdf` — SHA-256 `d9ade24b422d5a461c9ee80803bd0f9b4e7009e330a5998cb4624ed44a7f41a4`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h21.pdf` — SHA-256 `6c74b68025916f2196e1cfde02dc0490831cdfe27e291fe00126dc52882fbc59`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h22.pdf` — SHA-256 `c1259092a58d9f70ef948e3773aafa03b3851f201bf204365d554bd7c969d4fa`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h23.pdf` — SHA-256 `813593899fc94f285561972212f6160a5d0c9a5ab2e648105df30022ba327763`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h24.pdf` — SHA-256 `657d2da99417cccb214488493fdc69dc643032d0f58e260b24cbad6e1a4e1f8a`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h25.pdf` — SHA-256 `6886e0ef0605ac0cbaead5dd188dfaa22d9cb5b4eee543b9ab9eff2f707a23ec`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h26.pdf` — SHA-256 `67e73a8b22fe96b5b524fc5691ab0f3073277e96c831cac844a73ef2fe1aefdd`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h27.pdf` — SHA-256 `fbd837dccd9aa406bd7f05bf00602b85c38647351d9e9e2c730c7b92511f852e`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h28.pdf` — SHA-256 `39e3077844c7f08bd4356accd4d1f0da7e0c4efabb9fe25b3a64236ce3312fe5`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h29.pdf` — SHA-256 `b8c77530ad8ebb63735053a664ce18b84c47457b7a4bc96afa4cc4c8f9527802`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h30.pdf` — SHA-256 `c0a3a139589290ae15ae9f4dc10744d87fc80ef2766bb92ecdbc0235df63bf28`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h31.pdf` — SHA-256 `cd1bf9fb6d126c6d33631c9d2510f32fc5a257bb92d3a13295b6ae29de34dab7`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h32.pdf` — SHA-256 `4413a185669bfbe6acd8474bc9a181c28f3754eb928870f9d375570f407c2da4`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h33.pdf` — SHA-256 `c081e4eb07d38fb017790ec73df4345df7d9d30c64511b2a409d3f9c8dd0a47d`

- `exp/runs/verificacao-20261217/final-20261218/figuras/h34.pdf` — SHA-256 `79274562c04d66c1264ef430dc194895526cd1c8c71e28796fc5a4dc66aa8d38`

## AST-20261218T003852-287666 — Reprodução autónoma do caderno e dos testes radiais a partir do ZIP

**Registo:** 2026-12-18T00:38:52+00:00 · **Tipo:** software · **Estado:** completed

**Motivo:** Corrigir a ausência dos registos GYRE históricos em AST-20261218T003753-b93a74 e permitir verificar o estudo sem a instalação de evolução estelar.

**Método e parâmetros:** Conservar caminhos relativos e incluir os quatro gyre.log de referência, dados GOLF tratados, banda de potência de C1–PM2, parâmetros, históricos, perfis, catálogos, fontes, código e instruções. Num diretório isolado verificar SHA-256, audit_run.py --check, check.py e radial.py --check. Regenerar as páginas e equações a partir dos dados, recompilar e comparar as imagens a 1,6 píxeis por ponto.

**Resultado e limitações:** 470 ficheiros verificados. Confirmadas 12 evoluções, 1140 frequências e as tabelas radiais com 1800 comparações emparelhadas. Os dois TeX e o índice são idênticos byte a byte. As 34 páginas reproduzidas são idênticas píxel a píxel nesta escala. O arquivo não distribui as séries originais, o SDK ou o MESA. Repetir a aquisição dos centros GOLF e a campanha completa exige o projeto privado.

**Impacto no artigo:** Arquivo privado verificado, com as entradas e saídas utilizadas no caderno. O manifesto regista os hashes de cada elemento.

**Ficheiros no momento do registo:**

- `exp/analysis/hipoteses/package_book.py` — SHA-256 `6c103bdd70c34ac32d8801fc94f66f7162ac2927c78db6592ecdb1bc02244338`

- `exp/analysis/hipoteses/audit_run.py` — SHA-256 `33d4aab3ca3f0fc4090e4e7be8b89d4728ce74bcb06fb9bf9d36ee8bdfb45b95`

- `exp/analysis/hipoteses/observed.py` — SHA-256 `4a4440eb036db2903edb40aa511bdf135c8b08f2a5cc867d44ed4378d99e15a2`

- `exp/analysis/hipoteses/book.py` — SHA-256 `e801b29f93d2624940cd968afe05e6fc26129a39deabc166ed4a03c72139ebd2`

- `exp/analysis/hipoteses/radial.py` — SHA-256 `892defe3364c64f901c2137513790ac04ccf45d64cedd9d5a6dc31abe1128adb`

- `exp/analysis/hipoteses/check.py` — SHA-256 `b8e90a15c7b996da7c49d5d223e2dc85f67d68b468fce088ca8add486ad203a3`

- `exp/runs/verificacao-20261217/reproduzir.md` — SHA-256 `af84969b9a8e4c1090779e620f6b458b633c5e2015bca980f82629fb3bcdab28`

- `exp/runs/verificacao-20261217/Astrolab-Caderno-34.zip` — SHA-256 `cc4ad2f2039502de462f1c83c3a31be14c3923fbcd4b8dd31e2f9eb81f1e41ca`

- `exp/runs/verificacao-20261217/teste-arquivo.HPBuef/SHA256SUMS` — SHA-256 `c98678d950b82636118d2a6633be67784771f95aed26e4ec69c7a1dd4189cf5a`

- `exp/runs/verificacao-20261217/teste-arquivo.HPBuef/check-files.log` — SHA-256 `4a48c760875f65c0c241bad9fce21b479176c476065da525e092344e7c4bea02`

- `exp/runs/verificacao-20261217/teste-arquivo.HPBuef/replica/caderno.pdf` — SHA-256 `7c9256d308560304369d34cc36991befda88fd9ca4ce493d971cbc5b3c818d50`

- `exp/runs/verificacao-20261217/teste-arquivo.HPBuef/replica/caderno.log` — SHA-256 `11baed34f612e4208beca8ffa66d7838203619da2abf6f6ab67f4d61ed77db46`

- `exp/runs/verificacao-20261217/teste-arquivo.HPBuef/replica/indice.csv` — SHA-256 `3f81a63744667d40599a8b1b0ba5cfa48b4b0ab172f0a030e70f28cfea7bc83e`

- `exp/runs/verificacao-20261217/final-20261218/caderno.pdf` — SHA-256 `ffac1d4f53f34b61c19d9d791978c1116c2c16dc5384efa270cba405a30bff76`

## AST-20261218T110244-a5d822 — Recalibração, opacidades e transferência entre épocas

**Registo:** 2026-12-18T11:02:44+00:00 · **Tipo:** method · **Estado:** planned

**Motivo:** Distinguir erros de estrutura, superfície e observação.

**Método e parâmetros:** Recalibrar malha e tempo para M1 e M2. Substituir OP por gs98 e a09 na base, antes e depois do ajuste, mantendo baixa temperatura. Broyden até sete avaliações por caso. Comparar prescrições de superfície nos modos reservados e atividade entre épocas.

**Resultado e limitações:** Protocolo preparado, cálculos pendentes. Não constitui prova de convergência.

**Impacto no artigo:** Síntese organizada em torno da escolha entre misturas.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/calibrate.py` — SHA-256 `607db9d12fd6d4f314ccd8ff61e035a8f48356fb4643c11bc64a31921533fc4b`

- `exp/engine/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `exp/runs/verificacao-20261217/base/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/runs/verificacao-20261217/base/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/runs/verificacao-20261217/malha/M1/inlist` — SHA-256 `717d74abeb2706b35f12c557c7908bde90dfa4518979874271b3879eedcccdbf`

- `exp/runs/verificacao-20261217/malha/M2/inlist` — SHA-256 `c1e3884e81305dd558cf2c75043bee2054fbf30436cdeee66e6e4abdac7f68e2`

- `exp/runs/verificacao-20261217/tempo/M1/inlist` — SHA-256 `94a777257a61a52769ee247cc9709f3f2ad83cc52ec5bfbc2e62ca93a27faefd`

- `exp/runs/verificacao-20261217/tempo/M2/inlist` — SHA-256 `14688b7b39edaeb3440e6f5034f1d6f3775b54bfb83d8bbf44eaf4523fbfebea`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

## AST-20261218T110742-1b8200 — Atividade de 1996 e três listas de frequências BiSON

**Registo:** 2026-12-18T11:07:42+00:00 · **Tipo:** bibliography · **Estado:** completed

**Motivo:** Distinguir duração da série e nível de atividade.

**Método e parâmetros:** Fluxo diário F10.7 às 20 UTC de 11 de abril a 10 de outubro, https://www.spaceweather.gc.ca/solar_flux_data/daily_flux_values/F107_1996_2007.txt. Extração das tabelas 1 a 3 de Broomhall et al. (2009), n de 12 a 25 e graus 0 a 3.

**Resultado e limitações:** 183 datas consecutivas, 56 modos por tabela. Verificação da tabela 3 contra o catálogo local. As listas provêm da mesma série.

**Impacto no artigo:** Usar os níveis de 64 e 118 sfu como referências de atividade e distinguir a interpolação de uma observação simultânea.

**Ficheiros no momento do registo:**

- `exp/runs/solar-20261218/f107.csv` — SHA-256 `33dd71c702df7a4a9082f59d02bb4bd9e9fb428faf733e97b3e8d0edac1e70b3`

- `exp/runs/solar-20261218/bison.csv` — SHA-256 `8785fa6cba2bc0727ac3fb3f9f5ec55751d12db4f6ff822c6579538da3aa5aa1`

- `exp/analysis/solar/extract.py` — SHA-256 `f36bf73b6f94e3522199f1835fb705c7102ee984df159124d01bff67c8089248`

- `meta/baseres/sun/artigos/Broomhall2009.pdf` — SHA-256 `0f6033a416f61990c1bbfedd448b209b9f07a156af9b71d26a1d4eaed276f2f0`

- `meta/baseres/sun/dados/BiSON_Broomhall2009_quiet.txt` — SHA-256 `cf80c73b54e6d589032ec8e95c680e85cb4c158dca366ff3cde3a8d60d655a7a`

## AST-20261218T110742-ddd69e — Compilação exploratória em cache local

**Registo:** 2026-12-18T11:07:42+00:00 · **Tipo:** execution · **Estado:** failed

**Motivo:** Testar a composição do artigo antes da revisão.

**Método e parâmetros:** Tectonic em modo offline. Ensaios de classe e fontes numa cópia.

**Resultado e limitações:** Faltaram size11.clo e fontes Latin Modern nos primeiros três ensaios. A variante a 10 pt compilou no quarto.

**Impacto no artigo:** Verificar paginação e equações na versão final.

**Ficheiros no momento do registo:**

- `exp/runs/solar-20261218/test/build.log` — SHA-256 `906cdd8d79959f9071642b4a80c75176e02141fa760ffc6a35f0e09943e79f0e`

- `exp/runs/solar-20261218/test/ten.log` — SHA-256 `9b85e3217b5c804d7d806228acfae4fbff7c8fec362ba61d86ddfd8d9871d04b`

- `exp/runs/solar-20261218/test/ten2.log` — SHA-256 `197e4d7f4715846199487a8614e554b2af2e6acb8722110eb49d2695189348ec`

- `exp/runs/solar-20261218/test/ten3.log` — SHA-256 `bb98a3bd51d11589cb228c3c002d661e2653c9323410c1d8822b5ee397affc0a`

- `exp/runs/solar-20261218/draft/main.tex` — SHA-256 `0166f2c679264b5d34267cc92e768f50a68c8363b117d1612abc68b568750ce8`

## AST-20261218T111037-0dfef5 — Transferência entre graus com leis alternativas e teste em duas janelas

**Registo:** 2026-12-18T11:10:37+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Distinguir dependência da prescrição, atividade e variação temporal.

**Método e parâmetros:** Ajustes lineares BG2, BG cúbico e potência 4,9 em dipolos BiSON. Validação por remoção de um dipolo e transferência para 27 modos GOLF. 300 realizações emparelhadas. Duas FFT de 91 dias com 87 úteis em cada série.

**Resultado e limitações:** Os valores de referência foram reproduzidos. RMS de 0,212 a 0,469 em M1 e de 0,662 a 2,269 microHz em M2. A atividade média das duas janelas difere só 0,040 sfu, com diferenças RMS entre centros de 0,253 a 0,263 microHz.

**Impacto no artigo:** Distinguir a amplitude de variação sistemática de uma incerteza probabilística. As janelas não amostram fases opostas do ciclo. A interpolação não fornece novos dados simultâneos.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/windows.py` — SHA-256 `2c3158fe0fb53565bef85aef7a6fd30ce5dc90b97b9c6c3c28ffb609ff84e2b0`

- `exp/analysis/solar/analyse.py` — SHA-256 `2a9fc4c324a9d0b352cee88de15f5738e33e8f3e0a90450d10064a13ff576892`

- `exp/analysis/golf.py` — SHA-256 `32cebe5b97c329b25dc60be8e37b27515d0bbe477754f89dc5d972625dafcf6e`

- `exp/analysis/diagnostics.py` — SHA-256 `8709796f789a6f297eec501a533dd4e73c971af3420a97a8921c012cdef56cee`

- `exp/analysis/hipoteses/common.py` — SHA-256 `3d49e41979775e771a4558d6d6d5699bf9975d1dd526ed710eecbfa36ed4782f`

- `exp/analysis/hipoteses/metrics.py` — SHA-256 `22a8f5a1f6606491ac3155a01f73de47cfcec8f59a5f796b2dbc535f075b7f90`

- `exp/runs/solar-20261218/f107.csv` — SHA-256 `33dd71c702df7a4a9082f59d02bb4bd9e9fb428faf733e97b3e8d0edac1e70b3`

- `exp/runs/solar-20261218/bison.csv` — SHA-256 `8785fa6cba2bc0727ac3fb3f9f5ec55751d12db4f6ff822c6579538da3aa5aa1`

- `exp/runs/solar-20261218/pilot/epochs.csv` — SHA-256 `4f5b2c542df1a6143ed6bc8453925eeef1ba3deadd80a42116f9564bd73e3ed4`

- `exp/runs/solar-20261218/pilot/fits.csv` — SHA-256 `9590cc5f89c357215ebd06dee5b6373909326a66956c070715f72cc6f4416784`

- `exp/runs/solar-20261218/pilot/models.csv` — SHA-256 `9c5ab87ca34c76a1332f883ec74073a4daf890143e8bb333bdffbb15283298e3`

- `exp/runs/solar-20261218/pilot/modes.csv` — SHA-256 `6c912974465ffa5bacd579b262367b6237d18d0cf77af7c6e23d44ca16d0caa1`

- `exp/runs/solar-20261218/pilot/paired_mc.csv` — SHA-256 `8e26019098a08b8cf2284661eb3d352bd771477d8110e330432269691f1c2b11`

- `exp/runs/solar-20261218/pilot/profiles.csv` — SHA-256 `961af9915de8c16bd4625ad0ceffd9e34843cdbe29add9007973480d5cf4ce9b`

- `exp/runs/solar-20261218/pilot/shifts.csv` — SHA-256 `8961de538c9ccd15ccf6baefe29b61c58ef835070abc4641a362df39edc21f18`

- `exp/runs/solar-20261218/pilot/spread.csv` — SHA-256 `00a78833c569158594b4c7a61df29e7ee6aca3b066b0eb30ef70d1dd4445fb4c`

- `exp/runs/solar-20261218/windows/window_differences.csv` — SHA-256 `0cf182cdada52a842e9ad4198d4735537adf84e387473b245afbfa13ca38e7fb`

- `exp/runs/solar-20261218/windows/window_modes.csv` — SHA-256 `12aa9fd0baa73b9d774d865ed228638d6959d9dc926757ca9b1dba95dc70f2ac`

- `exp/runs/solar-20261218/windows/windows.csv` — SHA-256 `8e949a12a7fd2c0ec82f5ce9e4fb3af3b3a13dfd0be77f548b5cbe70e13c675e`

- `exp/runs/verificacao-20261217/base/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/runs/verificacao-20261217/base/M2/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/runs/verificacao-20261217/base/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/verificacao-20261217/base/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/runs/verificacao-20261217/base/M1/solar.profile` — SHA-256 `e70aa5cbc0c04b7953f7213157b55510ba886c4bb3bd47c647fff0614c4256ad`

- `exp/runs/verificacao-20261217/base/M2/solar.profile` — SHA-256 `8ebb8753d47a1f5d4aa1fdd1849a211f150f9477294a485d0883cde36df3407e`

- `exp/runs/verificacao-20261217/base/M3/solar.profile` — SHA-256 `b4910bdf75e50a04bf234dae506c54c38ce571d33097fd0ff28fba8609823dcb`

- `exp/runs/verificacao-20261217/base/M4/solar.profile` — SHA-256 `708af53db78faabfd55e8ec29f02d75660bb73d001a1ca3e81e6da9e52a28fdd`

- `exp/runs/verificacao-20261217/base/M1/LOGS/history.data` — SHA-256 `0786693e0454ab3be60ee0345f6614b34285d63fe1bbb1ef792edd9d91ebe489`

- `exp/runs/verificacao-20261217/base/M2/LOGS/history.data` — SHA-256 `a1771f2dbd9a66f74252c44a05bed0cdb3144e63d729b3b114ae72fc09a2b8de`

- `exp/runs/verificacao-20261217/base/M3/LOGS/history.data` — SHA-256 `9791de6a65273a61fb9965d188b36de8ff3b329d981563a38e3aa0670d32ea55`

- `exp/runs/verificacao-20261217/base/M4/LOGS/history.data` — SHA-256 `94dd79d7aa6625b125f8a7209f0268fd1d83577692530ce62e7595c6df843e3e`

- `exp/runs/verificacao-20261217/base/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/runs/verificacao-20261217/base/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/runs/verificacao-20261217/base/M3/inlist` — SHA-256 `684327ebdc25a0b0f0dbb0b6ad72a0b58cbb19ab301f9d529b64375f2b205b64`

- `exp/runs/verificacao-20261217/base/M4/inlist` — SHA-256 `f480b8238afceb54a32e86b37d3120e04db8444644ec9a2eac44d2f2ab282791`

- `exp/runs/verificacao-20261217/malha/M1/freqs_summary.txt` — SHA-256 `bed425918007ddc76b6e6baf6694febb0dfdc578cbbef32da574403aa6937891`

- `exp/runs/verificacao-20261217/malha/M2/freqs_summary.txt` — SHA-256 `c9b657526c3fd2af69de4a8a1437164ca2f17f03aba88e0d241a89367dfcb0da`

- `exp/runs/verificacao-20261217/malha/M3/freqs_summary.txt` — SHA-256 `72b4955355b8e7f49d99713ac5ca7134d08225f6ce73209d12cb339eaae8cd1d`

- `exp/runs/verificacao-20261217/malha/M4/freqs_summary.txt` — SHA-256 `7d61a0e881a0171dcec140131d3f944b7156545b195473b1c06f86dbec45ce6f`

- `exp/runs/verificacao-20261217/malha/M1/solar.profile` — SHA-256 `b4b454a55d366cac39679c1a494bf831c53f1f84efc24664929e55f50fdad182`

- `exp/runs/verificacao-20261217/malha/M2/solar.profile` — SHA-256 `07c7340a97caffbac7a043184ace141e385fbb1f491c163dcae2c8717a529c60`

- `exp/runs/verificacao-20261217/malha/M3/solar.profile` — SHA-256 `06dfd22047ef951dd1067ffe56c6eb04e27ac9815281b0c8b2e767d3a49e3ac6`

- `exp/runs/verificacao-20261217/malha/M4/solar.profile` — SHA-256 `eef0c2f79172fa79d3329553b2e7530c1c68f909e01769b74a13bc43dcaa7191`

- `exp/runs/verificacao-20261217/malha/M1/LOGS/history.data` — SHA-256 `7ab85c91255ad67f8fbe0ae169bfd218148e1953adc6919f78e4fde1e98f797b`

- `exp/runs/verificacao-20261217/malha/M2/LOGS/history.data` — SHA-256 `18eded3c7247d09dc3caa27744ac43bf30284b661a1050f4a887db8674bbf855`

- `exp/runs/verificacao-20261217/malha/M3/LOGS/history.data` — SHA-256 `604d2a39fc4c1f9898fb0737292d7ab5f37e8045fa772f38351a482e03d12355`

- `exp/runs/verificacao-20261217/malha/M4/LOGS/history.data` — SHA-256 `337d74a2850f1c81fa8b42d5065846e86e0678d799edf858ec06036ebc1599da`

- `exp/runs/verificacao-20261217/malha/M1/inlist` — SHA-256 `717d74abeb2706b35f12c557c7908bde90dfa4518979874271b3879eedcccdbf`

- `exp/runs/verificacao-20261217/malha/M2/inlist` — SHA-256 `c1e3884e81305dd558cf2c75043bee2054fbf30436cdeee66e6e4abdac7f68e2`

- `exp/runs/verificacao-20261217/malha/M3/inlist` — SHA-256 `5809787bab407a4ffa5f5fd522e43fc980e8644f75bc8aee391b0f1d10fdadd4`

- `exp/runs/verificacao-20261217/malha/M4/inlist` — SHA-256 `90474891c0eded3cfea57160474983d523c6f5ac11b4f6cfb3e5ceb36a5f0237`

- `exp/runs/verificacao-20261217/tempo/M1/freqs_summary.txt` — SHA-256 `7ad624cffd38d7a652daeee520c8f406d7f6307ebf9f6f36855630b82493afae`

- `exp/runs/verificacao-20261217/tempo/M2/freqs_summary.txt` — SHA-256 `3bb5e877b28ee8ace26934e13ff5e0c9a2b5f1312f733da2d1fdcd7f5173d891`

- `exp/runs/verificacao-20261217/tempo/M3/freqs_summary.txt` — SHA-256 `245cf397feac253b81b15765e0b704279fce3fdfe8f0f861de643774f9fbbdc7`

- `exp/runs/verificacao-20261217/tempo/M4/freqs_summary.txt` — SHA-256 `5697b8739f84a6bf98fafaa04fbedbba92d3f140957d732675dd954d18ba263e`

- `exp/runs/verificacao-20261217/tempo/M1/solar.profile` — SHA-256 `dfe7623ee49cac93617037bc32475fabbf80ff2b5537023107a23541648877ce`

- `exp/runs/verificacao-20261217/tempo/M2/solar.profile` — SHA-256 `2fc892cb3143f907309a65d87c04d376e23bd46895a5dee2e194f3c1a04cdef7`

- `exp/runs/verificacao-20261217/tempo/M3/solar.profile` — SHA-256 `5ca93979710e78d4e248efe9596d94f8332abf2a3d7109cbfa964b1c6a0b627f`

- `exp/runs/verificacao-20261217/tempo/M4/solar.profile` — SHA-256 `a9180ba28732825a62ab9bf65409d7be3c15fb0ae0b9ac0e51b7f8924f086714`

- `exp/runs/verificacao-20261217/tempo/M1/LOGS/history.data` — SHA-256 `a6d310cc84abedc733c65b5f6cdeb8d88dbcfaf385c6c512e80101f0e7f3ad5a`

- `exp/runs/verificacao-20261217/tempo/M2/LOGS/history.data` — SHA-256 `5bae7b0fa8e885884a2c7cc12b920919cca7e2884d0ca47c61036d8faf6f95fe`

- `exp/runs/verificacao-20261217/tempo/M3/LOGS/history.data` — SHA-256 `bb8f4a89fa52ccea94b55e04d8c221b7f881089c5dd54cbfe4dcd5ea62644968`

- `exp/runs/verificacao-20261217/tempo/M4/LOGS/history.data` — SHA-256 `cf43221a786b585b5a09be386aec248da2f2406b9eecebf1622c73a1d29d9619`

- `exp/runs/verificacao-20261217/tempo/M1/inlist` — SHA-256 `94a777257a61a52769ee247cc9709f3f2ad83cc52ec5bfbc2e62ca93a27faefd`

- `exp/runs/verificacao-20261217/tempo/M2/inlist` — SHA-256 `14688b7b39edaeb3440e6f5034f1d6f3775b54bfb83d8bbf44eaf4523fbfebea`

- `exp/runs/verificacao-20261217/tempo/M3/inlist` — SHA-256 `c1f49b7bb06d4969eae8dd425b2e622a570f0678bdafdaaca043a846c4c14687`

- `exp/runs/verificacao-20261217/tempo/M4/inlist` — SHA-256 `e41ccdc1439872edfdd64b760792b2b26bbdb55c60eb3cab83d967bf38c6b6fc`

- `exp/runs/golf-t2yv3pt9/obs/parameters.npz` — SHA-256 `787ea8fcc050cdddc1e807af7977cba1b1402e1b438bdb7237b572b861e0fe54`

- `exp/runs/golf-t2yv3pt9/obs/mc_centres.npy` — SHA-256 `5c11e01cc576ec45c70cabb9f4630be33d167274c9d191060472c19443965d7e`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm1_960411_961010.dat` — SHA-256 `158e6f05bf3802d4d557a38132d11372617cd89e6a5e384d3357192879b1a3e2`

- `meta/student_project-package_26-27/DataSeries/data2_calib1_pm2_960411_961010.dat` — SHA-256 `9299fe4f4c8a807c4df46f5d53f48134e994f04deff1b0564d28ea76496e2d1a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm1_960411_961010.dat` — SHA-256 `25e50587a05841be14cc08cdb9f030dbb560f16eb59bfa94be42444f9065e58a`

- `meta/student_project-package_26-27/DataSeries/data2_calib2_pm2_960411_961010.dat` — SHA-256 `77a488feafd10178a92bfb25c13af009dd4ce402828210be173cb0e627c75ec6`

- `meta/student_project-package_26-27/SoundSpeed/basu_09.txt` — SHA-256 `accb9f0df84adf868b139f4a2f746e10bd02cd56290f42b60fec7e270c30cb78`

## AST-20261218T111655-70aa18 — Ensaios de composição da tabela de sensibilidade

**Registo:** 2026-12-18T11:16:55+00:00 · **Tipo:** execution · **Estado:** failed

**Motivo:** Testar a inserção de linhas geradas pelo Python na revisão.

**Método e parâmetros:** Tectonic em cache local, no rascunho com os ensaios disponíveis.

**Resultado e limitações:** Falharam a expansão de input no alinhamento e a fonte mono. Uma macro de leitura e os prefixos em itálico permitiram compilar 12 páginas.

**Impacto no artigo:** O primeiro PDF é preliminar. A tabela final aguarda as seis calibrações.

**Ficheiros no momento do registo:**

- `exp/runs/solar-20261218/test/first.log` — SHA-256 `91b258babf0af8785f85d764bca8c9fa57d087105fb3644896b1ca096dd14d89`

- `exp/runs/solar-20261218/test/second.log` — SHA-256 `b441e4af71623d6135fa24ed03aa357f49a3b230a96913ab14d42a5ffbaea7d4`

- `exp/runs/solar-20261218/test/third.log` — SHA-256 `2496aeab2f331c885603271e19b5e8c50ecbd4294ac0e4cb912102fe1c47608c`

## AST-20261218T111656-832ca9 — Nós comuns OP e OPAL e sensibilidade das razões à atividade

**Registo:** 2026-12-18T11:16:56+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Distinguir a diferença das tabelas à mesma composição da resposta de uma evolução inteira e avaliar a estabilidade de r02.

**Método e parâmetros:** Nós de log T e log R próximos de 0,1, 0,4 e 0,7 raios solares, nas duas misturas, Z de 0,01 e 0,02. Contrastes dos catálogos BiSON sobre sete razões.

**Resultado e limitações:** A 0,4 R o nó com X=0,7 e Z=0,02 dá +2,09% de OP para OPAL nas duas misturas. A 0,7 R os módulos não excedem 0,47%. De 64 sfu à referência de 1996 o RMS da alteração em r02 é 0,000040.

**Impacto no artigo:** Os nós de tabela não são valores interpolados pelo MESA. Separar estes contrastes da evolução e explicitar a pequena dependência das razões com a atividade.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/opacity.py` — SHA-256 `84771aa3e5836771fd3df87cd04e99e2b8cfa3ba4aa46e2de7314f69fbdec7fc`

- `exp/analysis/solar/contrast.py` — SHA-256 `9f84689199a086813c143561d6590d649881ebe96ecef441fe985ef9982bd758`

- `exp/runs/solar-20261218/opacity_nodes.csv` — SHA-256 `b4f7ac4362582901ed26ac3a9c2021f76abc927a0b30cb7a5f56675b002f351e`

- `exp/runs/solar-20261218/kap.sha256` — SHA-256 `58c376ff07f0d6afbce08f563e180042b0b520bb863a902a97de8db0a4791069`

- `exp/runs/solar-20261218/pilot/shifts.csv` — SHA-256 `8961de538c9ccd15ccf6baefe29b61c58ef835070abc4641a362df39edc21f18`

- `exp/runs/solar-20261218/pilot/contrasts.csv` — SHA-256 `5cb7b9a2a77072fdb9d942c986152f3491fd0e894531face23082809040e2e8c`

- `exp/runs/solar-20261218/pilot/epoch_ratios.csv` — SHA-256 `4eab6aade108129ad06edfde4800bb38e2349ba200b51f94e2436ddf31fb2492`

- `exp/runs/solar-20261218/pilot/changes.csv` — SHA-256 `6229228aa354c3c0bc22112c2e11465c127431720974dc185d620b0d1df07ce3`

- `exp/runs/verificacao-20261217/base/M1/solar.profile` — SHA-256 `e70aa5cbc0c04b7953f7213157b55510ba886c4bb3bd47c647fff0614c4256ad`

- `exp/runs/verificacao-20261217/base/M2/solar.profile` — SHA-256 `8ebb8753d47a1f5d4aa1fdd1849a211f150f9477294a485d0883cde36df3407e`

- `exp/runs/verificacao-20261217/base/M3/solar.profile` — SHA-256 `b4910bdf75e50a04bf234dae506c54c38ce571d33097fd0ff28fba8609823dcb`

- `exp/runs/verificacao-20261217/base/M4/solar.profile` — SHA-256 `708af53db78faabfd55e8ec29f02d75660bb73d001a1ca3e81e6da9e52a28fdd`

- `exp/runs/verificacao-20261217/base/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/runs/verificacao-20261217/base/M2/freqs_summary.txt` — SHA-256 `444d060885e726390c976f31d98ba065b5fa7675d5870bb28128c01b461e4f34`

- `exp/runs/verificacao-20261217/base/M3/freqs_summary.txt` — SHA-256 `db8db411fa8ef1eae4e88de63c7d1aba8a0fb0ecc0ff272ba83516c70c2db465`

- `exp/runs/verificacao-20261217/base/M4/freqs_summary.txt` — SHA-256 `26009e797221730f9a6c41006c0aae4cde3b15f1536d2aab81697830770c32d1`

- `exp/.local/mesa-24.08.1/data/kap_data/gs98_z0.01_x0.5.data` — SHA-256 `79af00123456c4940e934b79681db673264848689f1899dfb78d1c2655bb97d6`

- `exp/.local/mesa-24.08.1/data/kap_data/gs98_z0.01_x0.7.data` — SHA-256 `de2f55919ce969b0941b8ca6c663d7d672dfbb974acbd6cd3bf978c213876b2c`

- `exp/.local/mesa-24.08.1/data/kap_data/gs98_z0.02_x0.5.data` — SHA-256 `dc41da106d11d494af1382267812697a556f983f08ce6eaa0703fb50c0879d9c`

- `exp/.local/mesa-24.08.1/data/kap_data/gs98_z0.02_x0.7.data` — SHA-256 `de88cf4d402b99190ea395530152d03041cbcc95e0be8e169a1ff320b3b3cdbe`

- `exp/.local/mesa-24.08.1/data/kap_data/a09_z0.01_x0.5.data` — SHA-256 `e88c73644541358c0096ea10e8d3ae5e1eaa95c9f2ac9929602a79ab63d75edc`

- `exp/.local/mesa-24.08.1/data/kap_data/a09_z0.01_x0.7.data` — SHA-256 `4c31a95baab7cbb852224462f75b9061db34a453c724d8d85352630401f5b0eb`

- `exp/.local/mesa-24.08.1/data/kap_data/a09_z0.02_x0.5.data` — SHA-256 `caef92e7ac2e22b412723b9243b143ab3c05ff36307264fff62a57a93332d841`

- `exp/.local/mesa-24.08.1/data/kap_data/a09_z0.02_x0.7.data` — SHA-256 `a56d6d5e7d2b34d153b30d2ba493b42e7c31ffb124d383503a3861b125f5206e`

- `exp/.local/mesa-24.08.1/data/kap_data/OP_gs98_z0.01_x0.5.data` — SHA-256 `4db2be9eea778748099161808bf6f2c26273ce6ea807a11c34e87f21471d1a5a`

- `exp/.local/mesa-24.08.1/data/kap_data/OP_gs98_z0.01_x0.7.data` — SHA-256 `3588b68395f468707c7eefffb2835dcef67572c1f4949fe36899c65534de747f`

- `exp/.local/mesa-24.08.1/data/kap_data/OP_gs98_z0.02_x0.5.data` — SHA-256 `a5c6005a8888b74bc32928db1537368d5b4d6bc18a7e430f20ab5e0a464feb57`

- `exp/.local/mesa-24.08.1/data/kap_data/OP_gs98_z0.02_x0.7.data` — SHA-256 `56187f8609ca56718b278783c0ac4c23f8d157a15c13169dd4aea23d69885fcc`

- `exp/.local/mesa-24.08.1/data/kap_data/OP_a09_nans_removed_by_hand_z0.01_x0.5.data` — SHA-256 `1a396f49fbc331f6cb0bd454d187943ad831505fe34706a1ea3cd8ef5163bcaf`

- `exp/.local/mesa-24.08.1/data/kap_data/OP_a09_nans_removed_by_hand_z0.01_x0.7.data` — SHA-256 `0d305e5159130c90e2b1bf126111c20913720f68f138c491965d4474518aa6d8`

- `exp/.local/mesa-24.08.1/data/kap_data/OP_a09_nans_removed_by_hand_z0.02_x0.5.data` — SHA-256 `5521257e23bfb0acccbc17cc8e35fd119ca65176610a34499f58459d4720ca34`

- `exp/.local/mesa-24.08.1/data/kap_data/OP_a09_nans_removed_by_hand_z0.02_x0.7.data` — SHA-256 `83caf7a8b5153f44bf1cd8d105ef7d1c76634dd8969fc54de2f4edb5d5ecb3ac`

## AST-20261218T111816-4e2058 — Estrutura do artigo e separação entre erro sistemático e ruído

**Registo:** 2026-12-18T11:18:16+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Responder à pergunta sobre a composição a partir da velocidade do som, das razões e de frequências reservadas.

**Método e parâmetros:** Reorganização das secções 8 a 12, figura de atividade, tabela gerada, instruções e preparação da inclusão de dados no ZIP. Ensaios de paginação a duas colunas no rascunho.

**Resultado e limitações:** Rascunho de 12 páginas em cache local. Secção 10 e conclusão provisórias até terminar as calibrações. Redução do controlo rotacional a uma secção e deslocação da análise de cortes para a observação.

**Impacto no artigo:** A versão de trabalho conserva os ensaios externos ao texto no arquivo de desenvolvimento. O artigo final só deve usar dados verificados.

**Ficheiros no momento do registo:**

- `exp/runs/solar-20261218/draft/alcance.tex` — SHA-256 `f76ce91c81ebe82589a59db726e40dcab12231b429e7beaebe7c46cf149673ff`

- `exp/runs/solar-20261218/draft/analise.tex` — SHA-256 `d814f55a8d4b30561b39683be647f55e7f210a6b52e15b242de6d06c18175027`

- `exp/runs/solar-20261218/draft/atividade.tex` — SHA-256 `74394358b064d4393db9e8753889965fb45ab21246b8be6bcb96605461b2d388`

- `exp/runs/solar-20261218/draft/calibracao.tex` — SHA-256 `1973877ab0b0a917cf6a83fccf374104d92951e6519c35aa5d1a8a0843ab781a`

- `exp/runs/solar-20261218/draft/conclusao.tex` — SHA-256 `fc7e19141c3c7f022c1610ac9ac9bb0af7faff93c4975ce37606e0fb712036a5`

- `exp/runs/solar-20261218/draft/controlos.tex` — SHA-256 `a5f8ca0fb4a9d6814341ff543c3049f6af4c79e4882c87a99dbff65f1754f435`

- `exp/runs/solar-20261218/draft/interior.tex` — SHA-256 `b4f08d74fc7847bfabc1d34b4df21a7552addf606b1fb95955b05f4bb90281be`

- `exp/runs/solar-20261218/draft/main.tex` — SHA-256 `fc606e4c213f2b35d497676ffad353a784c3b14500bf27e2b79ba305a35e34f3`

- `exp/runs/solar-20261218/draft/modos.tex` — SHA-256 `b3f63928c194d125590a092f7d9c677565fe1d1b06d5bf45f0a8a4c10ab47351`

- `exp/runs/solar-20261218/draft/observacao.tex` — SHA-256 `a57300e4c83315f3dd9341831a4f305f7c1c00141e271cbc2c1d3837f13eed54`

- `exp/runs/solar-20261218/draft/opacidade.tex` — SHA-256 `593b28700b1e796a2f97361ea8c5667c7058d89127f06376c0fd32d88798d26b`

- `exp/runs/solar-20261218/draft/pares.tex` — SHA-256 `511b2dba92cf68cc964903d47bcd7de626bb0004c93710d1d3187289e1233d7d`

- `exp/runs/solar-20261218/draft/resolucao.tex` — SHA-256 `3d5c8c574001205ef2aef8fae67130bcbe67358c6e231dd9570575d46c92ae21`

- `exp/runs/solar-20261218/draft/rotacao.tex` — SHA-256 `91f2aa594412d9bee81fbb1efa7988759ee59972a6323948f8e4359dad7e2e9f`

- `exp/runs/solar-20261218/draft/README.md` — SHA-256 `2227c6f95013cb4d01a905e2c7336bcf5e16dc7919d750e37af2873117165f08`

- `exp/runs/solar-20261218/draft/references.bib.add` — SHA-256 `df77c70ed7a4780b61af8b743f0a1af64797e1bbeccd72b6ee98fe9bcc882a96`

- `exp/runs/solar-20261218/draft/package_source.py` — SHA-256 `b6e375559a9d083c1cf9960005acb9599c2377affc3e543e6f0f59945ab5d428`

- `exp/runs/solar-20261218/draft/figuras/atividade.pdf` — SHA-256 `30d286a154e9657c78d0ab10328f030b406a547addbddc04a05bc86178ff8627`

- `exp/runs/solar-20261218/previous/report/main.tex` — SHA-256 `cc95e7802386e4355e4096737419f655efe2420672dbf4b60527b009b95a37e2`

- `exp/analysis/solar/README.md` — SHA-256 `f09283abe6671ac87236f5ac3f0dabe05ac1c8c64a971ac9faf247b0f1a841f7`

- `exp/analysis/solar/table.py` — SHA-256 `79dd34b6a4f08d92414ef14fa075a0ae31b64c045e7742acf983f8afdf251b90`

- `exp/analysis/solar/figure.py` — SHA-256 `b26abc68fbb0c3c644baab0cdf9a259bcb5cbf6eef666d2fc2c0fbc7a5107e1c`

- `exp/runs/solar-20261218/test/fourth.log` — SHA-256 `0aed6f431a1a83cf8473d267e5d89230f5d1be0398eeaeb91e5e4dbdf46d24f6`

## AST-20261218T113139-5b06db — opal M1 · calibração 0

**Registo:** 2026-12-18T11:31:39+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Separar os efeitos da resolução, das opacidades e do reajuste solar.

**Método e parâmetros:** Broyden, uma thread, idade 4,57 Gyr, alvos 1, 1, 0.0231, módulo do logaritmo inferior a 0,00015. Sem dados sísmicos no ajuste.

**Resultado e limitações:** Resíduos logarítmicos L, R, Z/X [-0.01323960855752106, -0.004782211994606574, 0.0016316818052240967]. GYRE com 75 modos.

**Impacto no artigo:** Apenas soluções dentro das três tolerâncias entram no contraste recalibrado. Os ensaios OPAL iniciais medem o efeito a parâmetros fixos.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/calibrate.py` — SHA-256 `607db9d12fd6d4f314ccd8ff61e035a8f48356fb4643c11bc64a31921533fc4b`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/engine/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `exp/runs/verificacao-20261217/base/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/runs/verificacao-20261217/base/M1/LOGS/history.data` — SHA-256 `0786693e0454ab3be60ee0345f6614b34285d63fe1bbb1ef792edd9d91ebe489`

- `exp/runs/solar-20261218/opal/M1/0/freqs_summary.txt` — SHA-256 `9f93ea3e82667cd4dea0be104601291502a6283abc46645a27f76cca3da23b1e`

- `exp/runs/solar-20261218/opal/M1/0/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/solar-20261218/opal/M1/0/gyre.log` — SHA-256 `c7a0585ee12f76d3dca270175d92f2e0007e92e8b942138146f2bd422dde094f`

- `exp/runs/solar-20261218/opal/M1/0/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/solar-20261218/opal/M1/0/inlist` — SHA-256 `36489f522a44ad59d9c641896bde4df89c7dced9d8f70663c53d06fbce195a0e`

- `exp/runs/solar-20261218/opal/M1/0/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/solar-20261218/opal/M1/0/result.json` — SHA-256 `8785971544a34fc2623d254e688aa683d9e048476de5fd9d5432d0ea613d57bf`

- `exp/runs/solar-20261218/opal/M1/0/run.log` — SHA-256 `23d994983766439e952e8d22d0e1da183e86893748c05d0652b1fc566bfe270c`

- `exp/runs/solar-20261218/opal/M1/0/solar.mesa` — SHA-256 `56a359cbd684dd01f74e977707071b6be07f74ff5efbbdacb5be85c1ae62f643`

- `exp/runs/solar-20261218/opal/M1/0/solar.mod` — SHA-256 `1de64fa6e91e037cf9583c04de2465c751c8762c22e1724e7de21483b681aed9`

- `exp/runs/solar-20261218/opal/M1/0/solar.profile` — SHA-256 `9c2f80771364726322fd19d90b52cb2d01edaa72d153e790c0418a7244af2b5c`

- `exp/runs/solar-20261218/opal/M1/0/LOGS/history.data` — SHA-256 `fb10199d2186197b47356d6ef8e4fed5fe8e53398095ddfe47c6eecb6e170b75`

## AST-20261218T113200-59fe13 — opal M2 · calibração 0

**Registo:** 2026-12-18T11:32:00+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Separar os efeitos da resolução, das opacidades e do reajuste solar.

**Método e parâmetros:** Broyden, uma thread, idade 4,57 Gyr, alvos 1, 1, 0.0181, módulo do logaritmo inferior a 0,00015. Sem dados sísmicos no ajuste.

**Resultado e limitações:** Resíduos logarítmicos L, R, Z/X [-0.002308555278389643, -0.0007936188756380156, 0.001137720086739396]. GYRE com 74 modos.

**Impacto no artigo:** Apenas soluções dentro das três tolerâncias entram no contraste recalibrado. Os ensaios OPAL iniciais medem o efeito a parâmetros fixos.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/calibrate.py` — SHA-256 `607db9d12fd6d4f314ccd8ff61e035a8f48356fb4643c11bc64a31921533fc4b`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/engine/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `exp/runs/verificacao-20261217/base/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/runs/verificacao-20261217/base/M2/LOGS/history.data` — SHA-256 `a1771f2dbd9a66f74252c44a05bed0cdb3144e63d729b3b114ae72fc09a2b8de`

- `exp/runs/solar-20261218/opal/M2/0/freqs_summary.txt` — SHA-256 `18cd09701a95120575daf4eb1f29ef7a617cb23a415ce2e70cd9e9ebeacb4208`

- `exp/runs/solar-20261218/opal/M2/0/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/solar-20261218/opal/M2/0/gyre.log` — SHA-256 `73d1b2a20bcca44ca7b396bf3b8496742f93697cbc1dd2ce72fe49fdce70910f`

- `exp/runs/solar-20261218/opal/M2/0/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/solar-20261218/opal/M2/0/inlist` — SHA-256 `8c76e7d11e0fb4da1c799837dafd602e5192cff8f07a87a9f35559d99929e3f3`

- `exp/runs/solar-20261218/opal/M2/0/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/solar-20261218/opal/M2/0/result.json` — SHA-256 `1f508c292670b24eb5f2b20c963882a319bae0e274493040e3dc12d1c175cbbe`

- `exp/runs/solar-20261218/opal/M2/0/run.log` — SHA-256 `8714656b1dd32f04f648e4512cef310bb40676f7fbb55a3ee5851058907e40c0`

- `exp/runs/solar-20261218/opal/M2/0/solar.mesa` — SHA-256 `bc15a01de36d9cf4d23ab1870b6732262cc2e421cc8af2dc8effcfbaddc0ab70`

- `exp/runs/solar-20261218/opal/M2/0/solar.mod` — SHA-256 `7a10799d508efef960b4b5584bc95961d71d6e9640dcf67a6e14d49cdbb9a1aa`

- `exp/runs/solar-20261218/opal/M2/0/solar.profile` — SHA-256 `6d8aabaf02606d42a89bfdf1e63fbe2441eda9510df8fc8e86e1c96ea1dd5d83`

- `exp/runs/solar-20261218/opal/M2/0/LOGS/history.data` — SHA-256 `4b0f6ff67d49d076d772d9b2f369eb2b13c71b6e2dda35f79bb23afc2208f909`

## AST-20261218T113353-5ec280 — tempo M2 · calibração 0

**Registo:** 2026-12-18T11:33:53+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Separar os efeitos da resolução, das opacidades e do reajuste solar.

**Método e parâmetros:** Broyden, uma thread, idade 4,57 Gyr, alvos 1, 1, 0.0181, módulo do logaritmo inferior a 0,00015. Sem dados sísmicos no ajuste.

**Resultado e limitações:** Resíduos logarítmicos L, R, Z/X [1.1361420336389593e-05, -1.1526123207288306e-05, -0.00015055012332008272].

**Impacto no artigo:** Apenas soluções dentro das três tolerâncias entram no contraste recalibrado. Os ensaios OPAL iniciais medem o efeito a parâmetros fixos.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/calibrate.py` — SHA-256 `607db9d12fd6d4f314ccd8ff61e035a8f48356fb4643c11bc64a31921533fc4b`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/engine/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `exp/runs/verificacao-20261217/tempo/M2/inlist` — SHA-256 `14688b7b39edaeb3440e6f5034f1d6f3775b54bfb83d8bbf44eaf4523fbfebea`

- `exp/runs/verificacao-20261217/tempo/M2/LOGS/history.data` — SHA-256 `5bae7b0fa8e885884a2c7cc12b920919cca7e2884d0ca47c61036d8faf6f95fe`

- `exp/runs/solar-20261218/tempo/M2/0/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/solar-20261218/tempo/M2/0/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/solar-20261218/tempo/M2/0/inlist` — SHA-256 `5dd8c1bb0053902095e270cab65617a89acacc2f47ff7e508b787a009ff76820`

- `exp/runs/solar-20261218/tempo/M2/0/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/solar-20261218/tempo/M2/0/result.json` — SHA-256 `07b5985d314d780dd99221709e3dc2a52902b6d90578d5a41609c21240ea3e05`

- `exp/runs/solar-20261218/tempo/M2/0/run.log` — SHA-256 `0c160d172ce1461224fad9c14cb4fc18773217d7db4d4f09a1e4e084ae8a883c`

- `exp/runs/solar-20261218/tempo/M2/0/solar.mesa` — SHA-256 `9010253cd0a2586adc7a2a58aa71c09fe4eaef70337c77cf1f5ec6f0c85c34a0`

- `exp/runs/solar-20261218/tempo/M2/0/solar.mod` — SHA-256 `59beac9b713e59eeece56ffbaa0a2af4464032953c2fca43ea061c13cab45f9c`

- `exp/runs/solar-20261218/tempo/M2/0/solar.profile` — SHA-256 `abb0b234960a1f4bb406a0191a877c2feb70b93de5f669e214833053b6cd2ee1`

- `exp/runs/solar-20261218/tempo/M2/0/LOGS/history.data` — SHA-256 `e4b56bd0123d9d909e2a2a372d93320c064043d00c593e20c2f7d63a326035fd`

## AST-20261218T113445-28a211 — tempo M1 · calibração 0

**Registo:** 2026-12-18T11:34:45+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Separar os efeitos da resolução, das opacidades e do reajuste solar.

**Método e parâmetros:** Broyden, uma thread, idade 4,57 Gyr, alvos 1, 1, 0.0231, módulo do logaritmo inferior a 0,00015. Sem dados sísmicos no ajuste.

**Resultado e limitações:** Resíduos logarítmicos L, R, Z/X [1.1862530921177997e-05, 1.314684457904616e-05, -3.3578747077656976e-05]. GYRE com 74 modos.

**Impacto no artigo:** Apenas soluções dentro das três tolerâncias entram no contraste recalibrado. Os ensaios OPAL iniciais medem o efeito a parâmetros fixos.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/calibrate.py` — SHA-256 `607db9d12fd6d4f314ccd8ff61e035a8f48356fb4643c11bc64a31921533fc4b`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/engine/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `exp/runs/verificacao-20261217/tempo/M1/inlist` — SHA-256 `94a777257a61a52769ee247cc9709f3f2ad83cc52ec5bfbc2e62ca93a27faefd`

- `exp/runs/verificacao-20261217/tempo/M1/LOGS/history.data` — SHA-256 `a6d310cc84abedc733c65b5f6cdeb8d88dbcfaf385c6c512e80101f0e7f3ad5a`

- `exp/runs/solar-20261218/tempo/M1/0/freqs_summary.txt` — SHA-256 `2fc3c21efa4bd01dd133988aca60f1e36d559979376e74101ff6d703cbc8f9ac`

- `exp/runs/solar-20261218/tempo/M1/0/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/solar-20261218/tempo/M1/0/gyre.log` — SHA-256 `37b9af98e27d35cef9675fa4b334da7b74658cf2c956d56d3c28941fe8c9843e`

- `exp/runs/solar-20261218/tempo/M1/0/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/solar-20261218/tempo/M1/0/inlist` — SHA-256 `1e554f11b7f1e8a45ba953de6f0765f44b5cc5340fbdf6c329f8c7774cc3572c`

- `exp/runs/solar-20261218/tempo/M1/0/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/solar-20261218/tempo/M1/0/result.json` — SHA-256 `32285144a9e595e11a897e13d2cf591f74ea9f7bebb941c943b08ef6b9bf4f96`

- `exp/runs/solar-20261218/tempo/M1/0/run.log` — SHA-256 `56396354f473176e4acd6d085b980f45e29279d8b26c663b72ca339615a762a3`

- `exp/runs/solar-20261218/tempo/M1/0/solar.mesa` — SHA-256 `0bd870c1fbd5f7a4f6976cd1a85b166c5b16eeff07b2aa6750d1b89519569c3c`

- `exp/runs/solar-20261218/tempo/M1/0/solar.mod` — SHA-256 `f892bd1afa714bd8a78b3d98cd82eaa7241b47a1f9c81c4ffdf45c9772c3b4e0`

- `exp/runs/solar-20261218/tempo/M1/0/solar.profile` — SHA-256 `f0a656e74158f68bff629f6cec550c64f4c44cc5caf8f6c9abfc55a4c6ec62c3`

- `exp/runs/solar-20261218/tempo/M1/0/LOGS/history.data` — SHA-256 `3860dbdf894e8befdbe59b7d26077e971b7fb7606fa4427481428cde1eb35368`

## AST-20261218T113906-60ba06 — malha M1 · calibração 0

**Registo:** 2026-12-18T11:39:06+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Separar os efeitos da resolução, das opacidades e do reajuste solar.

**Método e parâmetros:** Broyden, uma thread, idade 4,57 Gyr, alvos 1, 1, 0.0231, módulo do logaritmo inferior a 0,00015. Sem dados sísmicos no ajuste.

**Resultado e limitações:** Resíduos logarítmicos L, R, Z/X [-4.207079632938045e-06, 7.467422865263745e-07, -5.853300295562285e-05]. GYRE com 74 modos.

**Impacto no artigo:** Apenas soluções dentro das três tolerâncias entram no contraste recalibrado. Os ensaios OPAL iniciais medem o efeito a parâmetros fixos.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/calibrate.py` — SHA-256 `607db9d12fd6d4f314ccd8ff61e035a8f48356fb4643c11bc64a31921533fc4b`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/engine/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `exp/runs/verificacao-20261217/malha/M1/inlist` — SHA-256 `717d74abeb2706b35f12c557c7908bde90dfa4518979874271b3879eedcccdbf`

- `exp/runs/verificacao-20261217/malha/M1/LOGS/history.data` — SHA-256 `7ab85c91255ad67f8fbe0ae169bfd218148e1953adc6919f78e4fde1e98f797b`

- `exp/runs/solar-20261218/malha/M1/0/freqs_summary.txt` — SHA-256 `14a9db4f97eab009624f7f0c1a16d8ff350e090f7a04e949b9073204550a5db7`

- `exp/runs/solar-20261218/malha/M1/0/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/solar-20261218/malha/M1/0/gyre.log` — SHA-256 `39c6c599df31bf0478f53c92adadd7fad4f780ff632c6542ca266eb12f118ed5`

- `exp/runs/solar-20261218/malha/M1/0/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/solar-20261218/malha/M1/0/inlist` — SHA-256 `12736765ced8f28a2d2d9735313751aaf3da05a96c8f70bdd8014a90fbc278c2`

- `exp/runs/solar-20261218/malha/M1/0/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/solar-20261218/malha/M1/0/result.json` — SHA-256 `61bbb17868d3fcb4c9dae1c3dec7f57f5c95da4393964076ea5cdcca7d776a5e`

- `exp/runs/solar-20261218/malha/M1/0/run.log` — SHA-256 `8012b1cf84f82f1820d9a8101baf693ca6a82d96f329b41112e3f352f9c0b917`

- `exp/runs/solar-20261218/malha/M1/0/solar.mesa` — SHA-256 `63c8afa3620ec86317d94242efa06e745f25d0d560dfb5deba523010b98d4299`

- `exp/runs/solar-20261218/malha/M1/0/solar.mod` — SHA-256 `2bddf2bd670afaa5049c8c9b9c5077aa785e2755755dfb628c0228297dab14d0`

- `exp/runs/solar-20261218/malha/M1/0/solar.profile` — SHA-256 `d0edf2cbc3d5c48ecd2529b0876541c0ed34c31c4440b549dcade5fbcfb0d609`

- `exp/runs/solar-20261218/malha/M1/0/LOGS/history.data` — SHA-256 `e75623b5f57ef230ca21816d8ded5a5fa78c9519657551dfdb11991c884e01e3`

## AST-20261218T113938-0a36bf — malha M2 · calibração 0

**Registo:** 2026-12-18T11:39:38+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Separar os efeitos da resolução, das opacidades e do reajuste solar.

**Método e parâmetros:** Broyden, uma thread, idade 4,57 Gyr, alvos 1, 1, 0.0181, módulo do logaritmo inferior a 0,00015. Sem dados sísmicos no ajuste.

**Resultado e limitações:** Resíduos logarítmicos L, R, Z/X [-6.340881181994218e-05, -2.80144339558705e-05, 4.019339082387231e-05]. GYRE com 74 modos.

**Impacto no artigo:** Apenas soluções dentro das três tolerâncias entram no contraste recalibrado. Os ensaios OPAL iniciais medem o efeito a parâmetros fixos.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/calibrate.py` — SHA-256 `607db9d12fd6d4f314ccd8ff61e035a8f48356fb4643c11bc64a31921533fc4b`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/engine/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `exp/runs/verificacao-20261217/malha/M2/inlist` — SHA-256 `c1e3884e81305dd558cf2c75043bee2054fbf30436cdeee66e6e4abdac7f68e2`

- `exp/runs/verificacao-20261217/malha/M2/LOGS/history.data` — SHA-256 `18eded3c7247d09dc3caa27744ac43bf30284b661a1050f4a887db8674bbf855`

- `exp/runs/solar-20261218/malha/M2/0/freqs_summary.txt` — SHA-256 `9c81c32fd388f2310bc0b9d6b2174ecaad1008ec2411db31ae21089485a82f19`

- `exp/runs/solar-20261218/malha/M2/0/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/solar-20261218/malha/M2/0/gyre.log` — SHA-256 `f3816a911dd54de6ca7bf2d0bcd1938877fd610a5eaf7b189364b19a6ede92fe`

- `exp/runs/solar-20261218/malha/M2/0/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/solar-20261218/malha/M2/0/inlist` — SHA-256 `fe934ce987686314c0965f46b678c6003bb151a884662ca0e60c82daf7bcd4be`

- `exp/runs/solar-20261218/malha/M2/0/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/solar-20261218/malha/M2/0/result.json` — SHA-256 `981e23bf9da3b293e0a2e5ffd840720ea5c5a5e3571261d032948408f0850dcf`

- `exp/runs/solar-20261218/malha/M2/0/run.log` — SHA-256 `cde0e451b3f71bf411e1330fa6f40ca471cb8848aef2bdbecfceaaea48c79308`

- `exp/runs/solar-20261218/malha/M2/0/solar.mesa` — SHA-256 `8a5b0d4aed523b702f73bfc2448e7243507d7c50465b630b77c9581328b2c778`

- `exp/runs/solar-20261218/malha/M2/0/solar.mod` — SHA-256 `e10a004627e09057f9663a21022f43461407db8d3c3329c6b0a1ede3554260f4`

- `exp/runs/solar-20261218/malha/M2/0/solar.profile` — SHA-256 `31d1b81296674103cc9f89be5a628e543ad0d10234663742834cd3e0fd07e252`

- `exp/runs/solar-20261218/malha/M2/0/LOGS/history.data` — SHA-256 `3b1ea77b59007c6639e24192214fae211be567750f4939789b81bd02f97c2816`

## AST-20261218T115212-71fb41 — opal M1 · calibração 1

**Registo:** 2026-12-18T11:52:12+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Separar os efeitos da resolução, das opacidades e do reajuste solar.

**Método e parâmetros:** Broyden, uma thread, idade 4,57 Gyr, alvos 1, 1, 0.0231, módulo do logaritmo inferior a 0,00015. Sem dados sísmicos no ajuste.

**Resultado e limitações:** Resíduos logarítmicos L, R, Z/X [-0.000155914945166198, -0.0002176759148551475, -7.046992933353622e-05].

**Impacto no artigo:** Apenas soluções dentro das três tolerâncias entram no contraste recalibrado. Os ensaios OPAL iniciais medem o efeito a parâmetros fixos.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/calibrate.py` — SHA-256 `607db9d12fd6d4f314ccd8ff61e035a8f48356fb4643c11bc64a31921533fc4b`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/engine/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `exp/runs/verificacao-20261217/base/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/runs/verificacao-20261217/base/M1/LOGS/history.data` — SHA-256 `0786693e0454ab3be60ee0345f6614b34285d63fe1bbb1ef792edd9d91ebe489`

- `exp/runs/solar-20261218/opal/M1/1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/solar-20261218/opal/M1/1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/solar-20261218/opal/M1/1/inlist` — SHA-256 `620e2b09149ec584e0a33ffae98672b3ffb884b6cab9a99dd7501a8c53aa30ad`

- `exp/runs/solar-20261218/opal/M1/1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/solar-20261218/opal/M1/1/result.json` — SHA-256 `66ccdc663e8cb87700c208fb067faa2c3b83aeccf535ac039afc86d853167624`

- `exp/runs/solar-20261218/opal/M1/1/run.log` — SHA-256 `b5eb8eea32c6da442cfe31ff98af000abaf38428ee2ed169959de8ea3e67b7b4`

- `exp/runs/solar-20261218/opal/M1/1/solar.mesa` — SHA-256 `a92f9b2ef51f698fe8ba2e737f63186b1740db011078bdd59928493af7fd20c5`

- `exp/runs/solar-20261218/opal/M1/1/solar.mod` — SHA-256 `5b947d44054e6867bd19b29470ca8feeaa874b130f2b7160519a1f45c29127f4`

- `exp/runs/solar-20261218/opal/M1/1/solar.profile` — SHA-256 `ee9df41f86de7be58b769d073092aac530ce8a7dd3942c40ca388962f4b0bec8`

- `exp/runs/solar-20261218/opal/M1/1/LOGS/history.data` — SHA-256 `b912e4fac7cd90756d16e8abad36a863282569fcf351c81f2d072947cfae30fd`

## AST-20261218T115258-a8ba47 — opal M2 · calibração 1

**Registo:** 2026-12-18T11:52:58+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Separar os efeitos da resolução, das opacidades e do reajuste solar.

**Método e parâmetros:** Broyden, uma thread, idade 4,57 Gyr, alvos 1, 1, 0.0181, módulo do logaritmo inferior a 0,00015. Sem dados sísmicos no ajuste.

**Resultado e limitações:** Resíduos logarítmicos L, R, Z/X [2.671812826482905e-05, -2.959106740738244e-05, -2.878045315724153e-05]. GYRE com 74 modos.

**Impacto no artigo:** Apenas soluções dentro das três tolerâncias entram no contraste recalibrado. Os ensaios OPAL iniciais medem o efeito a parâmetros fixos.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/calibrate.py` — SHA-256 `607db9d12fd6d4f314ccd8ff61e035a8f48356fb4643c11bc64a31921533fc4b`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/engine/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `exp/runs/verificacao-20261217/base/M2/inlist` — SHA-256 `6158954b681664277095ee3880db3ca659582c19cd02e66c12585ffc4a5d7ed0`

- `exp/runs/verificacao-20261217/base/M2/LOGS/history.data` — SHA-256 `a1771f2dbd9a66f74252c44a05bed0cdb3144e63d729b3b114ae72fc09a2b8de`

- `exp/runs/solar-20261218/opal/M2/1/freqs_summary.txt` — SHA-256 `392b4fc39af356568ec1424e6fba518a9e63724b279caec23af4165d6eb38dfa`

- `exp/runs/solar-20261218/opal/M2/1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/solar-20261218/opal/M2/1/gyre.log` — SHA-256 `028b6e394288d10c7d3b0cf8d238b4166d9b9e06bfff0a54ee5a5dbdf8eda224`

- `exp/runs/solar-20261218/opal/M2/1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/solar-20261218/opal/M2/1/inlist` — SHA-256 `848bbd4720347f3e9ab7d1be06b332b4a9008495324ae9c32bbba16e56f86a8a`

- `exp/runs/solar-20261218/opal/M2/1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/solar-20261218/opal/M2/1/result.json` — SHA-256 `ad87fa5f4de63b4f7ae6b961194484b387672b58c22b16803f377b43104f77fe`

- `exp/runs/solar-20261218/opal/M2/1/run.log` — SHA-256 `5605be8db9e1860befbca570bd388589eea3258ff5982e8668d3098819d25c2c`

- `exp/runs/solar-20261218/opal/M2/1/solar.mesa` — SHA-256 `dc35ba7811a0b6413d6357e2f6610e4b387a7f506f28f7887d342c03d7280ea1`

- `exp/runs/solar-20261218/opal/M2/1/solar.mod` — SHA-256 `3ab4779c7f10c0720264d1987a2212615246f0d77371013fcb1208b47cfd11c4`

- `exp/runs/solar-20261218/opal/M2/1/solar.profile` — SHA-256 `513311ce81d40f13b1364a4e23804e67e74d08b8389fc7b0102c63ffae54d985`

- `exp/runs/solar-20261218/opal/M2/1/LOGS/history.data` — SHA-256 `8f9dd635c7a385ca19fe3cc58caddc8ab93a0e722b316490c44a69c12e70bd98`

## AST-20261218T115548-eda5e3 — tempo M2 · calibração 1

**Registo:** 2026-12-18T11:55:48+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Separar os efeitos da resolução, das opacidades e do reajuste solar.

**Método e parâmetros:** Broyden, uma thread, idade 4,57 Gyr, alvos 1, 1, 0.0181, módulo do logaritmo inferior a 0,00015. Sem dados sísmicos no ajuste.

**Resultado e limitações:** Resíduos logarítmicos L, R, Z/X [-2.9619017475800266e-06, -7.136360438825966e-06, -5.785174936453866e-05]. GYRE com 74 modos.

**Impacto no artigo:** Apenas soluções dentro das três tolerâncias entram no contraste recalibrado. Os ensaios OPAL iniciais medem o efeito a parâmetros fixos.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/calibrate.py` — SHA-256 `607db9d12fd6d4f314ccd8ff61e035a8f48356fb4643c11bc64a31921533fc4b`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/engine/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `exp/runs/verificacao-20261217/tempo/M2/inlist` — SHA-256 `14688b7b39edaeb3440e6f5034f1d6f3775b54bfb83d8bbf44eaf4523fbfebea`

- `exp/runs/verificacao-20261217/tempo/M2/LOGS/history.data` — SHA-256 `5bae7b0fa8e885884a2c7cc12b920919cca7e2884d0ca47c61036d8faf6f95fe`

- `exp/runs/solar-20261218/tempo/M2/1/freqs_summary.txt` — SHA-256 `2a30a4dfa6afff9651493a3b39b5f0d291864a8d0a3a0431f7bbbfb9664e70a3`

- `exp/runs/solar-20261218/tempo/M2/1/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/solar-20261218/tempo/M2/1/gyre.log` — SHA-256 `c990090254cdf84d349706b89cbbc2aef2849fa99a1068c3c9409d3d300bac94`

- `exp/runs/solar-20261218/tempo/M2/1/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/solar-20261218/tempo/M2/1/inlist` — SHA-256 `eb817d5e8ed4142568a995ef732e3e29a764cdae8f9c93421752357a56c8c865`

- `exp/runs/solar-20261218/tempo/M2/1/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/solar-20261218/tempo/M2/1/result.json` — SHA-256 `e387d10835e0e1e70d8db8cee7c14580d44b93f9d265c5a4e2500bf5c157ec80`

- `exp/runs/solar-20261218/tempo/M2/1/run.log` — SHA-256 `c2ce8b42e0000e34c453efca181e3c04f5236402522258333c977bf5fbe8f491`

- `exp/runs/solar-20261218/tempo/M2/1/solar.mesa` — SHA-256 `e38dc5549feaff375638292c49cf708a47a63e41a6607b0bb76a9d6f3d68006f`

- `exp/runs/solar-20261218/tempo/M2/1/solar.mod` — SHA-256 `785debba26dafaf12df30770ed9ed0d382c6d0df64cda8fa3aa6cab7a73bb664`

- `exp/runs/solar-20261218/tempo/M2/1/solar.profile` — SHA-256 `8e1919e422f1ae7a2f0c119497948bffbd7715d1f13bd5291ef96652b7938c81`

- `exp/runs/solar-20261218/tempo/M2/1/LOGS/history.data` — SHA-256 `3ee0c49eed69e0a1b0116b6b8fcf0d508738c7955cce826ed2caf37032ea6840`

## AST-20261218T120236-98b686 — Opacidades OPAL, atividade e razões de separações

**Registo:** 2026-12-18T12:02:36+00:00 · **Tipo:** bibliography · **Estado:** completed

**Motivo:** Identificar as fontes das comparações novas.

**Método e parâmetros:** Acrescentar Iglesias e Rogers (1996), Bétrisey et al. (2025) e o arquivo F10.7 de Natural Resources Canada ao catálogo e ao índice.

**Resultado e limitações:** 56 referências. A comparação de ciclos de Bétrisey et al. contextualiza as razões calculadas e não é uma medição nossa.

**Impacto no artigo:** Secções 8 a 10 e referências da secção 12. Três fontes adicionais com acesso em linha.

**Ficheiros no momento do registo:**

- `exp/runs/solar-20261218/previous/referencias.bib` — SHA-256 `a9d0e6d68ab6608bca227d0add9a02347a88e8a4f0dc97f59706a910d73c8016`

- `exp/runs/solar-20261218/previous/sun-readme.md` — SHA-256 `f654a9030d38204635cb23249fa716317b754003ed054544a7bb0b57ec3b10d5`

- `meta/baseres/sun/README.md` — SHA-256 `05a4713d7a71a56c3a80e98e772cf33783f015068d473db609c706f9e12c1923`

- `meta/baseres/sun/referencias.bib` — SHA-256 `b4f40a5ac06afd8a1fb0fafdd0d76c772f9c5707bc7390e40864c3b0c8baa101`

- `exp/runs/solar-20261218/draft/references.bib.add` — SHA-256 `df77c70ed7a4780b61af8b743f0a1af64797e1bbeccd72b6ee98fe9bcc882a96`

- `exp/runs/solar-20261218/draft/conclusao.tex` — SHA-256 `fc7e19141c3c7f022c1610ac9ac9bb0af7faff93c4975ce37606e0fb712036a5`

## AST-20261218T120406-645c92 — Validação dos modos comuns e do erro de previsão

**Registo:** 2026-12-18T12:04:06+00:00 · **Tipo:** method · **Estado:** completed

**Motivo:** Verificar os mesmos índices físicos sem confundir a fronteira de pesquisa com perda de modos.

**Método e parâmetros:** Comparar pares de ordem e grau, validar a banda de 1550 a 4100 microHz e preparar novo ajuste explícito com um modo de fora.

**Resultado e limitações:** O controlo M1 OPAL a parâmetros fixos contém ainda o radial n=10 a 1559,313 microHz. A verificação requer o conjunto de referência e identifica esse modo adicional fora dos testes.

**Impacto no artigo:** O número de modos na banda varia com a estrutura. Mantêm-se idênticos os modos selecionados na tabela 11.

**Ficheiros no momento do registo:**

- `exp/runs/solar-20261218/previous/verify.py` — SHA-256 `33c83fb94c232167325af95430d8943e9e73b1039068e8daafe81ecc6a8ffa44`

- `exp/analysis/solar/verify.py` — SHA-256 `9979ff1c655019afb933be579348c4a6827b633e20bf02832fb65d82c8bb7bc3`

- `exp/runs/verificacao-20261217/base/M1/freqs_summary.txt` — SHA-256 `801520a319e0931499d1fc04a4051ee6e9e70ba49b3f5c65291f9e9c0b0d5597`

- `exp/runs/solar-20261218/opal/M1/0/freqs_summary.txt` — SHA-256 `9f93ea3e82667cd4dea0be104601291502a6283abc46645a27f76cca3da23b1e`

- `exp/runs/solar-20261218/opal/M1/0/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

## AST-20261218T120722-b4def0 — opal M1 · calibração 2

**Registo:** 2026-12-18T12:07:22+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Separar os efeitos da resolução, das opacidades e do reajuste solar.

**Método e parâmetros:** Broyden, uma thread, idade 4,57 Gyr, alvos 1, 1, 0.0231, módulo do logaritmo inferior a 0,00015. Sem dados sísmicos no ajuste.

**Resultado e limitações:** Resíduos logarítmicos L, R, Z/X [8.74070478999403e-06, 3.273791679247657e-05, 0.00021086578156321185].

**Impacto no artigo:** Apenas soluções dentro das três tolerâncias entram no contraste recalibrado. Os ensaios OPAL iniciais medem o efeito a parâmetros fixos.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/calibrate.py` — SHA-256 `607db9d12fd6d4f314ccd8ff61e035a8f48356fb4643c11bc64a31921533fc4b`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/engine/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `exp/runs/verificacao-20261217/base/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/runs/verificacao-20261217/base/M1/LOGS/history.data` — SHA-256 `0786693e0454ab3be60ee0345f6614b34285d63fe1bbb1ef792edd9d91ebe489`

- `exp/runs/solar-20261218/opal/M1/2/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/solar-20261218/opal/M1/2/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/solar-20261218/opal/M1/2/inlist` — SHA-256 `915b1bfcb39e0ad19f0863b369aed9be7883f5a72185847f8f6d2087cf2e9b61`

- `exp/runs/solar-20261218/opal/M1/2/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/solar-20261218/opal/M1/2/result.json` — SHA-256 `fc6b95fd0c22180c035c586afd6a1a12c146e1b3eb7ca8553344ed4ab5321f7e`

- `exp/runs/solar-20261218/opal/M1/2/run.log` — SHA-256 `13c0fad2afd20fc13654c8f99bb8ee5afe7a11e0d13c362282821e898aac4249`

- `exp/runs/solar-20261218/opal/M1/2/solar.mesa` — SHA-256 `fbfe2bf299a3f0f515a892e2cf919d0bf5c95866f8a802fed87f97f2a2a90830`

- `exp/runs/solar-20261218/opal/M1/2/solar.mod` — SHA-256 `1ad5958a6e150e42fe9ddcfbc81973fc8e5f40457cb6329935d3796cc49cc062`

- `exp/runs/solar-20261218/opal/M1/2/solar.profile` — SHA-256 `9b1d49501c203343514e0c3fdbb53370802337b45d8cfda973fbca553f57804e`

- `exp/runs/solar-20261218/opal/M1/2/LOGS/history.data` — SHA-256 `a38b02fb63cdc258e29fc981295941bc1c52eab94179069b998122debab29c6c`

## AST-20261218T134703-fcfd08 — Interrupção da quarta evolução OPAL de M1

**Registo:** 2026-12-18T13:47:03+00:00 · **Tipo:** execution · **Estado:** failed

**Motivo:** Restabelecer a última calibração após perda de ligação ao executor.

**Método e parâmetros:** Verificação do registo e dos ficheiros de saída. A primeira tentativa parou no passo 240 da preparação do modelo pré-sequência principal.

**Resultado e limitações:** Faltam história final e espectro. Conservar a tentativa original, sem usar o seu resultado na comparação.

**Impacto no artigo:** Uma interrupção técnica não conta como um ensaio físico nem justifica relaxar tolerâncias.

**Ficheiros no momento do registo:**

- `exp/runs/solar-20261218/opal/M1/3/inlist` — SHA-256 `e0960946397aa30c549ee4171bbb5f5d218707ed9a83e773753b1e8fd4bdda49`

- `exp/runs/solar-20261218/opal/M1/3/run.log` — SHA-256 `5c6713bb773433c83acd7410149508ed7b50626ffd1c2186246f951b9b6e1f2f`

- `exp/runs/solar-20261218/campaign.log` — SHA-256 `2116f0a561dafb3e46d475c3049f3b0029d0e0acc9edb75466c36deec3b84cc1`

- `exp/runs/solar-20261218/previous/calibrate.py` — SHA-256 `607db9d12fd6d4f314ccd8ff61e035a8f48356fb4643c11bc64a31921533fc4b`

## AST-20261218T134703-ff3ec6 — Retoma isolada da calibração por reprodução dos resíduos anteriores

**Registo:** 2026-12-18T13:47:03+00:00 · **Tipo:** software · **Estado:** completed

**Motivo:** Evitar repetir as evoluções válidas e preservar a tentativa interrompida.

**Método e parâmetros:** Opção --resume. Conferir os parâmetros e recalcular os resíduos das três evoluções anteriores a partir dos históricos. Reproduzir a sequência de Broyden até obter o mesmo inlist byte a byte e usar um novo diretório.

**Resultado e limitações:** A tentativa 3 de M1 com OPAL foi iniciada na pasta recovery. Uma thread e limite logarítmico de 0,00015.

**Impacto no artigo:** Mantêm-se as condições iniciais, o critério e o limite de iterações da secção 10.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/calibrate.py` — SHA-256 `1c3ccabf347afa6a40fbd684948f4333bac0c8c13f8e48dd751612a99afbdd07`

- `exp/runs/solar-20261218/opal/M1/0/result.json` — SHA-256 `8785971544a34fc2623d254e688aa683d9e048476de5fd9d5432d0ea613d57bf`

- `exp/runs/solar-20261218/opal/M1/0/LOGS/history.data` — SHA-256 `fb10199d2186197b47356d6ef8e4fed5fe8e53398095ddfe47c6eecb6e170b75`

- `exp/runs/solar-20261218/opal/M1/1/result.json` — SHA-256 `66ccdc663e8cb87700c208fb067faa2c3b83aeccf535ac039afc86d853167624`

- `exp/runs/solar-20261218/opal/M1/1/LOGS/history.data` — SHA-256 `b912e4fac7cd90756d16e8abad36a863282569fcf351c81f2d072947cfae30fd`

- `exp/runs/solar-20261218/opal/M1/2/result.json` — SHA-256 `fc6b95fd0c22180c035c586afd6a1a12c146e1b3eb7ca8553344ed4ab5321f7e`

- `exp/runs/solar-20261218/opal/M1/2/LOGS/history.data` — SHA-256 `a38b02fb63cdc258e29fc981295941bc1c52eab94179069b998122debab29c6c`

- `exp/runs/solar-20261218/opal/M1/3/inlist` — SHA-256 `e0960946397aa30c549ee4171bbb5f5d218707ed9a83e773753b1e8fd4bdda49`

- `exp/runs/solar-20261218/recovery/opal/M1/3/inlist` — SHA-256 `e0960946397aa30c549ee4171bbb5f5d218707ed9a83e773753b1e8fd4bdda49`

## AST-20261218T140252-da7471 — opal M1 · calibração 3

**Registo:** 2026-12-18T14:02:52+00:00 · **Tipo:** execution · **Estado:** completed

**Motivo:** Separar os efeitos da resolução, das opacidades e do reajuste solar.

**Método e parâmetros:** Broyden, uma thread, idade 4,57 Gyr, alvos 1, 1, 0.0231, módulo do logaritmo inferior a 0,00015. Sem dados sísmicos no ajuste.

**Resultado e limitações:** Resíduos logarítmicos L, R, Z/X [9.636860818837231e-06, 7.879896524431228e-06, 9.140596726055444e-06]. GYRE com 74 modos.

**Impacto no artigo:** Apenas soluções dentro das três tolerâncias entram no contraste recalibrado. Os ensaios OPAL iniciais medem o efeito a parâmetros fixos.

**Ficheiros no momento do registo:**

- `exp/analysis/solar/calibrate.py` — SHA-256 `1c3ccabf347afa6a40fbd684948f4333bac0c8c13f8e48dd751612a99afbdd07`

- `exp/runs/verificacao-20261217/base/structure/star` — SHA-256 `582b0caabdc5d50b2edc5f5b1b795ad903cfbf4c87789b7ac43927cad2587e70`

- `exp/.local/mesa-24.08.1/gyre/gyre/bin/gyre` — SHA-256 `57f20660a9bec513fac776553138556b2968fe499d9a82894ab732aff7323d46`

- `exp/engine/D_jacobian.json` — SHA-256 `8118cf459929df759880e7fc079a607ac0e1895ba9d4088a802dfde440a9562d`

- `exp/runs/verificacao-20261217/base/M1/inlist` — SHA-256 `992ec984ce78e7e32a7ca84120d728dd44f6e11ab7d8bf22706efa603f7207ad`

- `exp/runs/verificacao-20261217/base/M1/LOGS/history.data` — SHA-256 `0786693e0454ab3be60ee0345f6614b34285d63fe1bbb1ef792edd9d91ebe489`

- `exp/runs/solar-20261218/recovery/opal/M1/3/freqs_summary.txt` — SHA-256 `26e247b98b9576efb30c91a6cc5a0cc373dcf649e2e1e7c0c9ea7a9cd8695d52`

- `exp/runs/solar-20261218/recovery/opal/M1/3/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/solar-20261218/recovery/opal/M1/3/gyre.log` — SHA-256 `bf39cbf61ed2ee09bba5d8fda637195d2595a46e198172a47c6a0007c7f5f54e`

- `exp/runs/solar-20261218/recovery/opal/M1/3/history_columns.list` — SHA-256 `3e81395644574d914598bf51085787c124fbb30f777db5bc5abf9710f5010b23`

- `exp/runs/solar-20261218/recovery/opal/M1/3/inlist` — SHA-256 `e0960946397aa30c549ee4171bbb5f5d218707ed9a83e773753b1e8fd4bdda49`

- `exp/runs/solar-20261218/recovery/opal/M1/3/profile_columns.list` — SHA-256 `22c4157bfe983357ef9c3bd2b24b07189efcbde471779648e1cd215b29ee0287`

- `exp/runs/solar-20261218/recovery/opal/M1/3/result.json` — SHA-256 `fa69f5b867c4b53d04bc684d8efa5f0e5b9947cb03c68fc780d3057f3b65542d`

- `exp/runs/solar-20261218/recovery/opal/M1/3/run.log` — SHA-256 `8aa81f81ce1648c724a3d65e82e5517a42a34f63c8c1265f837ca48e2e34c6ef`

- `exp/runs/solar-20261218/recovery/opal/M1/3/solar.mesa` — SHA-256 `548a8a334a1942e0682e10f56cac6aac10b3806f9602e6d4db75e935069e60c7`

- `exp/runs/solar-20261218/recovery/opal/M1/3/solar.mod` — SHA-256 `c557366317f350e05a065aa698e0c194609466707a5ff609e5cba369cb8087c7`

- `exp/runs/solar-20261218/recovery/opal/M1/3/solar.profile` — SHA-256 `2e751876b72d8c125982d07b937351c3a81a304cfba766e60b1e6c354bc7fc8b`

- `exp/runs/solar-20261218/recovery/opal/M1/3/LOGS/history.data` — SHA-256 `c9e9abf308d74a19ccacf8d118ec4ff0a084a834ddab04e1557cf51f5fec818c`

## AST-20261218T140340-f2a880 — M1 OPAL e comparação final das 14 estruturas

**Registo:** 2026-12-18T14:03:40+00:00 · **Tipo:** analysis · **Estado:** completed

**Motivo:** Fechar o último par com os mesmos alvos, identificar a sensibilidade a opacidades e verificar o efeito de recalibrar.

**Método e parâmetros:** Retoma isolada, ensaio interrompido guardado em previous. Integração da quarta evolução OPAL de M1 no diretório da campanha. 504 ajustes e validação por reajuste explícito de 1008 previsões em Sol calmo. As 14 estruturas partilham 74 modos.

**Resultado e limitações:** M1 OPAL atingiu 4,57 Gyr e um resíduo logarítmico máximo de 9,64e-6. Em M1 e M2 com OPAL o erro do som foi 0,268% e 0,529%. RMS de 2,305 e 1,968 microHz antes da correção, 0,259 e 0,640 depois. Os 84 ajustes de Sol calmo foram verificados até 1e-9 microHz.

**Impacto no artigo:** A aparente preferência por M2 após correção a parâmetros fixos inverte-se quando os alvos são recuperados. Uma tabela por mistura e um refinamento por dimensão apenas permitem uma comparação relativa.

**Ficheiros no momento do registo:**

- `exp/runs/solar-20261218/campaign.log` — SHA-256 `2116f0a561dafb3e46d475c3049f3b0029d0e0acc9edb75466c36deec3b84cc1`

- `exp/runs/solar-20261218/recovery/campaign.log` — SHA-256 `a3b329c2f19b92589a60b425c73f984c87bd6180211c2d20c0e56ca766496653`

- `exp/runs/solar-20261218/previous/interrupted-M1-opal-3/run.log` — SHA-256 `5c6713bb773433c83acd7410149508ed7b50626ffd1c2186246f951b9b6e1f2f`

- `exp/runs/solar-20261218/pares.tex` — SHA-256 `0d50b4524cf060e7b79b08267f38c702a4641ec11e7c7ef9830b626b419fc0c6`

- `exp/analysis/solar/calibrate.py` — SHA-256 `1c3ccabf347afa6a40fbd684948f4333bac0c8c13f8e48dd751612a99afbdd07`

- `exp/analysis/solar/analyse.py` — SHA-256 `2a9fc4c324a9d0b352cee88de15f5738e33e8f3e0a90450d10064a13ff576892`

- `exp/analysis/solar/contrast.py` — SHA-256 `9f84689199a086813c143561d6590d649881ebe96ecef441fe985ef9982bd758`

- `exp/analysis/solar/table.py` — SHA-256 `79dd34b6a4f08d92414ef14fa075a0ae31b64c045e7742acf983f8afdf251b90`

- `exp/analysis/solar/verify.py` — SHA-256 `9979ff1c655019afb933be579348c4a6827b633e20bf02832fb65d82c8bb7bc3`

- `exp/runs/solar-20261218/opal/M1/3/inlist` — SHA-256 `e0960946397aa30c549ee4171bbb5f5d218707ed9a83e773753b1e8fd4bdda49`

- `exp/runs/solar-20261218/opal/M1/3/run.log` — SHA-256 `8aa81f81ce1648c724a3d65e82e5517a42a34f63c8c1265f837ca48e2e34c6ef`

- `exp/runs/solar-20261218/opal/M1/3/LOGS/history.data` — SHA-256 `c9e9abf308d74a19ccacf8d118ec4ff0a084a834ddab04e1557cf51f5fec818c`

- `exp/runs/solar-20261218/opal/M1/3/solar.profile` — SHA-256 `2e751876b72d8c125982d07b937351c3a81a304cfba766e60b1e6c354bc7fc8b`

- `exp/runs/solar-20261218/opal/M1/3/solar.mesa` — SHA-256 `548a8a334a1942e0682e10f56cac6aac10b3806f9602e6d4db75e935069e60c7`

- `exp/runs/solar-20261218/opal/M1/3/gyre.in` — SHA-256 `439a47bd871dea060701d5e7ffe3fe264fe38bf2e6d760e2f954e212f006391e`

- `exp/runs/solar-20261218/opal/M1/3/gyre.log` — SHA-256 `bf39cbf61ed2ee09bba5d8fda637195d2595a46e198172a47c6a0007c7f5f54e`

- `exp/runs/solar-20261218/opal/M1/3/freqs_summary.txt` — SHA-256 `26e247b98b9576efb30c91a6cc5a0cc373dcf649e2e1e7c0c9ea7a9cd8695d52`

- `exp/runs/solar-20261218/opal/M1/3/result.json` — SHA-256 `fa69f5b867c4b53d04bc684d8efa5f0e5b9947cb03c68fc780d3057f3b65542d`

- `exp/runs/solar-20261218/malha/M1/accepted.txt` — SHA-256 `5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9`

- `exp/runs/solar-20261218/malha/M2/accepted.txt` — SHA-256 `5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9`

- `exp/runs/solar-20261218/opal/M1/accepted.txt` — SHA-256 `4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce`

- `exp/runs/solar-20261218/opal/M2/accepted.txt` — SHA-256 `6b86b273ff34fce19d6b804eff5a3f5747ada4eaa22f1d49c01e52ddb7875b4b`

- `exp/runs/solar-20261218/tempo/M1/accepted.txt` — SHA-256 `5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9`

- `exp/runs/solar-20261218/tempo/M2/accepted.txt` — SHA-256 `6b86b273ff34fce19d6b804eff5a3f5747ada4eaa22f1d49c01e52ddb7875b4b`

- `exp/runs/solar-20261218/results/changes.csv` — SHA-256 `f3b82cde77199757a498a775654defd7da5b6f9d161cb36adcac5a872b1d65d4`

- `exp/runs/solar-20261218/results/contrasts.csv` — SHA-256 `e2e6470299484147eba74e4926339230b9251362d40d7930c72f1de54d90c754`

- `exp/runs/solar-20261218/results/epoch_ratios.csv` — SHA-256 `4eab6aade108129ad06edfde4800bb38e2349ba200b51f94e2436ddf31fb2492`

- `exp/runs/solar-20261218/results/epochs.csv` — SHA-256 `4f5b2c542df1a6143ed6bc8453925eeef1ba3deadd80a42116f9564bd73e3ed4`

- `exp/runs/solar-20261218/results/fits.csv` — SHA-256 `7e0a96cac37309240c7caa56d1f813008ae915b26696c562fcba3a122de08ddc`

- `exp/runs/solar-20261218/results/models.csv` — SHA-256 `515cc8bb6926ea64704aed077def36d8fecea2fa75d9b5299fd8897305765476`

- `exp/runs/solar-20261218/results/modes.csv` — SHA-256 `21d5e80044298a0119ef2a30a3878ad451fab713d179a43d2c2b8666ab4ecde7`

- `exp/runs/solar-20261218/results/paired_mc.csv` — SHA-256 `427a3cbdee6fce8dc854884a2a701903a7e17cdb7af8e271f68ecc7926441f50`

- `exp/runs/solar-20261218/results/profiles.csv` — SHA-256 `291b5aea61a9816639ef455f04964351c119252b692ee0389b37e436279c4e4b`

- `exp/runs/solar-20261218/results/shifts.csv` — SHA-256 `8961de538c9ccd15ccf6baefe29b61c58ef835070abc4641a362df39edc21f18`

- `exp/runs/solar-20261218/results/spread.csv` — SHA-256 `ae2024feb4c50b3df349749f301f5877ad90da5568b6a0646fdbf5a9baa2e8a7`

## AST-20261218T140425-1fbc5f — Integração dos seis controlos calibrados no artigo

**Registo:** 2026-12-18T14:04:25+00:00 · **Tipo:** editorial · **Estado:** completed

**Motivo:** Explicar a preferência pelas misturas em função da recalibração e das correções.

**Método e parâmetros:** Revisão do resumo, secções 6 a 12, figura 7 e tabela 11 gerada dos CSV. Fontes, índice e pacote com históricos, perfis, frequências e hashes.

**Resultado e limitações:** Comparação completa dos dois modelos nas quatro configurações calibradas. A atividade foi interpolada e as duas janelas temporais têm pouco contraste. A estrutura original e o ensaio interrompido foram preservados.

**Impacto no artigo:** Distinção entre sensibilidade sistemática, variabilidade observacional e o efeito do raio a parâmetros fixos. A interpretação sobre rotação é separada da composição.

**Ficheiros no momento do registo:**

- `meta/README.md` — SHA-256 `bdaba1eeca4aad1373f691f51cbf4b7c2dd80db9ba3afb48ee02e194c375d803`

- `meta/report/alcance.tex` — SHA-256 `31708e002d40d0a7067002a5cd8fe229fcfbef811786f5dc382327d4bc7b1b36`

- `meta/report/analise.tex` — SHA-256 `011068104be7a0efa25513c936e0b330b11e286c48db5b47329f464f6dabd70f`

- `meta/report/atividade.tex` — SHA-256 `9f9d68f0aa988f6ac4d004d8f2899d1f7f4c49d84f3c126d6a852d011eff17e2`

- `meta/report/calibracao.tex` — SHA-256 `1973877ab0b0a917cf6a83fccf374104d92951e6519c35aa5d1a8a0843ab781a`

- `meta/report/conclusao.tex` — SHA-256 `fc7e19141c3c7f022c1610ac9ac9bb0af7faff93c4975ce37606e0fb712036a5`

- `meta/report/controlos.tex` — SHA-256 `97d10cecf2798974dfadadb7025682226eec47f0969610b3cd55aa159bb1d52d`

- `meta/report/interior.tex` — SHA-256 `b4f08d74fc7847bfabc1d34b4df21a7552addf606b1fb95955b05f4bb90281be`

- `meta/report/main.tex` — SHA-256 `bb56e78b51662554f8b663d36b62116313f99d39c863e50e64af1adf93dfb066`

- `meta/report/modos.tex` — SHA-256 `b3f63928c194d125590a092f7d9c677565fe1d1b06d5bf45f0a8a4c10ab47351`

- `meta/report/observacao.tex` — SHA-256 `a57300e4c83315f3dd9341831a4f305f7c1c00141e271cbc2c1d3837f13eed54`

- `meta/report/opacidade.tex` — SHA-256 `63e283dea15800bf0164796aeea0f5f4471a94c709fc03b3af573f1ca34dd558`

- `meta/report/pares.tex` — SHA-256 `0d50b4524cf060e7b79b08267f38c702a4641ec11e7c7ef9830b626b419fc0c6`

- `meta/report/resolucao.tex` — SHA-256 `fbe40dfd3f19416e0bf1b9f6cdf2c87fdeccedf157362d95e43c5d2788ddb095`

- `meta/report/rotacao.tex` — SHA-256 `91f2aa594412d9bee81fbb1efa7988759ee59972a6323948f8e4359dad7e2e9f`

- `meta/report/README.md` — SHA-256 `702f1e40277f7f18e87829ee666e1a02082201663d27fe720bd08850cf118e33`

- `meta/report/package_source.py` — SHA-256 `d9ec037ae62776b02457aa6eb65e2ac162804986af4e7d8eaa9ab0dcfd67629b`

- `meta/report/figuras/atividade.pdf` — SHA-256 `30d286a154e9657c78d0ab10328f030b406a547addbddc04a05bc86178ff8627`

- `exp/analysis/solar/README.md` — SHA-256 `8f70318debec2c671ce383b1005cc37d17856f24de88476f55d5dc7765dbe131`

- `exp/runs/solar-20261218/results/models.csv` — SHA-256 `515cc8bb6926ea64704aed077def36d8fecea2fa75d9b5299fd8897305765476`

- `exp/runs/solar-20261218/previous/report/main.pdf` — SHA-256 `9ba97c3e803d68a1501a7885cc6456bc5d4e187a3ed865d05300af116b6be5d3`

- `exp/runs/solar-20261218/previous/report/report-source.zip` — SHA-256 `4f131058b6addf822b96c7189f809bd88bb65d2bb2d65609654389b1fc52f45d`
