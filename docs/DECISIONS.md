# Diário de Decisões Estratégicas e Técnicas

## CHILLI BEANS | EXPANSÃO INTELIGENTE

Data de início: 08/12/2026

Este documento registra as decisões tomadas durante
o desenvolvimento do projeto, suas justificativas,
hipóteses e limitações.

O objetivo é garantir transparência, rastreabilidade
e compreensão das escolhas realizadas.

---

## DEC-001 — Direcionamento estratégico

Status: Aprovado

### Contexto

O projeto surgiu a partir do interesse pela oportunidade
de atuar na área de expansão da Chilli Beans.

### Decisão

Comparar a presença geográfica atual da marca com
potenciais espaços de oportunidade.

### Justificativa

Um mapa de unidades, isoladamente, descreve a presença
da marca, mas não determina o potencial de expansão.

A comparação com indicadores de mercado permitirá
investigar oportunidades com maior profundidade.

---

## DEC-002 — Visão consolidada da marca

Status: Aprovado

### Decisão

Considerar inicialmente todas as operações identificadas
da marca no Brasil, incluindo lojas, quiosques e óticas.

### Justificativa

Construir uma visão ampla da presença territorial
antes de realizar análises específicas por formato.

---

## DEC-003 — Expansão por formato comercial

Status: Hipótese a validar

### Decisão

Investigar mercados onde a marca já possui presença
por meio de quiosques e avaliar o potencial de
implantação de operações de ótica.

### Justificativa

A expansão não precisa ocorrer exclusivamente em
novos territórios. Também pode acontecer por meio
da diversificação de formatos em mercados existentes.

### Limitações

A presença de um quiosque não comprova a viabilidade
de uma ótica.

Será necessário investigar demanda, concorrência,
perfil do consumidor e viabilidade comercial.

---

## DEC-004 — Confiabilidade dos dados

Status: Aprovado

### Decisão

Utilizar exclusivamente unidades verificadas
individualmente no mapa principal.

### Justificativa

Priorizar a confiabilidade das informações em vez
da quantidade de registros coletados.

### Critérios

- Identificação individual da unidade.
- Localização verificável.
- Registro da fonte.
- Data de verificação.
- Controle de duplicidades.
- Separação de registros pendentes.

### Limitações

A ausência de registros confirmados não comprova
a inexistência de operações em determinada região.

---

## DEC-005 — Inteligência artificial responsável

Status: Aprovado

### Decisão

Utilizar inteligência artificial como componente
estratégico e tecnológico do projeto, com supervisão
e validação humana.

### Justificativa

A IA pode auxiliar na classificação de informações,
automação, análise de mercados e construção de
hipóteses comerciais.

### Princípios

- Transparência sobre o uso de IA.
- Validação das informações geradas.
- Rastreabilidade das fontes.
- Não utilizar dados inventados.
- Decisões estratégicas orientadas por análise humana.

---

## DEC-006 — Ambiente de desenvolvimento isolado

Status: Implementado

### Decisão

Utilizar um ambiente virtual Python (.venv).

### Justificativa

Isolar as dependências do projeto e reduzir conflitos
com outras aplicações desenvolvidas no computador.

### Implementação

- Python 3.14.2
- Ambiente virtual venv
- Controle de dependências via requirements.txt
- Exclusão do ambiente virtual no Git

---

## DEC-007 — Preservação dos dados originais

Status: Aprovado

### Decisão

Separar os dados originais dos dados processados.

### Estrutura

- data/raw: registros originais da coleta.
- data/processed: registros tratados e validados.

### Justificativa

Permitir auditoria, reprodução das análises e
identificação de possíveis erros de processamento.

---

## DEC-008 — Independência dos critérios analíticos

**Data:** 08/12/2026

**Status:** Aprovado

### Contexto

Durante a investigação da fonte oficial da Chilli Beans,
foram identificados 829 registros na resposta JSON e
769 unidades apresentadas no localizador.

A análise do código JavaScript revelou regras de
filtragem, normalização, classificação e deduplicação
dos registros.

Entre os critérios de filtragem está a obrigatoriedade
do preenchimento do telefone da unidade.

### Decisão

O projeto adotará critérios próprios de tratamento
e validação dos dados, alinhados aos objetivos de
inteligência comercial e expansão territorial.

As regras do localizador oficial serão utilizadas
como referência comparativa, e não como critérios
definitivos da análise.

### Justificativa

O localizador possui uma finalidade voltada à
localização e ao contato com unidades comerciais.

O projeto possui uma finalidade distinta, voltada
à compreensão da presença territorial da marca
e à investigação de oportunidades de expansão.

A ausência de informações de contato não comprova
o encerramento de uma operação comercial.

### Consequências

- Preservação dos registros originais, respeitando
  as condições de uso da fonte.
- Desenvolvimento de critérios analíticos próprios.
- Comparação com os resultados do localizador.
- Investigação das divergências identificadas.
- Separação entre fatos, hipóteses e inferências.

### Limitações

A existência de um registro na fonte não comprova
que a unidade esteja em funcionamento.

A diferença entre os volumes observados ainda
precisa ser reproduzida e validada.

O projeto não possui acesso aos dados operacionais
internos da empresa.

---

## DEC-009 — Governança e utilização da fonte de dados

Status: Em análise

### Contexto

Foi realizada uma investigação técnica da fonte
oficial de localização de unidades da Chilli Beans,
incluindo a análise das requisições HTTP, do código
JavaScript e do arquivo robots.txt.

### Evidências

O arquivo robots.txt consultado em 08/12/2026
não apresenta restrições aplicáveis aos caminhos
identificados para a consulta de unidades.

### Direcionamento proposto

- Utilizar somente informações necessárias à análise.
- Evitar requisições excessivas.
- Não contornar mecanismos de autenticação.
- Não publicar telefones das unidades.
- Preservar a rastreabilidade da fonte.
- Avaliar os termos de uso antes da coleta automatizada.

### Limitações

A ausência de restrições no robots.txt não constitui
autorização expressa para coleta, armazenamento
ou redistribuição dos dados.

Fonte:
https://loja.chillibeans.com.br/robots.txt

---

## DEC-010 - Minimização de dados e política de publicação

Status: Aprovado

### Contexto

O projeto possui finalidade analítica e estratégica,
não tendo como objetivo disponibilizar um diretório
de estabelecimentos comerciais da Chilli Beans.

### Decisão

- Não publicar endereços individuais das unidades.
- Não armazenar números de telefone ou WhatsApp.
- Restringir o acesso às bases de análise interna.
- Publicar exclusivamente informações agregadas
  e indicadores relevantes ao estudo.
- Separar as bases internas das bases públicas.

### Justificativa

Garantir que a utilização dos dados seja proporcional
à finalidade do projeto, reduzindo riscos de exposição
desnecessária de informações.

### Impacto técnico

A arquitetura deverá contemplar a minimização,
segregação e agregação dos dados antes da publicação.

### Limitações

A decisão não substitui a avaliação dos termos de uso
da fonte de dados.

---

## DEC-011 - Preservação histórica e monitoramento territorial

Status: Aprovado

### Contexto

A presença territorial da Chilli Beans pode sofrer
alterações ao longo do tempo.

A substituição integral das bases anteriores
impediria a análise histórica dessas mudanças.

### Decisão

- Preservar snapshots datados das coletas.
- Comparar versões sucessivas da base.
- Identificar inclusões, ausências e alterações.
- Desenvolver critérios próprios de classificação.
- Respeitar a política de minimização de dados.

### Justificativa

Permitir o acompanhamento da evolução territorial
da marca e apoiar investigações comerciais
relacionadas à expansão e retração.

### Limitações

A inclusão ou ausência de um registro na fonte
não comprova, isoladamente, a abertura ou o
encerramento de uma operação.

### Impacto técnico

A implementação deverá contemplar armazenamento
histórico, identificação de registros, comparação
entre versões e rastreabilidade das alterações.

---

## DEC-012 - Frequência de monitoramento da fonte

Status: Aprovado

### Decisão

Adotar uma frequência semanal de coleta e
comparação dos dados da fonte.

### Justificativa

A frequência diária apresenta uma granularidade
superior à necessidade comercial identificada.

A frequência mensal amplia o intervalo entre
observações e pode dificultar a identificação
de mudanças intermediárias.

A frequência semanal oferece equilíbrio entre
precisão temporal, eficiência operacional e
relevância comercial.

### Impacto técnico

- Agendamento semanal por meio do n8n.
- Armazenamento de snapshots datados.
- Comparação entre versões consecutivas.
- Identificação de alterações cadastrais.
- Investigação de possíveis transições comerciais.

### Limitações

A data de detecção de uma alteração não
corresponde necessariamente à data real
do evento comercial.

A implementação da coleta automatizada
permanece condicionada à avaliação das
condições de uso da fonte.

---

## DEC-013 - Avaliação da Política de Privacidade da fonte

Data: 08/12/2026
Status: Em análise

### Fonte

Política de Privacidade da Chilli Beans,
com vigência declarada a partir de dezembro de 2021.

### Evidências

O documento estabelece diretrizes relacionadas
ao tratamento de dados pessoais dos usuários
do e-commerce.

Não foram identificadas disposições expressas
sobre extração automatizada, armazenamento de
dados comerciais por terceiros ou publicação
de indicadores derivados.

### Direcionamento

- Manter a política de minimização de dados.
- Não publicar dados cadastrais individuais.
- Não utilizar dados pessoais de consumidores.
- Não contornar mecanismos de segurança.
- Manter a frequência semanal planejada.

### Limitações

A ausência de proibição expressa não constitui
autorização para coleta automatizada.

O acesso público à fonte não implica,
necessariamente, liberdade de reutilização.

### Pendências

Localizar e avaliar os Termos de Uso
e eventuais condições de reutilização da fonte.

---

## DEC-014 - Conclusão da investigação documental da fonte

Data: 08/12/2026
Status: Investigação concluída com ressalvas

### Caminhos investigados

- Arquivo robots.txt.
- Política de Privacidade.
- Rodapé do site institucional.
- Seção de Regulamentos.

### Resultado

Não foram localizados Termos de Uso específicos
que estabeleçam condições para extração automatizada
e reutilização dos dados comerciais.

A seção de Regulamentos apresenta disposições
relacionadas a trocas e campanhas promocionais,
conforme verificação realizada.

### Direcionamento

- Preservar a política de minimização de dados.
- Não publicar registros cadastrais individuais.
- Não contornar mecanismos de segurança.
- Manter a frequência semanal planejada.
- Desenvolver e testar inicialmente com dados fictícios.
- Buscar esclarecimento sobre a reutilização da fonte
  antes de iniciar o monitoramento automatizado.

### Limitações

A ausência de restrições expressas nos documentos
consultados não representa autorização formal.

A investigação não comprova a inexistência
de outros termos ou condições aplicáveis.

---

## DEC-015 - Estratégia de identificação e persistência histórica

**Data:** 09/12/2026
**Status:** Aprovada — protótipo em validação

### Contexto

A identificação das operações comerciais exige mecanismos que permitam acompanhar registros ao longo do tempo, preservando sua identidade e reduzindo interpretações incorretas decorrentes de alterações cadastrais.

### Decisão

Adotar quatro elementos de identificação:

- `location_key`: chave cadastral normalizada da localização comercial.
- `record_signature`: assinatura auxiliar para comparação de registros e investigação de possíveis duplicidades.
- `location_id`: identificador artificial da localização comercial.
- `unit_id`: identificador artificial da operação comercial.

Os identificadores artificiais serão gerados utilizando UUIDs e armazenados em registros históricos no formato JSON durante a fase de prototipagem.

### Justificativa

- Preservar a identidade das entidades ao longo do tempo.
- Diferenciar localizações comerciais de operações comerciais.
- Permitir comparações entre diferentes períodos de coleta.
- Auxiliar na investigação de possíveis transições entre formatos comerciais.
- Reduzir interpretações incorretas de entradas e saídas de mercado.

### Ressalvas

- A igualdade entre chaves ou assinaturas não comprova, isoladamente, a identidade de entidades reais.
- Correspondências ambíguas deverão ser investigadas.
- A implementação atual utiliza exclusivamente dados fictícios.
- A persistência histórica ainda requer validação final.
- O formato JSON foi escolhido para a prototipagem, não sendo necessariamente a tecnologia definitiva de armazenamento.

---

## DEC-016 - Adoção de arquitetura modular

**Data:** 09/12/2026
**Status:** Aprovada — implementação pendente

### Contexto

O crescimento do protótipo em um único arquivo evidenciou dificuldades de manutenção, duplicação de código e erros de organização e indentação.

A consolidação do código permitiu recuperar seu funcionamento e demonstrou a necessidade de uma arquitetura mais organizada.

### Decisão

Adotar uma arquitetura modular baseada no princípio de separação de responsabilidades (Separation of Concerns — SoC).

A estrutura inicial será:

- `normalization.py`: tratamento, normalização e classificação cadastral.
- `identifiers.py`: identificação de localizações e operações comerciais.
- `storage.py`: persistência e recuperação de dados históricos.
- `validation.py`: auditoria e validação cadastral.
- `test_identifiers.py`: execução de cenários de teste.

### Justificativa

- Maior legibilidade e organização.
- Redução de duplicidades de código.
- Facilidade de manutenção.
- Isolamento de responsabilidades.
- Reutilização das funcionalidades.
- Facilidade na identificação e correção de erros.
- Preparação para futuras integrações e automações.

### Estratégia de implementação

A refatoração será realizada de maneira incremental.

Cada módulo será criado, integrado e validado individualmente antes do desenvolvimento do próximo.

Serão realizados testes de regressão para garantir que as funcionalidades existentes permaneçam operacionais após as alterações.

### Pendências

- Implementar a separação dos módulos.
- Aprimorar a segurança da persistência dos dados.
- Desenvolver critérios para correspondências ambíguas.
- Validar a preservação dos identificadores históricos.
- Elaborar o dicionário de dados.
- Resolver a autorização para coleta automatizada de dados reais.

---

## DEC-017 - Estratégia de entrega incremental e priorização do MVP

**Data:** 09/12/2026

**Status:** Aprovada

### Contexto

O projeto tem como objetivo inicial demonstrar a aplicação
integrada de tecnologia, inteligência artificial e estratégia
comercial em um estudo independente de expansão territorial,
com publicação no LinkedIn e GitHub.

A busca excessiva por melhorias técnicas antes da primeira
entrega pode comprometer o prazo e desviar o foco do
objetivo estratégico.

### Decisão

Adotar uma estratégia de desenvolvimento incremental,
priorizando a construção de um Produto Mínimo Viável (MVP)
funcional, confiável e capaz de evoluir.

As implementações serão classificadas em:

- P0: essenciais para a primeira publicação.
- P1: melhorias posteriores à publicação.
- P2: possibilidades de evolução futura.

### Aplicação imediata

Manter as funções atuais de gerenciamento de identificadores,
considerando que não foram identificadas falhas que
justifiquem sua refatoração imediata.

A unificação dessas funções será registrada como uma
possibilidade de melhoria técnica futura.

### Princípios

- Priorizar a entrega de valor.
- Evitar abstrações prematuras.
- Não comprometer a qualidade dos dados.
- Documentar limitações conhecidas.
- Permitir evolução contínua da solução.
- Implementar melhorias conforme necessidades concretas.

### Resultado esperado

Entregar uma primeira versão relevante para o mercado,
sem exigir que todas as possibilidades de evolução técnica
estejam implementadas antes da publicação.

---

## DEC-018 - Consolidação e validação da arquitetura modular

**Data:** 09/12/2026

**Status:** Aprovada

### Contexto

A arquitetura inicial foi modularizada com o objetivo
de separar responsabilidades, facilitar a manutenção
e permitir a evolução incremental do projeto.

### Implementações realizadas

- normalization.py: normalização e classificação cadastral.
- identifiers.py: geração de chaves, assinaturas e UUIDs.
- storage.py: armazenamento e recuperação de registros.
- validation.py: agrupamento e auditoria de duplicidades.

### Validação realizada

Foram executadas 50 verificações automatizadas:

- Normalização: 13 verificações.
- Identificação: 11 verificações.
- Armazenamento: 9 verificações.
- Validação cadastral: 17 verificações.

Também foi realizado um teste manual de regressão
integrado, utilizando dados fictícios.

### Decisão

Considerar a arquitetura modular inicial suficiente
para o desenvolvimento do MVP.

Priorizar o avanço para as etapas de estruturação
dos dados e inteligência comercial.

### Limitações conhecidas

- Os testes utilizam exclusivamente dados fictícios.
- A cobertura de testes não é integral.
- A identificação cadastral não garante correspondência
  inequívoca entre estabelecimentos reais.
- O armazenamento em JSON possui caráter provisório.
- A autorização para coleta automatizada permanece pendente.

### Melhorias futuras - P1

- Refatoração do gerenciamento de identificadores.
- Ampliação da cobertura de testes.
- Tratamento avançado de exceções.
- Aprimoramento dos mecanismos de persistência.

### Resultado

Fundação técnica inicial validada para continuidade
do desenvolvimento incremental do MVP.

---

## DEC-019 - Delimitação dos polos comerciais e estrutura analítica

**Data:** 09/12/2026

**Status:** Aprovada

### Contexto

A análise de oportunidades de expansão não deve
considerar exclusivamente a população e a quantidade
de unidades existentes em determinado município.

Também devem ser considerados indicadores de capacidade
econômica e a distribuição espacial dos polos comerciais.

### Decisão

Priorizar três dimensões de investigação:

- Potencial demográfico.
- Potencial econômico.
- Atratividade comercial.

Adotar os shopping centers como primeiro tipo de polo
comercial investigado no MVP.

Permitir a inclusão futura de outros tipos de polos,
como ruas comerciais, aeroportos e centros turísticos.

### Estrutura analítica proposta

Organizar as informações em três bases principais:

- Presença territorial da marca.
- Perfil socioeconômico municipal.
- Polos comerciais.

Utilizar o código municipal do IBGE como chave de
relacionamento territorial entre as bases, mediante
validação dos municípios.

### Governança

Permitir o uso interno de endereços e coordenadas
quando necessários à análise espacial, respeitando
as condições de utilização das fontes.

Não publicar endereços individuais, informações de
contato ou coordenadas precisas das unidades.

### Limitações

A ausência de uma unidade em determinado shopping
não comprova uma oportunidade comercial viável.

Indicadores demográficos e econômicos representam
evidências para investigação, não garantias de demanda
ou rentabilidade.

A disponibilidade dos campos e as condições de uso
das fontes ainda deverão ser validadas.

### Resultado esperado

Construir uma análise territorial capaz de identificar
mercados e polos comerciais que apresentem características
relevantes para uma investigação de expansão.

---

## DEC-020 - DEC-XXX — Adoção do IBGE como fonte oficial de dados territoriais e socioeconômicos

- Data: 09/12/2026
- Status: Aprovada com ressalvas

### Contexto

O projeto necessita de informações territoriais,
demográficas e socioeconômicas para identificar
mercados com potencial de investigação comercial.

### Evidências analisadas

- Documentação oficial da API de Localidades.
- Documentação oficial da API SIDRA.
- Termo de Uso e Política de Privacidade do IBGE.
- Plano de Dados Abertos do IBGE 2024-2025.
- Testes de acesso aos endpoints selecionados.

### Decisão

Adotar o IBGE como fonte oficial de informações
territoriais e socioeconômicas para o MVP.

Serão utilizadas inicialmente três bases:

- Cadastro de municípios brasileiros.
- Estimativas da população residente.
- Distribuição populacional por classes de rendimento
  nominal mensal domiciliar per capita.

### Diretrizes de governança

- Utilizar informações públicas e agregadas.
- Preservar a identificação das fontes.
- Registrar as datas de extração.
- Preservar os períodos de referência.
- Documentar as transformações realizadas.
- Diferenciar indicadores oficiais de indicadores
  elaborados pelo projeto.
- Atribuir os créditos ao IBGE.

### Limitações

O Plano de Dados Abertos analisado corresponde
ao biênio 2024-2025.

A existência de uma edição posterior e as condições
específicas de licenciamento permanecem pendentes
de verificação.

Os dados populacionais e de rendimento possuem
períodos de referência distintos.

O rendimento domiciliar per capita será utilizado
como indicador indireto de capacidade econômica,
não como medida exata do potencial de consumo.

### Impacto esperado

Possibilitar análises territoriais fundamentadas
em dados oficiais, ampliando a capacidade de
identificação de possíveis oportunidades de expansão.

---

## DEC-021 — Tratamento das divergências estatísticas da SRC-003

- Data: 09/12/2026
- Status: Aprovada
- Categoria: Qualidade de dados e metodologia analítica
- Fonte relacionada: SRC-003 — IBGE/SIDRA, tabela 10296

### Contexto

Durante a auditoria da base de rendimento domiciliar,
foram identificadas divergências entre o total declarado
pelo IBGE e a soma das classes de rendimento.

### Evidências

- Registros processados: 66.852
- Municípios únicos: 5.570
- Territórios auditados: 5.571, incluindo o Brasil
- Registros duplicados: 0
- Valores inesperados: 0
- Territórios incompletos: 0
- Territórios sem divergências: 2.412
- Territórios com divergências: 3.159

Distribuição das divergências absolutas:

- Diferença de 1 pessoa: 2.697 territórios
- Diferença de 2 pessoas: 442 territórios
- Diferença de 3 pessoas: 20 territórios

Maior diferença absoluta: 3 pessoas.
Maior diferença relativa observada: 0,193798%.

### Alternativas consideradas

A. Corrigir artificialmente os valores das categorias.

B. Excluir os territórios com divergências.

C. Preservar os valores originais e documentar
as divergências identificadas.

### Decisão

Adotar a alternativa C.

Os valores disponibilizados pelo IBGE serão preservados,
sem ajustes artificiais para compatibilização dos totais.

O total declarado pela fonte será utilizado como
denominador dos indicadores proporcionais de rendimento,
desde que seja superior a zero.

### Critérios internos de aceitação para o MVP

- Registros duplicados: 0
- Valores inesperados: 0
- Territórios incompletos: 0
- Diferença absoluta máxima: 3 pessoas
- Diferença relativa máxima: 0,2%

Os limites absoluto e relativo deverão ser atendidos
simultaneamente.

Divergências superiores aos limites estabelecidos
deverão ser sinalizadas para investigação.

### Justificativa

A magnitude das divergências observadas é considerada
aceitável para a finalidade exploratória do MVP.

A preservação dos dados garante fidelidade à fonte,
rastreabilidade e manutenção da cobertura territorial.

### Limitações

- A causa das divergências não foi confirmada
  documentalmente.
- O arredondamento estatístico permanece uma hipótese.
- Os limites adotados são critérios internos do projeto,
  não margens de erro oficiais do IBGE.
- A soma dos percentuais das classes poderá apresentar
  pequenas diferenças em relação a 100%.
- Os critérios poderão ser revisados em versões futuras.

### Evolução futura

- Automatizar os critérios de aceitação.
- Gerar relatórios de qualidade por coleta.
- Investigar documentalmente a origem das divergências.
- Monitorar alterações no comportamento da fonte.

---

## DEC-022 — Integração territorial, demográfica e econômica

**Data:** 09/12/2026

**Status:** Aprovada e implementada

### Contexto

A integração das fontes SRC-001, SRC-002 e SRC-003
identificou uma diferença de cobertura territorial
entre as bases populacional e de rendimento.

A base territorial possui 5.571 municípios, enquanto
a base de rendimento possui 5.570 municípios.

O município de Boa Esperança do Norte (MT), código
IBGE 5101837, não possui correspondência na base
de rendimento do Censo Demográfico de 2022.

### Decisão

Preservar integralmente a cobertura territorial,
utilizando a estratégia de integração Left Join.

Transformar a base de rendimento do formato longo
para o formato largo (Pivot), mantendo todas as
classes de rendimento disponibilizadas pela fonte.

Não excluir municípios nem estimar informações
econômicas ausentes.

### Implementação

- Utilização do código IBGE como chave de integração.
- Preservação dos 5.571 registros municipais.
- Manutenção das 12 categorias de rendimento,
  incluindo o total declarado.
- Criação do campo income_data_available.
- Preservação dos anos de referência das fontes.
- Representação de informações indisponíveis
  por valores nulos, distintos de zero.
- Exportação da base ibge_enriched.csv.

### Resultados

- Municípios integrados: 5.571.
- Municípios com rendimento disponível: 5.570.
- Municípios sem rendimento disponível: 1.
- Cobertura territorial preservada: 100%.
- Cobertura dos dados de rendimento: 99,9820%.
- Códigos municipais duplicados: 0.

### Limitações

As informações populacionais possuem referência
em 2026, enquanto os dados de rendimento possuem
referência em 2022.

Alterações territoriais entre os períodos podem
afetar a comparabilidade dos indicadores.

O rendimento domiciliar per capita representa
uma dimensão da capacidade econômica, não uma
medida direta da intenção de compra.

### Evoluções futuras

- Refatoração dos scripts de integração e exportação.
- Atualização periódica das fontes.
- Investigação de alterações territoriais.
- Construção de indicadores econômicos.
- Integração com indicadores de atratividade comercial.

---

## DEC-023 — Estratégia de segmentação econômica

**Data:** 09/12/2026
**Status:** Aprovada e implementada 
**Categoria:** Inteligência comercial e metodologia analítica

### Contexto

A capacidade econômica dos municípios constitui uma
dimensão relevante para a investigação de oportunidades
de expansão comercial.

Entretanto, maior rendimento não representa
necessariamente maior potencial comercial, pois fatores
como concorrência, posicionamento, preços e atratividade
territorial também devem ser considerados.

### Decisão

Adotar um modelo híbrido de análise econômica,
preservando todas as classes originais de rendimento
do IBGE e construindo agrupamentos analíticos derivados.

### Agrupamentos

- Grupo A: até 1 salário mínimo, incluindo sem rendimento.
- Grupo B: mais de 1 até 2 salários mínimos.
- Grupo C: mais de 2 até 5 salários mínimos.
- Grupo D: mais de 5 salários mínimos.

Os agrupamentos consideram o rendimento domiciliar
mensal per capita.

### Direcionamento estratégico

Priorizar inicialmente a investigação dos grupos
econômicos centrais, B e C, sem excluir os demais.

A concentração de moradores em determinada faixa
de rendimento não será considerada evidência
suficiente de oportunidade comercial.

A investigação deverá considerar também:

- Dimensão populacional.
- Concorrência.
- Presença atual da marca.
- Posicionamento comercial.
- Atratividade dos polos comerciais.
- Formatos de operação.

### Indicadores

Cada agrupamento deverá apresentar:

- Quantidade absoluta de moradores.
- Percentual sobre o universo da pesquisa.

O denominador utilizado será o total declarado
pelo IBGE na pesquisa de rendimento de 2022.

### Limitações

- Os agrupamentos não representam classes sociais oficiais.
- Rendimento não equivale à intenção de compra.
- O público-alvo da marca ainda não foi validado.
- Nenhuma faixa econômica será excluída.
- Não serão atribuídos pesos nesta etapa.
- A relação entre alta renda e maior concorrência
  constitui uma hipótese comercial a ser investigada.

### Resultado da implementação

- Script: scripts/build_economic_indicators.py
- Arquivo: data/processed/ibge_economic_indicators.csv
- Municípios processados: 5.571.
- Municípios com indicadores: 5.570.
- Municípios sem indicadores: 1.
- Novos indicadores: 8.
- Total de colunas: 31.
- Registros inválidos: 0.

### Critérios técnicos

- Preservação das classes originais de rendimento.
- Percentuais calculados sobre o total declarado
  pelo IBGE em 2022.
- Precisão de seis casas decimais.
- Preservação das divergências estatísticas
  dentro dos limites internos estabelecidos.
- Manutenção de valores nulos para municípios
  sem informações econômicas.
- Exportação condicionada à aprovação na auditoria.

Nenhum peso comercial ou classificação de
atratividade foi atribuído aos municípios.

---

## DEC-024 — Estratégia de análise da influência regional

**Data:** 09/12/2026
**Status:** Aprovada
**Categoria:** Inteligência territorial e comercial

### Contexto

Os limites administrativos dos municípios não
representam necessariamente os limites dos
mercados consumidores.

A REGIC 2018 considera municípios isolados e
Arranjos Populacionais na análise da rede urbana.

### Decisão

Adotar uma abordagem híbrida, preservando a
granularidade municipal e incorporando o contexto
dos Arranjos Populacionais.

Utilizar as duas bases municipais da REGIC:

- Atração de municípios.
- Ligações entre municípios.

### Diretrizes metodológicas

- Preservar os indicadores originais do IBGE.
- Manter 2018 como referência temporal da REGIC.
- Priorizar a investigação de vestuário e calçados.
- Manter os indicadores gerais como complemento.
- Preservar todos os municípios da base territorial.
- Respeitar a granularidade de cada indicador.
- Evitar duplicidade de índices e populações.
- Não substituir informações ausentes por zero.
- Não recalcular os índices com a população de 2026.

### Limitações

- Os padrões de deslocamento são históricos.
- Os índices não representam consumidores efetivos.
- Vestuário e calçados são referências indiretas
  para a investigação do segmento de acessórios.
- Influência regional não comprova demanda comercial.
- A presença da marca em um município não comprova
  atendimento integral do Arranjo Populacional.

### Objetivo estratégico

Identificar centralidades comerciais e compreender
suas relações territoriais como evidências
complementares na investigação de possíveis
oportunidades de expansão.

---

## DEC-025 — Tratamento de categorias especiais da REGIC 2018

- Data: 09/12/2026
- Status: Aprovada
- Fonte relacionada: SRC-004 — REGIC 2018
- Categoria: Engenharia de dados e metodologia analítica

### Contexto

Durante a auditoria de integridade das bases de atração
e ligações municipais da REGIC 2018, foi identificado
um registro com código municipal igual a 0, denominado
"Outros / Não circula jornal".

Esse registro representa uma categoria estatística
especial, não correspondendo a um município ou
Arranjo Populacional.

A investigação identificou:

- 1 registro especial na base de atração;
- 3.888 ligações destinadas ao código 0;
- 860 ligações com valores positivos na questão Q1;
- Ausência de população, hierarquia urbana e
  coordenadas geográficas próprias.

A Nota Metodológica da REGIC 2018 esclarece a
existência da categoria "outros destinos" e a
possibilidade de indicação de ausência de circulação
de jornais impressos.

### Alternativas consideradas

A. Excluir os registros associados ao código 0.

B. Manter o código 0 como uma entidade municipal.

C. Preservar os registros e classificá-los como
   categoria estatística especial.

### Decisão

Foi aprovada a alternativa C.

Os registros associados ao código 0 serão preservados
nas bases processadas, mas classificados separadamente
das entidades municipais.

### Justificativa

A decisão busca:

- Preservar a integridade dos dados originais;
- Garantir a rastreabilidade das informações;
- Respeitar o significado estatístico dos registros;
- Evitar distorções nas análises territoriais;
- Permitir a reprodução das auditorias realizadas;
- Evitar alterações artificiais nos indicadores
  oficiais do IBGE.

### Regras de implementação

Na base de ligações, será criada a variável
destination_type, com as seguintes classificações:

- municipality: destino municipal reconhecido;
- special_category: categoria estatística especial
  associada ao código 0.

Na base de atração, será aplicada uma classificação
equivalente.

Os registros especiais:

- Serão preservados nas bases processadas;
- Participarão das auditorias de integridade;
- Não serão considerados municípios;
- Não serão incluídos em rankings municipais;
- Não serão representados em mapas territoriais;
- Não receberão população ou coordenadas fictícias;
- Não terão seus indicadores redistribuídos entre
  outros municípios.

Os percentuais e índices originais serão preservados,
sem renormalização decorrente da exclusão da categoria
especial das visualizações geográficas.

### Impacto esperado

Preservação dos 5.277 registros da base de atração
e dos 67.376 registros da base de ligações.

Separação analítica entre entidades geográficas e
categorias estatísticas especiais.

Maior confiabilidade das análises de atratividade
comercial e oportunidades de expansão.

### Limitações

A categoria especial não permite identificar
individualmente os destinos agrupados como "outros".

Seus indicadores não representam demanda comercial
atribuível a um território específico.

A classificação proposta constitui uma decisão
metodológica do projeto, não uma variável original
do IBGE.

### Referência metodológica

IBGE. Regiões de Influência das Cidades 2018:
Nota Metodológica, página 16.
Arquivo: liv101729.pdf.

---

## DEC-026 — Escopo dos Arranjos Populacionais no MVP

- Data: 09/12/2026
- Status: Aprovada
- Fonte relacionada: SRC-004 — REGIC 2018
- Categoria: Metodologia analítica e definição de escopo

### Contexto

A auditoria dos Arranjos Populacionais identificou
informações complementares entre as bases de atração
e ligações municipais da REGIC 2018.

Resultados da consolidação:

- 892 municípios vinculados na base de atração;
- 880 municípios vinculados nas origens;
- 892 municípios vinculados nos destinos;
- 938 municípios vinculados após consolidação;
- 46 municípios adicionais à base de atração;
- 267 Arranjos Populacionais identificados;
- Nenhum conflito entre códigos de arranjos informados;
- Nenhum conflito entre nomes de arranjos informados.

### Alternativas consideradas

A. Validar integralmente a composição dos Arranjos
   Populacionais utilizando o Anexo 4 da publicação
   oficial da REGIC 2018.

B. Utilizar os vínculos identificados nas duas bases,
   documentando suas limitações e reservando a
   validação integral para uma evolução futura.

### Decisão

Foi aprovada a alternativa B para o MVP.

Os vínculos identificados nas duas bases serão
consolidados e utilizados como contexto territorial
complementar.

A abordagem territorial híbrida anteriormente
aprovada permanece válida.

### Justificativa

- Aproveitar as informações disponíveis nas fontes;
- Preservar a granularidade municipal;
- Evitar perda de informações complementares;
- Manter a rastreabilidade dos vínculos;
- Equilibrar rigor metodológico e prazo de entrega;
- Evitar complexidade desnecessária no MVP.

### Regras de implementação

- Consolidar os vínculos das bases de atração,
  origens e destinos;
- Preservar os códigos e nomes originais dos arranjos;
- Manter a referência temporal de 2018;
- Permitir vínculos entre municípios de diferentes UFs;
- Não duplicar indicadores municipais;
- Não calcular indicadores agregados por arranjo
  nesta versão;
- Não interpretar ausência de vínculo identificado
  como confirmação de município isolado.

### Limitações

Os 267 arranjos e 938 municípios representam
a cobertura identificada nas bases analisadas.

A composição integral dos arranjos não foi validada
individualmente perante o Anexo 4.

A auditoria não verificou divergências entre campos
preenchidos e campos nulos.

### Evoluções futuras

- Validação integral da composição dos arranjos;
- Construção de uma dimensão territorial de arranjos;
- Consolidação de indicadores populacionais e
  econômicos por arranjo;
- Análise da presença comercial por arranjo;
- Investigação de oportunidades de expansão regional;
- Identificação de possíveis sobreposições de
  mercados consumidores;
- Avaliação de riscos de canibalização comercial.

Essas evoluções deverão respeitar a granularidade
dos indicadores e evitar dupla contagem.

---

## DEC-027 — Arquitetura de integração da REGIC

- Data: 09/12/2026
- Status: Aprovada e implementada
- Fonte relacionada: SRC-004 — REGIC 2018
- Categoria: Arquitetura e engenharia de dados

### Contexto

As bases de atração, ligações e Arranjos
Populacionais apresentam granularidades distintas.

A integração direta das ligações à base municipal
poderia multiplicar registros e provocar dupla
contagem de indicadores populacionais e econômicos.

### Decisão

Manter uma base principal com uma linha por
município, integrando os indicadores de atração
e os vínculos territoriais consolidados.

A base de ligações será mantida separadamente,
preservando sua granularidade origem-destino.

### Regras implementadas

- Integração utilizando o geocódigo municipal;
- Preservação dos 5.571 municípios;
- Preservação dos indicadores econômicos anteriores;
- Preservação das referências temporais;
- Distinção entre valores zero e dados ausentes;
- Identificação da disponibilidade de atração;
- Identificação da presença como origem;
- Identificação dos vínculos com arranjos;
- Exclusão da categoria especial da base municipal;
- Preservação da categoria especial nas bases REGIC;
- Ausência de agregações por Arranjo Populacional.

### Resultado

Arquivo gerado:

data/processed/ibge_territorial_intelligence.csv

- Municípios: 5.571;
- Variáveis: 43;
- Verificações estruturais aprovadas: 21;
- Divergências no índice geral: 0;
- Divergências no índice temático: 0;
- Tolerância absoluta de reconciliação: 0,01.

### Limitações

A integração reúne informações com diferentes
referências temporais.

A correspondência por geocódigo não garante
equivalência territorial integral entre os anos.

A hierarquia urbana foi incorporada a partir
da base de atração.

Os vínculos com arranjos representam a cobertura
identificada nas planilhas analisadas.

Os indicadores não constituem uma previsão
de demanda ou viabilidade comercial.

---

## DEC-028 — Desenvolvimento orientado por evidências disponíveis

- Data: 09/12/2026
- Status: Aprovada
- Alternativa selecionada: C
- Categoria: Estratégia, governança e escopo do MVP

### Contexto

O projeto identificou limitações na disponibilidade,
na interpretação e na validação de informações
relacionadas à presença comercial da Chilli Beans.

A resolução integral dessas limitações antes
do desenvolvimento poderia comprometer
o avanço e a entrega do MVP.

### Decisão

Prosseguir com o desenvolvimento utilizando
as evidências disponíveis e passíveis de utilização,
sem exigir a resolução prévia de todas as
lacunas informacionais.

As informações serão diferenciadas entre:

- Fatos observados;
- Hipóteses estratégicas;
- Informações desconhecidas.

### Diretrizes

- Não inventar informações;
- Não presumir situações operacionais;
- Não interpretar ausência na fonte como fechamento;
- Não interpretar ausência de presença identificada
  como oportunidade comercial comprovada;
- Preservar a rastreabilidade das evidências;
- Documentar limitações e divergências;
- Respeitar as condições de utilização das fontes;
- Divulgar resultados comerciais de forma agregada;
- Registrar questões para investigações futuras;
- Priorizar a entrega funcional do MVP.

### Investigações futuras

- Esclarecimento das divergências cadastrais;
- Confirmação da situação operacional das unidades;
- Validação de possíveis aberturas e encerramentos;
- Identificação de mudanças de formato comercial;
- Complementação das informações indisponíveis;
- Esclarecimento das condições de reutilização
  e monitoramento automatizado da fonte.

### Resultado esperado

Construção de um MVP funcional, transparente
e metodologicamente responsável, capaz de
demonstrar a aplicação de tecnologia,
inteligência artificial e análise de dados
à expansão comercial.

As lacunas identificadas não serão ocultadas,
mas apresentadas como oportunidades de
aprofundamento do estudo.

---

## DEC-029 — Definição do universo comercial do MVP

- Data: 09/12/2026
- Status: Aprovada
- Categoria: Metodologia e escopo do MVP

### Contexto

Durante a investigação da fonte comercial,
foram identificados 829 registros retornados
pela API e 769 unidades exibidas no localizador
oficial da Chilli Beans.

Foram identificados critérios de seleção,
normalização e tratamento cadastral aplicados
pelo próprio localizador.

A contribuição individual desses critérios
para a divergência não foi integralmente validada.

### Decisão

Adotar como universo prioritário do MVP
as unidades apresentadas no localizador
oficial da Chilli Beans.

A quantidade de unidades será determinada
pela observação realizada na data da coleta,
não sendo fixada em 769 registros.

### Justificativa

- Priorizar informações apresentadas ao consumidor;
- Reduzir incertezas cadastrais;
- Trabalhar com evidências observáveis;
- Preservar o escopo do MVP;
- Evitar interpretações sem comprovação.

### Limitações

A presença no localizador não comprova
a situação operacional atual da unidade.

A ausência no localizador não comprova
encerramento ou inexistência de uma unidade.

A divergência entre a API e o localizador
permanecerá documentada para investigação futura.

As condições de reutilização dos dados
permanecem como questão de governança.

---

## DEC-030 — Estratégia de captura comercial do MVP

**Data:** 09/12/2026

**Status:** Aprovada

### Decisão

Priorizar uma captura pontual das unidades comerciais
apresentadas no localizador oficial da Chilli Beans
para a construção do MVP.

### Justificativa

- Reduzir a complexidade inicial do projeto.
- Priorizar a entrega da análise territorial.
- Validar a integração entre dados comerciais e
  indicadores do IBGE.
- Evitar o desenvolvimento prematuro de automações.

### Evolução futura

Implementar uma rotina recorrente de atualização
utilizando Python e n8n, condicionada à verificação
das condições de utilização da fonte.

A rotina poderá permitir:

- Armazenamento de snapshots históricos.
- Identificação de novos registros.
- Identificação de registros ausentes.
- Monitoramento de alterações cadastrais.
- Investigação de mudanças de formato comercial.
- Atualização dos indicadores territoriais.

### Restrições

A ausência ou inclusão de um registro na fonte não
comprova o fechamento ou a abertura de uma unidade.

A captura pontual não implica autorização para
coleta automatizada recorrente.

A publicação dos resultados deverá priorizar
indicadores agregados, sem divulgar contatos ou
endereços individuais das unidades.

---

## DEC-031 — Primeira captura comercial

**Data:** 09/12/2026

**Status:** Captura realizada, aguardando auditoria.

### Evidências

- Total apresentado no localizador: 769 unidades.
- Carregamento incremental: 24 cartões por lote,
  conforme comportamento observado.
- Total de cartões carregados: 769.
- Total de registros no arquivo JSON: 769.
- Diferença quantitativa: 0.

### Procedimento

Carregamento manual dos cartões disponibilizados
no localizador oficial e extração seletiva dos
elementos HTML presentes no navegador.

Não foram realizadas requisições adicionais
pelo comando de extração.

### Arquivo

data/raw/chilli_beans/commercial_snapshot_2026-12-09.json

### Campos capturados

- name
- tag

### Governança e limitações

- Telefones e links de WhatsApp não foram coletados.
- Endereços individuais não foram coletados.
- A captura representa os registros apresentados
  pelo localizador na data observada.
- A quantidade não comprova o status operacional
  das unidades.
- A correspondência quantitativa não comprova
  ausência de duplicidades.
- A autorização de reutilização permanece pendente.
- A automação recorrente permanece fora do MVP.

---

## DEC-032 — Normalização de unidades federativas

**Data:** 09/12/2026

**Status:** Inconsistência identificada; correção proposta.

### Evidência

A primeira auditoria comercial identificou:

- 769 registros capturados.
- 768 registros interpretados.
- 1 registro rejeitado.

O registro de índice 493 apresenta:

- Nome: Sj da Boa Vista
- Etiqueta: Loja · Sao Joao da Boa Vista – SÃO PAULO

A rejeição ocorreu porque o campo de UF contém
o nome completo do estado, em vez da sigla.

### Proposta

Implementar uma função reutilizável de normalização
de unidades federativas, reconhecendo siglas e
nomes completos, independentemente de acentuação
e capitalização.

### Restrições

- Preservar integralmente o snapshot original.
- Não inferir UFs desconhecidas.
- Validar a correspondência municipal com o IBGE.
- Reexecutar a auditoria após a implementação.

---

## DEC-033 — Normalização de unidades federativas

**Data:** 09/12/2026

**Status:** Implementada e validada no snapshot comercial.

### Evidência inicial

- 769 registros capturados.
- 768 registros interpretados.
- 1 registro rejeitado.

O registro de índice 493 apresentava:

- Nome: Sj da Boa Vista
- Etiqueta: Loja · Sao Joao da Boa Vista – SÃO PAULO

A rejeição ocorreu porque a UF estava representada
pelo nome completo do estado, em vez da sigla.

### Implementação

Foi criada a função normalize_state() no módulo
normalization.py.

A função reconhece as 27 unidades federativas
por siglas ou nomes completos, considerando
variações de acentuação, capitalização e espaços.

Valores desconhecidos retornam None.

O script audit_chilli_snapshot.py passou a registrar
as transformações e reconciliar automaticamente
a distribuição estadual com o localizador.

### Resultados

- Registros originais: 769.
- Registros interpretados: 769.
- Registros rejeitados: 0.
- Transformações de UF: 1.
- Divergências estaduais: 0.
- Validações aprovadas: 7 de 7.
- Lojas: 481.
- Quiosques: 245.
- Formatos não identificados: 43.
- Municípios distintos na fonte: 368.
- UFs identificadas: 26.
- Assinaturas distintas: 762.
- Localizações candidatas: 750.
- Possíveis duplicidades: 7.

### Governança e limitações

O snapshot original permanece inalterado.

A reconciliação quantitativa não comprova
a existência de 769 operações físicas distintas.

As assinaturas repetidas não foram excluídas.

Os formatos não identificados foram preservados.

A correspondência municipal com o IBGE permanece
pendente, assim como a autorização de reutilização
da fonte.

---

## DEC-034 — Preservação dos registros comerciais no MVP

**Data:** 09/12/2026

**Status:** Aprovada.

### Contexto

A auditoria comercial identificou:

- 769 registros interpretados.
- 762 assinaturas distintas.
- 750 localizações candidatas.
- 7 ocorrências de assinaturas repetidas.
- 43 registros com formato não identificado.

### Decisão

Preservar integralmente os 769 registros
disponibilizados pelo localizador oficial.

Não realizar deduplicação automática nem
inferir formatos comerciais não identificados.

### Justificativa

Um mesmo empreendimento comercial pode comportar
mais de uma operação da marca.

A repetição de uma assinatura não constitui
evidência suficiente de duplicidade física.

A investigação individual dessas ocorrências
não é prioritária para o objetivo atual do MVP.

### Limitações

Os indicadores representam registros da fonte,
não operações físicas independentemente verificadas.

A investigação das ambiguidades comerciais
fica reservada para uma evolução futura do projeto.

A autorização de reutilização da fonte
permanece pendente.

---

## DEC-035 — Tratamento de inconsistências geográficas comerciais

**Data:** 09/12/2026

**Status:** Aprovada

### Contexto

Durante a integração da base comercial com a referência
territorial do IBGE, foi identificado um registro cujo
município e unidade federativa apresentavam incompatibilidade.

O localizador comercial informava Itaituba - SP, enquanto
o mapa vinculado ao próprio registro indicava Itaituba - PA.

### Decisão

- Preservar integralmente o snapshot comercial original.
- Manter a unidade federativa declarada pela fonte.
- Registrar separadamente a unidade federativa geográfica.
- Utilizar o código IBGE 1503606 para a associação territorial
  do registro 602.
- Documentar a evidência utilizada para cada correção.
- Não aplicar correções geográficas por mera suposição.

### Justificativa

Garantir precisão territorial, rastreabilidade e
reprodutibilidade, evitando que inconsistências cadastrais
comprometam os indicadores de presença comercial e as
análises de oportunidades de expansão.

### Limitações

A validação geográfica não constitui confirmação
independente do funcionamento atual da unidade nem
autorização para reutilização da base comercial.

---

## DEC-036 — Conclusão da integração comercial e territorial

**Data:** 10/12/2026

**Status:** Implementada e validada estruturalmente

### Resultados

- 769 registros comerciais preservados.
- 752 associações municipais automáticas.
- 17 associações por dicionário de exceções.
- 358 municípios distintos associados.
- 26 unidades federativas representadas.
- 100% de cobertura da associação municipal.
- 20 de 20 validações estruturais aprovadas.
- 762 assinaturas comerciais distintas.
- 14 registros envolvidos em assinaturas repetidas.
- 15 associações manuais com confiança alta.
- 2 associações manuais com confiança média.

### Tratamento geográfico

Foi realizada uma associação interestadual para o
registro de Itaituba, originalmente declarado em SP
e associado geograficamente ao PA.

A distribuição original foi preservada separadamente
da distribuição territorial tratada.

### Preservação dos registros

Nenhum registro comercial foi excluído.

Foi identificado um forte indício de duplicidade
cadastral em São João da Boa Vista, não detectado
pelas assinaturas comerciais originais.

Os registros foram preservados conforme a estratégia
de desenvolvimento do MVP.

### Artefato gerado

data/processed/chilli_beans/commercial_municipalities.csv

- 769 registros.
- 22 colunas.

### Limitações

A cobertura de 100% representa a associação dos
registros comerciais à referência territorial,
não a confirmação independente de todas as localizações.

Os registros publicados não representam necessariamente
estabelecimentos físicos distintos ou operações ativas.

Os níveis de confiança são avaliações qualitativas,
não probabilidades estatísticas.

A autorização de reutilização comercial permanece pendente.

---

## DEC-037 — Construção da inteligência comercial municipal

**Data:** 10/12/2026

**Status:** Implementada e validada estruturalmente

### Objetivo

Integrar os indicadores territoriais, demográficos,
econômicos e comerciais em uma base analítica municipal
destinada aos estudos de presença e expansão comercial.

### Metodologia

- Agregação dos registros comerciais por código IBGE.
- Preservação integral do universo territorial.
- Adição de 13 indicadores comerciais.
- Preservação dos 43 campos territoriais existentes.
- Utilização da localização geográfica tratada.
- Preservação de possíveis duplicidades.
- Preservação dos formatos não identificados.
- Utilização de valores nulos quando o cálculo
  proporcional não for aplicável.

### Resultados

- 5.571 municípios.
- 56 colunas analíticas.
- 769 registros comerciais.
- 481 registros de lojas.
- 245 registros de quiosques.
- 43 registros de formato não identificado.
- 358 municípios com presença registrada.
- 5.213 municípios sem presença registrada.
- 279 municípios com registros de lojas.
- 138 municípios com registros de quiosques.
- 26 unidades federativas com presença registrada.
- 25 de 25 validações estruturais aprovadas.

### Contexto populacional

- População total: 214.211.951 habitantes.
- População em municípios com presença: 117.603.207.
- População em municípios sem presença: 96.608.744.
- Cobertura municipal: 6,43%.
- Participação populacional dos municípios
  com presença registrada: 54,90%.

### Artefato gerado

data/processed/municipal_commercial_intelligence.csv

### Limitações

A presença registrada não representa necessariamente
estabelecimentos físicos distintos ou operações ativas.

A população residente nos municípios com presença
não representa consumidores efetivamente atendidos.

A ausência de registros não comprova demanda reprimida
ou oportunidade de expansão.

Os indicadores territoriais possuem diferentes
anos de referência, que devem ser preservados.

A autorização de reutilização comercial permanece
pendente.

---

## DEC-038 — Validação das malhas geográficas do IBGE

**Data:** 10/12/2026

**Status:** Implementada e validada

### Objetivo

Validar a estrutura e a correspondência das malhas
geográficas oficiais com a base de inteligência
comercial municipal.

### Fonte

SRC-005 — IBGE Malha Municipal Digital 2025.

### Resultados da inspeção

- 27 geometrias estaduais.
- 5.573 geometrias municipais e equivalentes.
- 5.571 códigos analíticos correspondentes.
- 100% de correspondência territorial.
- 27 unidades federativas correspondentes.
- Nenhuma geometria ausente.
- Nenhuma geometria vazia.
- Nenhuma geometria inválida.
- Códigos geográficos preenchidos e únicos.
- Sistema de referência original EPSG:4674.
- 16 de 16 validações preliminares aprovadas.

### Registros geográficos adicionais

- 4300001 — Área Operacional Lagoa Mirim.
- 4300002 — Área Operacional Lagoa dos Patos.

Os dois registros foram identificados conforme
a documentação metodológica do IBGE.

Não integram o universo analítico municipal.

### Preservação da fonte

Nenhum arquivo original foi alterado.

Não foram realizadas correções geométricas,
simplificações ou exclusões na fonte original.

### Ambiente tecnológico

- Python 3.14.2.
- GeoPandas.
- Pandas.
- NumPy.
- Shapely.
- PyProj.
- Pyogrio.
- Matplotlib.

As dependências foram registradas no requirements.txt.

### Script

scripts/inspect_geospatial.py

### Limitações

A validade geométrica não representa certificação
legal dos limites territoriais.

A correspondência dos códigos geográficos não
comprova a localização física dos estabelecimentos
comerciais.

A autorização de reutilização dos dados comerciais
permanece pendente.

---

## DEC-039 — Integração da inteligência geoespacial

**Data:** 10/12/2026

**Status:** Implementada e validada

### Objetivo

Integrar os indicadores de inteligência comercial
às geometrias territoriais oficiais do IBGE.

### Decisões técnicas

- Utilização do formato GeoPackage.
- Projeção SIRGAS 2000 / Brazil Albers.
- Sistema de referência EPSG:10857.
- Pontos calculados por representative_point().
- Preservação das geometrias sem simplificação.
- Exclusão das áreas operacionais apenas do
  universo analítico municipal.

### Resultado

Arquivo:

data/processed/geospatial/commercial_geospatial.gpkg

Tamanho: 332,61 MiB.

Camadas:

- states: 27 registros.
- municipalities: 5.571 registros.
- state_points: 27 registros.
- municipality_points: 5.571 registros.

### Validações

- 24 de 24 validações aprovadas.
- 769 registros comerciais preservados.
- 481 registros classificados como lojas.
- 245 registros classificados como quiosques.
- 43 registros sem formato identificado.
- 358 territórios municipais com presença registrada.
- 26 UFs com presença registrada.
- População total preservada: 214.211.951.
- Pontos representativos dentro dos territórios.
- Releitura das quatro camadas aprovada.

### Limitações

Os pontos representativos não correspondem
às coordenadas físicas dos estabelecimentos.

Os registros comerciais não constituem uma
confirmação independente de unidades em operação.

A autorização de reutilização dos dados comerciais
permanece pendente.

### Script

scripts/integrate_geospatial.py

---

## DEC-040 — Aprovação do mapa executivo estadual

**Data:** 10/12/2026

**Status:** Aprovada e implementada

### Objetivo

Representar a distribuição territorial dos registros
comerciais da Chilli Beans em nível estadual.

### Identidade visual

Dark Business Intelligence.

- Fundo escuro.
- Vermelho vibrante como cor protagonista.
- Limites estaduais definidos.
- Círculos com áreas proporcionais.
- Ranking estadual de concentração.
- Indicadores estratégicos compactados lateralmente.
- Protagonismo da representação cartográfica.

### Resultados apresentados

- 769 registros comerciais.
- 26 das 27 UFs com presença registrada.
- 358 territórios municipais com presença.
- 29,39% dos registros concentrados em São Paulo.
- 54,90% da população brasileira reside em
  territórios municipais com presença registrada.

### Validação

10 de 10 validações aprovadas.

### Versão aprovada

V3 — Dark Business Intelligence.

### Arquivos

data/processed/geospatial/visuals/
executive_presence_map_v3.png
executive_presence_map_v3.svg

### Script

scripts/build_executive_map.py

### Limitações

Os círculos representam pontos territoriais,
não coordenadas físicas dos estabelecimentos.

A presença registrada não constitui confirmação
independente de unidades em operação.

A autorização de reutilização dos dados comerciais
permanece pendente.

### Decisão

Encerrar os refinamentos visuais do mapa executivo
para o MVP e avançar para a representação municipal.

Pequenos ajustes estéticos poderão ser realizados
na etapa final de apresentação do projeto.

---

## DEC-041 — Aprovação do mapa estratégico municipal

**Data:** 10/12/2026

**Status:** Aprovada e implementada

### Objetivo

Representar a distribuição dos registros comerciais
da Chilli Beans em nível municipal, permitindo
identificar concentrações territoriais e áreas
que justificam investigação comercial.

### Identidade visual

Continuidade da identidade Dark Business Intelligence
estabelecida no mapa executivo estadual.

### Metodologia

- Utilização das geometrias oficiais do IBGE.
- Representação em pontos municipais representativos.
- Área dos círculos proporcional ao número de registros.
- Escala dos círculos: 12.
- Opacidade dos círculos: 80%.
- Exibição dos limites estaduais.
- Omissão das divisas municipais na escala nacional.
- Ranking dos seis municípios com mais registros.

### Resultados

- 5.571 territórios municipais analisados.
- 358 territórios com presença registrada.
- 5.213 territórios sem presença registrada.
- 769 registros comerciais representados.
- 6,43% de presença territorial.
- 54,90% da população brasileira reside em
  territórios com presença registrada.

### Validação

15 de 15 validações aprovadas.

### Versão aprovada

V1 — Além das capitais.

A primeira versão foi aprovada visualmente
e tecnicamente, sem necessidade de novas iterações.

### Arquivos

data/processed/geospatial/visuals/
strategic_presence_map_v1.png
strategic_presence_map_v1.svg

### Script

scripts/build_strategic_map.py

### Limitações

Os pontos representam territórios municipais,
não a localização física dos estabelecimentos.

A sobreposição de círculos em regiões metropolitanas
é uma limitação da representação em escala nacional.

Pequenos ajustes de espaçamento visual foram
considerados não impeditivos para o MVP.

A ausência de registros comerciais não caracteriza,
isoladamente, uma oportunidade de expansão.

### Decisões complementares

A representação por volume absoluto de registros
foi escolhida para o mapa estratégico municipal.

As perspectivas de perfil comercial predominante
e intensidade comercial por 100 mil habitantes
serão exploradas posteriormente no Power BI.

### Próxima etapa

Desenvolvimento da metodologia de identificação
e priorização de mercados para investigação
de oportunidades de expansão.

---

## DEC-042 — Diagnóstico do perfil comercial

**Data:** 10/12/2026

**Status:** Aprovada e implementada

### Objetivo

Compreender as características demográficas,
econômicas, regionais e comerciais dos territórios
com presença registrada da Chilli Beans.

### Universos analisados

- Brasil: 5.571 territórios.
- Com presença: 358 territórios.
- Sem presença: 5.213 territórios.
- Com lojas: 279 territórios.
- Com quiosques: 138 territórios.

Os universos de lojas e quiosques podem se sobrepor.

### Prioridades econômicas

1. Grupos B + C.
2. Grupo D.
3. Grupo A.

A priorização representa uma hipótese comercial
do projeto, não uma definição comprovada do
perfil de consumidores da marca.

Foram consideradas quantidades absolutas e
participações percentuais, preservando o universo
populacional original do indicador de renda.

### Principais descobertas

- População mediana dos territórios com presença:
  148.219 habitantes.

- População mediana dos territórios sem presença:
  10.657 habitantes.

- População mediana dos territórios com lojas:
  160.841 habitantes.

- População mediana dos territórios com quiosques:
  284.390 habitantes.

- Participação mediana municipal dos grupos B+C
  nos territórios com presença: 42,82%.

- Participação mediana municipal dos grupos B+C
  nos territórios sem presença: 26,79%.

- Índice mediano de atração comercial nos
  territórios com presença: 111.046,44.

- Intensidade comercial mediana nos territórios
  com presença: 0,84 registro por 100 mil habitantes.

- 359 territórios acima de 50 mil habitantes
  sem presença registrada.

- Maior território sem presença registrada:
  518.442 habitantes.

### Validações

- Base: 19/19.
- Resultados: 16/16.
- Total: 35/35.
- Seis arquivos exportados.
- 65 estatísticas descritivas.
- 15 perfis econômicos.

### Limitações

Os resultados representam associações descritivas,
não relações causais ou comprovação de demanda.

As referências temporais das fontes são distintas.

A presença registrada não comprova desempenho
financeiro ou situação operacional das unidades.

Os indicadores da REGIC representam referências
históricas de atração e hierarquia urbana.

### Decisão metodológica

Utilizar as características observadas nos
mercados atuais como referências comparativas.

Não estabelecer pesos, cortes obrigatórios ou
pontuações de expansão nesta etapa.

### Script

scripts/diagnose_commercial_profile.py

### Próxima etapa

Investigação exploratória de mercados e
identificação de evidências convergentes.

---

## DEC-043 — Garimpo de oportunidades comerciais

**Data:** 10/12/2026

**Status:** Aprovada e implementada

### Resultados

- 5.213 territórios sem presença investigados.
- Quatro perspectivas exploratórias.
- 60 posições analisadas.
- 46 municípios distintos identificados.
- 12 municípios em múltiplas perspectivas.
- Dois municípios em três perspectivas.
- Quatro exceções demográficas identificadas.
- 30/30 validações aprovadas.
- Cinco arquivos exportados.

### Destaques preliminares

Macapá/AP:

- 491.987 habitantes.
- 124.820 pessoas dos grupos B+C.
- Participação B+C de 28,37%.
- Índice de atração comercial de 383.765,93.
- Nenhum registro comercial municipal.
- Nenhum registro nos demais membros
  identificados do arranjo populacional.

Americana/SP:

- 248.392 habitantes.
- 147.679 pessoas dos grupos B+C.
- Participação B+C de 62,44%.
- Índice de atração comercial de 279.976,15.
- Nenhum registro comercial municipal.
- Um registro em outro membro identificado
  do arranjo populacional.

### Teses preliminares

Macapá representa uma hipótese de expansão
territorial, com possibilidade de alcançar
cobertura nas 27 unidades federativas.

Americana representa uma hipótese de expansão
regional, sustentada inicialmente por seus
indicadores econômicos e comerciais.

Nenhum dos municípios constitui uma
recomendação definitiva de abertura.

### Contexto territorial

A ausência de registros em um município
não implica ausência de presença regional.

Os arranjos populacionais identificados
serão utilizados como contexto complementar,
respeitando as limitações de cobertura da base.

### Incorporação da dimensão turística

Aprovada a inclusão do turismo como dimensão
complementar da inteligência de expansão.

A decisão decorre das características observadas
nos quatro menores territórios com presença:

- Fernando de Noronha/PE.
- Confins/MG.
- Tibau do Sul/RN.
- Cairu/BA.

Serão investigados:

- Destinos turísticos.
- Eventos e turismo de negócios.
- Circulação aeroportuária.
- Fluxos de visitantes não residentes.
- Infraestrutura comercial associada.

A relevância turística dos mercados candidatos
deverá ser verificada por fontes documentadas.

Não serão presumidos fluxos, volumes de
consumidores ou viabilidade comercial.

### Metodologia

A convergência entre perspectivas representa
um instrumento exploratório, não uma
pontuação definitiva de expansão.

Nenhum peso ou corte obrigatório foi definido.

### Script

scripts/explore_commercial_opportunities.py

### Próxima etapa

Construção da matriz comparativa de mercados
com base nas referências estatísticas observadas
nos territórios com presença comercial.

---

## DEC-044 — Matriz comparativa de mercados

**Data:** 10/12/2026

**Status:** Aprovada e implementada

### Resultados

- 5.213 mercados comparados.
- Seis indicadores classificados.
- Quatro faixas comparativas.
- Categoria separada para dados indisponíveis.
- Cinco perspectivas de investigação.
- 45 municípios distintos selecionados
  para investigação exploratória.
- Quatro mercados multidimensionais.
- 35/35 validações aprovadas.
- Quatro arquivos exportados.

### Auditoria econômica

A composição dos grupos A, B, C e D foi
reconciliada com as faixas originais de renda
nos municípios sem presença registrada.

As três prioridades econômicas foram
reconciliadas com os respectivos grupos.

Resultado: 7/7 validações aprovadas.

### Mercados multidimensionais

- Macapá/AP.
- Americana/SP.
- Bragança Paulista/SP.
- Barra Mansa/RJ.

### Metodologia

As faixas comparativas utilizam os quartis
dos mercados com presença registrada.

As perspectivas exploratórias utilizam
a mediana como referência comparativa.

Não foram atribuídos pesos ou pontuações
de viabilidade comercial.

Nenhum território foi excluído da matriz.

### Divergência entre fontes comerciais

Durante o desenvolvimento, foram identificadas
indicações de estabelecimentos da Chilli Beans
no Google em Macapá/AP e Americana/SP.

Esses municípios não apresentam registros
na captura do localizador oficial utilizada
pelo projeto.

A situação operacional dos estabelecimentos
não foi confirmada.

### Decisão de governança

Preservar a captura original e os resultados
derivados do localizador oficial.

Não incorporar registros de fontes externas
automaticamente à base comercial.

Registrar divergências em uma camada
complementar de verificação.

Ausência de registro na fonte oficial não
equivale à ausência comercial comprovada.

A hipótese de cobertura nacional 27/27
permanece condicionada à verificação.

### Script

scripts/build_market_comparison.py

### Próxima etapa

Investigação complementar de presença
comercial, infraestrutura e turismo.

---

## DEC-045 — Investigação do localizador alternativo

**Data:** 10/12/2026

**Status:** Investigação encerrada — inconclusiva

### Fonte investigada

https://loja.chillibeans.com.br/onde-comprar

### Objetivo

Investigar a possível existência de uma fonte
comercial complementar ao localizador utilizado
na captura original.

### Procedimentos

- Inspeção visual da interface.
- Análise das requisições Fetch/XHR.
- Busca pelo endpoint comercial conhecido.
- Inspeção dos erros no Console do navegador.

### Evidências

- Interface diferente do localizador original.
- Problemas de renderização.
- Falhas de resolução de domínio.
- Erros de requisição HTTP.
- Erros de execução JavaScript.
- Erro de interpretação de resposta JSON.
- Endpoint comercial conhecido não identificado
  nas requisições observadas.

### Limitações

Não foi possível comprovar:

- Existência de uma base comercial alternativa.
- Separação cadastral entre óticas e lojas.
- Descontinuação oficial da página.
- Causa específica da falha do localizador.

### Decisão

Não utilizar a página alternativa como fonte
de dados comerciais nesta versão do projeto.

Preservar a captura original de 769 registros.

Prosseguir com a investigação complementar
por meio de fontes comerciais independentes.

Nenhuma alteração nas bases processadas.

---

## DEC-046 — Ampliação dos ambientes comerciais

**Data:** 10/12/2026

**Status:** Aprovada

### Decisão

Incluir o comércio de rua como ambiente
comercial elegível para investigação
de oportunidades de expansão.

A análise não ficará restrita a shopping
centers, outlets e aeroportos.

### Modelo conceitual

Separar três dimensões comerciais:

- Formato físico da operação.
- Ambiente comercial.
- Segmento da operação.

Considerar estruturas compactas e operações
temporárias como possibilidades exploratórias.

### Limitações

A existência de determinado formato não
comprova sua disponibilidade comercial
como modelo de franquia.

A compatibilidade dos formatos com cada
ambiente deverá ser investigada.

### Impacto

Nenhuma alteração na captura original
ou nas bases comerciais processadas.

A decisão será aplicada à camada
complementar de inteligência comercial.

### Evidência complementar — Eco Chilli

Identificado formato modular Eco Chilli,
lançado em 2022, com estrutura produzida
a partir de plástico reciclado.

O modelo foi desenvolvido para alcançar
ambientes comerciais alternativos e
municípios de menor porte.

Em 2024, foram divulgadas aplicações
em ambientes turísticos, parques e
outros locais de lazer.

### Aplicação no projeto

Incluir o formato modular Eco Chilli
como hipótese complementar na investigação
de oportunidades comerciais.

Investigar ambientes alternativos,
independentemente da existência de
shopping centers convencionais.

### Limitações

As informações identificadas são
referentes aos anos de 2022 e 2024.

Não foram confirmados os valores atuais
de investimento, a disponibilidade do
modelo de franquia ou sua rentabilidade.

Não estabelecer cortes populacionais
obrigatórios com base nas reportagens.

### Fontes complementares

Recicla Sampa — 18/04/2022
https://www.reciclasampa.com.br/artigo/chilli-beans-inaugura-loja-feita-de-plastico-reciclado-em-sp

Mercado&Consumo — 29/06/2024
https://mercadoeconsumo.com.br/29/06/2024/noticias/novos-parceiros-expansao-e-posicionamento-motivam-expositores-na-abf-expo-2024/

---

## DEC-047 — Infraestrutura local de automação

- Data: 2026-12-10
- Status: Aprovada e implementada

### Contexto

O projeto necessita de uma camada de automação
para investigação comercial, integração de fontes
externas e utilização de inteligência artificial
generativa.

### Decisão

Utilizar o n8n em ambiente local, executado por
meio do Docker Desktop com backend WSL 2 e
orquestração via Docker Compose.

### Configuração

- Docker: 29.10.1
- Docker Compose: 5.8.1
- n8n: 3.5.5
- Banco de dados: SQLite
- Contêiner: chilli-n8n
- Volume: automation_n8n_data
- Porta: 5678
- Acesso restrito ao localhost
- Fuso horário: America/Sao_Paulo
- Configuração: automation/compose.yaml

### Justificativa

- Isolamento do ambiente de automação.
- Reprodutibilidade da configuração.
- Persistência dos dados.
- Separação entre processamento Python e automação.
- Redução da complexidade inicial do MVP.
- Ausência de necessidade de hospedagem externa.

### Validação

- Execução bem-sucedida do contêiner hello-world.
- Validação sintática do Docker Compose.
- Inicialização do n8n.
- Criação da conta proprietária.
- Criação do primeiro workflow.
- Validação de seis campos estruturados.
- Confirmação do salvamento automático.
- Preservação do workflow após reinicialização.
- Nova execução bem-sucedida.

### Limitações

O ambiente destina-se ao desenvolvimento local,
não à operação em produção.

O executor Python interno não está disponível
no contêiner.

O modo interno de execução de tarefas apresenta
aviso de descontinuação futura.

A configuração de executores externos será
avaliada conforme a necessidade do projeto.

A persistência foi testada após reinicialização,
mas não após recriação completa do contêiner.

### Resultado

Infraestrutura local operacional e disponível
para construção dos workflows de inteligência
comercial.

---

## DEC-048 - Implementação da automação de investigação comercial

Data: 2026-12-10

### Contexto

A investigação de mercados sem registros na base comercial
original identificou a necessidade de consultar evidências
externas antes de caracterizar possíveis oportunidades
de expansão.

A ausência de registros na fonte original não representa,
necessariamente, ausência de operações comerciais.

### Arquitetura implementada

Foi desenvolvido um workflow local no n8n, denominado
CHILLI | 01 - Market Research, composto pelas seguintes etapas:

- Manual Trigger: início manual da investigação.
- Market Input: identificação territorial e indicadores
  municipais provenientes da base analítica.
- Evidence Search: pesquisa de evidências públicas via
  API da Tavily.
- Evidence Analysis: interpretação estruturada das
  evidências por inteligência artificial generativa.
- Evidence Validation: validação determinística dos
  resultados utilizando JavaScript.

### Decisão tecnológica

A pesquisa de evidências e a interpretação por inteligência
artificial foram separadas em componentes independentes.

A Tavily é responsável pela recuperação das fontes externas.

O Gemini é responsável pela interpretação, classificação
e identificação de hipóteses comerciais.

O modelo utilizado na última execução validada foi
gemini-3.1-flash-lite.

Essa arquitetura permite substituir componentes futuramente
sem necessariamente reconstruir todo o workflow.

### Governança da inteligência artificial

Foram estabelecidos os seguintes princípios:

- Utilizar exclusivamente as evidências fornecidas.
- Preservar a identidade territorial investigada.
- Não alterar os registros da base comercial original.
- Diferenciar evidências, indícios e hipóteses.
- Não interpretar relevância da pesquisa como
  confiabilidade da fonte.
- Não confirmar autonomamente operações comerciais.
- Preservar a rastreabilidade das fontes.
- Minimizar a exposição de dados pessoais.
- Exigir validação humana antes da publicação.

Princípio orientador:

A IA interpreta.
O código verifica.
O humano decide.

### Validação determinística

Foi implementado o Evidence Validation V1.0 para verificar:

- Integridade estrutural do JSON.
- Identidade municipal.
- Preservação dos registros comerciais.
- Correspondência dos identificadores das evidências.
- Consistência das classificações e respectivas contagens.
- Rastreabilidade das operações candidatas.
- Reconstrução das URLs a partir das fontes originais.
- Governança e obrigatoriedade de validação humana.

Também foram implementados alertas relacionados à
classificação comercial, força das evidências, referências
temporais e possível exposição de informações pessoais.

### Evolução para Evidence Validation V1.1

Durante os testes, foi identificada uma variação linguística
na classificação de relevância produzida pelo modelo:

- Valor recebido: inconclusiva.
- Valor padronizado: inconclusivo.

Foi implementada uma normalização controlada para tratar
essa equivalência sem modificar o significado da classificação.

A transformação permanece registrada na saída da validação,
preservando a rastreabilidade do valor original.

Os critérios de integridade territorial e comercial
não foram flexibilizados.

### Resultados dos testes

Macapá - AP:

- Versão do validador: 1.0.
- Evidências recebidas: 5.
- Verificações aprovadas: 21 de 21.
- Falhas: 0.
- Ressalvas: 5.
- Resultado: aprovado_com_ressalvas.

Bragança Paulista - SP:

- Versão do validador: 1.1.
- Evidências recebidas: 5.
- Verificações aprovadas: 19 de 19.
- Falhas: 0.
- Ressalvas: 2.
- Normalizações registradas: 1.
- Resultado: aprovado_com_ressalvas.

Durante os testes, o validador também identificou uma
inconsistência de UF na entrada municipal e inconsistências
na classificação de relevância.

Esses resultados demonstram o funcionamento dos mecanismos
de validação nos cenários testados, sem representar uma
validação universal da automação.

### Limitações

A aprovação técnica não confirma a existência, quantidade,
formato ou funcionamento atual das operações comerciais.

A qualidade das análises permanece condicionada à qualidade,
atualidade e abrangência das evidências recuperadas.

A minimização de dados pessoais por padrões textuais não
garante a remoção integral de informações pessoais.

As investigações permanecem sujeitas à revisão humana.

### Decisão de escopo

O Evidence Validation V1.1 foi considerado suficiente
para a continuidade do MVP.

Novos refinamentos serão avaliados conforme necessidades
identificadas durante as próximas investigações.

### Próxima etapa

Implementar a persistência estruturada dos resultados,
preservando o histórico das investigações e preparando
a integração com o ambiente analítico.

A base comercial original permanecerá independente
das evidências externas. 

---

---

## DEC-049 - Persistência e consolidação das investigações comerciais

**Data:** 11/12/2026  
**Status:** Implementado e validado em reprodução histórica.

### Contexto

Após a implementação da pesquisa de evidências com
Tavily, interpretação com Gemini e validação
determinística em JavaScript, tornou-se necessário
estabelecer uma estrutura de armazenamento persistente
e consolidação analítica das investigações comerciais.

### Decisão

Adotar uma arquitetura complementar baseada em JSON e CSV.

- JSON: preservação detalhada e histórica das investigações.
- CSV: consolidação estruturada para análise comercial,
  integração territorial e utilização no Power BI.

Os arquivos originais permanecem separados da base
comercial capturada no localizador da Chilli Beans.

### Infraestrutura de armazenamento

Foi estabelecido um volume compartilhado entre o
container Docker do n8n e o projeto local.

Diretório no container:

`/files/market_research/`

Diretório no projeto:

`data/raw/market_research/`

Os resultados são organizados em:

- `accepted/`: investigações aprovadas tecnicamente
  ou aprovadas com ressalvas.
- `rejected/`: investigações reprovadas na validação
  técnica.

A aceitação técnica não representa confirmação
operacional ou autorização para publicação.

### Evolução do workflow

Foram adicionados três novos nós ao workflow
CHILLI | 01 - Market Research.

#### Evidence Preparation — V1

Responsável por:

- Organizar o documento de investigação.
- Gerar um identificador baseado no código IBGE
  e no timestamp original da validação.
- Determinar o destino de armazenamento.
- Identificar reproduções históricas.
- Preservar os metadados da investigação.
- Manter a obrigatoriedade de validação humana.
- Bloquear a liberação automática para publicação.

#### Evidence Serialization

Responsável por converter o conteúdo JSON textual
em arquivo binário, preservando o nome dinâmico
da investigação.

#### Evidence Storage

Responsável pela gravação do arquivo no diretório
compartilhado entre o container e o projeto local.

### Consolidação analítica

Foi implementado o script:

`scripts/consolidate_market_research.py`

O script processa os documentos JSON aceitos e
reconstrói três tabelas analíticas relacionadas:

1. `market_investigations.csv`
2. `market_candidate_operations.csv`
3. `market_evidence_assessments.csv`

Diretório de saída:

`data/processed/market_research/`

A estrutura preserva o histórico das investigações
e utiliza identificadores compostos para evitar
colisões entre operações e evidências de diferentes
execuções.

Os relacionamentos são estabelecidos por:

- `investigation_id`: relacionamento entre investigações,
  operações candidatas e evidências.
- `ibge_code`: integração com a inteligência territorial.

Os documentos JSON originais não são modificados
durante a consolidação.

### Governança e minimização de dados

Os resultados produzidos pela inteligência artificial
permanecem sujeitos à validação humana.

Endereços detalhados e campos específicos de contato
não integram a estrutura dos CSVs.

Justificativas e contextos temporais em texto livre
permanecem no JSON até revisão humana.

As URLs individuais das evidências não são atribuídas
quando não existe correspondência explícita no
documento original.

Os CSVs são destinados ao uso analítico interno
e não representam conteúdo liberado para publicação.

A minimização de dados não substitui uma revisão
humana de privacidade e conteúdo.

### Resultados da validação

Foi utilizada uma reprodução histórica da investigação
de Bragança Paulista — SP.

Código IBGE: 3507605.

Resultados observados:

- Arquivos JSON processados: 1
- Investigações consolidadas: 1
- Municípios investigados: 1
- Operações candidatas: 1
- Evidências consolidadas: 5
- Reproduções históricas: 1
- Validações finais aprovadas: 10/10
- Arquivos CSV gerados: 3
- Tamanho do JSON armazenado: 7.532 bytes

A persistência do arquivo foi confirmada no Windows,
assim como sua leitura e interpretação pelo Python.

### Limitações atuais

- A persistência e a consolidação foram testadas
  utilizando uma reprodução histórica.
- O fluxo integral de uma nova investigação ainda
  precisa ser validado.
- O armazenamento de resultados reprovados ainda
  não foi testado de ponta a ponta.
- A consolidação de múltiplas investigações ainda
  precisa ser verificada.
- O modo de reprodução histórica está configurado
  manualmente no Evidence Preparation.
- Operações candidatas não representam unidades
  comerciais com funcionamento confirmado.
- A integração com o Power BI permanece pendente.

### Próxima etapa

Realizar uma nova investigação comercial completa,
desativando o modo de reprodução histórica e
removendo os dados fixados utilizados nos testes.

Validar a execução integral do workflow, a persistência
do novo documento e a acumulação do histórico nos CSVs.

### Princípio metodológico

A IA interpreta.
O código verifica.
O humano decide.

---

### DEC-050 - Integração da validação humana à inteligência comercial

**Data:** 11/12/2026

**Status:** Implementado e validado tecnicamente.

#### Contexto

As investigações automatizadas identificaram indícios de
presença comercial em municípios sem registros na captura
original do localizador da Chilli Beans.

A revisão humana foi incorporada como uma camada independente,
permitindo corroborar evidências, revisar classificações e
identificar operações adicionais.

#### Decisão

Preservar os resultados originais da inteligência artificial
e integrar as revisões humanas por meio de identificadores
rastreáveis, sem sobrescrever as fontes originais.

A integração foi implementada no script:

scripts/integrate_human_validation.py

#### Resultados do piloto

- 4 investigações automatizadas.
- 4 revisões municipais.
- 20 evidências automatizadas.
- 10 evidências humanas.
- 3 municípios com presença corroborada documentalmente.
- 1 município com presença não localizada.
- 3 operações candidatas da IA vinculadas à revisão humana.
- 1 operação candidata adicional identificada por revisão humana.
- 4 operações candidatas documentadas.
- 33 de 33 validações técnicas aprovadas.

#### Arquivos analíticos gerados

- validated_market_intelligence.csv
- validated_commercial_operations.csv
- validated_human_evidence.csv

#### Governança e limitações

- Preservação da captura comercial original.
- Separação entre evidências automatizadas e humanas.
- Rastreabilidade das classificações e reclassificações.
- Presença documental não equivale à confirmação operacional.
- Ausência de evidências não comprova inexistência comercial.
- Resultados do piloto não representam uma avaliação
  estatística da precisão da inteligência artificial.
- Publicação automática permanece bloqueada.
- A implementação V1 contempla as classificações utilizadas
  no piloto, podendo ser ampliada conforme novas necessidades.

#### Conclusão

A inteligência artificial atua como instrumento de investigação
e organização de evidências, enquanto a revisão humana
complementa e qualifica a interpretação comercial.

A integração estabelece uma base rastreável para a tomada
de decisões estratégicas de expansão.

---

### DEC-051 - Matriz estratégica nacional de expansão

**Data:** 11/12/2026

**Status:** Implementado e validado tecnicamente.

#### Decisão

Construir uma matriz estratégica nacional contemplando
os 5.571 municípios da base territorial, reutilizando
os indicadores e referências comerciais existentes.

A estratégia foi organizada em três frentes independentes:

1. Novos mercados.
2. Expansão complementar.
3. Evolução de formatos.

As frentes podem apresentar sobreposição, sem necessidade
de classificação mutuamente exclusiva.

#### Metodologia

Novos mercados:

- Participação no conjunto exploratório original.
- Ausência de registros na captura comercial.
- Consideração das conclusões da investigação externa,
  quando disponíveis.

Expansão complementar:

- Volume econômico prioritário igual ou superior à mediana.
- População ou atração regional igual ou superior à mediana.
- Intensidade comercial inferior à mediana.
- Inclusão separada de mercados com presença documental
  externa e inventário comercial ainda não estabelecido.

Evolução de formatos:

- Presença de quiosques na captura original.
- Volume econômico prioritário igual ou superior à mediana.
- População ou atração regional igual ou superior à mediana.

As referências foram obtidas a partir dos municípios
com registros comerciais na captura original.

#### Implementação

Script:

scripts/build_expansion_strategy.py

Arquivo analítico:

data/processed/municipal_expansion_strategy.csv

#### Resultados

- 5.571 municípios analisados.
- 116 variáveis na matriz estratégica.
- 769 registros comerciais originais preservados.
- 45 municípios no conjunto exploratório original.
- 3 municípios redirecionados por evidências externas.

Frente 01 - Novos mercados:

- 42 municípios candidatos.

Frente 02 - Expansão complementar:

- 142 municípios candidatos.
- 139 por intensidade comercial comparativa.
- 3 por evidências externas.

Frente 03 - Evolução de formatos:

- 101 municípios candidatos.
- 31 sem registros classificados como loja.

Consolidação:

- 206 municípios candidatos distintos.
- 127 municípios em uma frente.
- 79 municípios em duas frentes.
- Nenhum município em três frentes.
- 5.365 municípios fora dos recortes exploratórios.
- 4 revisões humanas integradas.
- 42 de 42 validações técnicas aprovadas.

#### Limitações

- Os critérios são filtros exploratórios, não modelos
  preditivos de viabilidade comercial.
- As medianas representam referências observadas,
  não limites comerciais comprovados.
- Ausência de registros não comprova ausência operacional.
- Intensidade comercial não comprova saturação de mercado.
- Ausência de registros de loja não comprova inexistência
  desse formato no município.
- Não foram realizadas recomendações de abertura
  ou conversão de operações.
- Publicação automática permanece bloqueada.

#### Encerramento do escopo analítico do MVP

Não serão realizadas novas pesquisas automatizadas
ou incorporadas novas fontes de dados nesta versão.

A matriz estratégica estabelece a base para a construção
do dashboard, comunicação dos resultados e apresentação
do estudo de inteligência comercial.

---

## DEC-052 — Construção e validação do dashboard comercial

**Data:** 11/12/2026
**Status:** Aprovado

### Decisão

Consolidar os resultados do projeto em um dashboard
Power BI estruturado em três páginas complementares.

### Estrutura

1. Visão Executiva — Expansão inteligente.
   - 769 registros comerciais.
   - 5.571 municípios analisados.
   - 358 municípios com registros comerciais.
   - Cobertura de 26 das 27 unidades federativas.
   - Indicadores nacionais estáticos.

2. Inteligência de Expansão — Onde crescer?
   - 206 mercados candidatos à investigação.
   - 42 candidatos a novos mercados.
   - 142 candidatos à expansão complementar.
   - 101 candidatos à evolução de formatos.
   - Indicadores e tabela com interação por UF.
   - Mapa de presença comercial nacional estático.
   - Possibilidade de sobreposição das frentes estratégicas.

3. Inteligência Artificial — Além dos dados.
   - 4 municípios investigados no estudo piloto.
   - 3 candidatos comerciais identificados pela IA.
   - 4 candidatos documentados após revisão humana.
   - 10 evidências humanas registradas.
   - 1 candidato adicional identificado pela revisão humana.
   - Indicadores dinâmicos por município investigado.

### Validação

As três páginas foram submetidas a testes visuais
e funcionais no Power BI Desktop.

Foram verificadas a apresentação dos indicadores,
as interações entre os elementos visuais e a
preservação dos mapas nacionais.

### Governança

O arquivo PBIX permanece armazenado localmente,
sem inclusão no repositório Git.

O tema visual e o script de geração dos mapas
integram os componentes versionáveis do projeto.

A disponibilização pública do dashboard completo
depende da revisão dos dados incorporados.

### Limitações

Os mercados candidatos representam hipóteses de
investigação comercial, não recomendações definitivas
de abertura ou conversão de unidades.

As evidências documentais não confirmam o
funcionamento atual das operações identificadas.

### Resultado

Dashboard do MVP concluído e aprovado nos testes
funcionais realizados, integrando inteligência
territorial, estratégia comercial, automação,
inteligência artificial e validação humana.

---

## DEC-053 — Revisão técnica pós-MVP

**Data:** 14/12/2026

**Status:** Aprovado, com aprimoramentos em implementação e validação.

### Contexto

Após a conclusão do MVP e a disponibilização pública
do repositório, o projeto foi submetido a uma avaliação
técnica externa.

A avaliação reconheceu aspectos relacionados à
rastreabilidade, governança, validação humana,
documentação metodológica e transparência sobre
as limitações do estudo.

Também foram identificadas oportunidades de melhoria
na documentação, reprodutibilidade e qualidade
dos testes automatizados.

### Pontos identificados

1. Ausência de instruções suficientes para execução
   do projeto após a clonagem do repositório.

2. Ausência de uma amostra fictícia que permitisse
   experimentar a metodologia sem as bases originais.

3. Necessidade de apresentar no README um resumo
   dos critérios de classificação estratégica.

4. Necessidade de utilizar linguagem proporcional
   à dimensão reduzida do estudo piloto de IA.

5. Divergências entre a estrutura apresentada no README
   e os diretórios efetivamente versionados.

6. Codificação inadequada do arquivo requirements.txt
   para sua distribuição como arquivo textual.

7. Cobertura insuficiente dos comportamentos das regras
   comerciais e estratégicas pelos testes existentes.

8. Necessidade de explicitar no README a situação
   da autorização de reutilização das informações
   do localizador comercial.

### Decisão

Realizar uma etapa de aprimoramento técnico após
a conclusão do MVP, sem ampliar o escopo analítico
original do estudo.

A revisão foi organizada nos seguintes eixos:

- Documentação e transparência metodológica.
- Reprodutibilidade de componentes selecionados.
- Compartilhamento das regras de negócio.
- Preservação dos resultados nacionais.
- Qualidade dos testes automatizados.
- Governança das fontes comerciais.

### Preservação do escopo

A revisão técnica não contempla:

- Novas coletas comerciais.
- Novas pesquisas automatizadas de mercado.
- Alteração dos critérios estratégicos originais.
- Inclusão de novos indicadores comerciais.
- Alteração dos resultados apresentados no dashboard.
- Reclassificação dos mercados candidatos nacionais.

### Adequação da codificação

O arquivo requirements.txt foi convertido de UTF-16
para UTF-8 sem BOM.

A adequação foi realizada sem alteração intencional
das dependências declaradas.

Foram executadas verificações de instalação simulada
das dependências e de consistência do ambiente Python.

O comando pip check não identificou dependências
incompatíveis no ambiente utilizado.

### Referências de versionamento

| Commit | Descrição |
|---|---|
| `0450977` | fix: encode requirements file as UTF-8 |
| `74b49fb` | docs: improve methodology transparency and repository documentation |

### Governança

A autorização expressa da Chilli Beans para reutilização
das informações do localizador permanece não confirmada.

A situação foi explicitada no README principal,
preservando as decisões anteriores relacionadas
à proteção e distribuição dos dados comerciais.

Uma consulta à marca permanece prevista.

### Resultado esperado

Aprimorar a capacidade de avaliação técnica do projeto
por terceiros, preservando sua identidade, metodologia,
resultados originais e limitações comerciais.

---

## DEC-054 — Demonstração reproduzível com dados sintéticos

**Data:** 14/12/2026

**Status:** Implementado e validado localmente.

### Contexto

As bases originais e processadas utilizadas no estudo
nacional não integram a distribuição pública
do repositório.

Consequentemente, a clonagem do projeto não permite,
isoladamente, reproduzir integralmente o pipeline
analítico nacional.

A ausência dessas bases limita a possibilidade
de terceiros experimentarem os componentes
da metodologia.

### Alternativas consideradas

1. Disponibilizar apenas instruções conceituais
   sobre a metodologia.

2. Desenvolver uma demonstração independente,
   reproduzindo separadamente as regras comerciais
   e estratégicas.

3. Desenvolver uma demonstração com dados fictícios,
   reutilizando funções dos módulos empregados
   no processamento analítico original.

### Decisão

Adotar a terceira alternativa.

A demonstração deve permitir a execução de componentes
selecionados da metodologia sem distribuir informações
comerciais individuais ou exigir acesso às fontes
originais utilizadas no estudo nacional.

A implementação deve evitar a duplicação desnecessária
das regras de negócio.

### Estrutura da demonstração

Arquivos de entrada:

- examples/synthetic/municipalities.csv
- examples/synthetic/commercial_records.json
- examples/synthetic/strategic_scenarios.json

Documentação:

- examples/synthetic/README.md

Script de execução:

- scripts/run_demo.py

### Natureza dos dados

Todos os municípios, identificadores, registros
comerciais, indicadores e evidências utilizados
na demonstração são fictícios.

Os identificadores iniciados por SYN não correspondem
a códigos oficiais do IBGE.

As siglas das unidades federativas brasileiras são
utilizadas exclusivamente para exercitar as funções
de normalização territorial.

Nenhum registro original do localizador da Chilli Beans
foi utilizado na construção da amostra.

### Escopo funcional

A demonstração contempla:

- Carregamento das bases sintéticas.
- Normalização textual e territorial.
- Classificação dos formatos comerciais.
- Geração de identificadores e assinaturas.
- Auditoria de possíveis duplicidades.
- Associação dos registros aos municípios.
- Agregação comercial.
- Construção dos indicadores municipais.
- Classificação estratégica.
- Revisão externa simulada.
- Validação dos resultados.

### Referências estratégicas

Foram consideradas duas possibilidades para
a classificação estratégica sintética:

1. Calcular referências comparativas a partir
   dos seis municípios fictícios.

2. Utilizar referências comparativas fixas,
   desenvolvidas para exercitar comportamentos
   específicos das regras estratégicas.

Foi adotada a segunda alternativa.

A utilização de referências fixas permite construir
cenários controlados e verificar os resultados
esperados de cada regra.

| Indicador | Referência sintética |
|---|---:|
| População municipal | 150.000 |
| Volume econômico prioritário | 60.000 |
| Concentração econômica prioritária | 40,00% |
| Volume econômico secundário | 5.000 |
| Índice de atração regional de vestuário e calçados | 100.000 |
| Registros comerciais por 100 mil habitantes | 1,00 |

As referências não correspondem às medianas nacionais
e não possuem validade comercial ou estatística.

As visões comparativas também são fornecidas
como entradas controladas.

Os percentuais econômicos sintéticos não são
calculados a partir da população municipal simulada.

### Resultados comerciais

| Indicador | Resultado |
|---|---:|
| Municípios | 6 |
| População total | 805.000 |
| Registros comerciais | 7 |
| Lojas | 3 |
| Quiosques | 3 |
| Formatos não identificados | 1 |
| Municípios com registros | 4 |
| Municípios sem registros | 2 |
| Cobertura municipal | 66,67% |
| População em municípios com registros | 660.000 |
| Percentual populacional em municípios com registros | 81,99% |

### Resultados estratégicos iniciais

| Município fictício | Novos mercados | Expansão complementar | Evolução de formatos |
|---|---|---|---|
| Vila Aurora | Não | Não | Sim |
| Nova Horizonte | Não | Sim | Não |
| Vale das Flores | Não | Sim | Sim |
| Serra Cristal | Sim | Não | Não |
| Porto Solar | Não | Não | Não |
| Campo das Águas | Não | Não | Não |

Consolidação:

- 4 mercados candidatos distintos.
- 1 candidato a novos mercados.
- 2 candidatos à expansão complementar.
- 2 candidatos à evolução de formatos.
- 1 município com sobreposição de frentes.
- 2 municípios fora dos recortes exploratórios.

### Revisão externa simulada

Foi desenvolvido um cenário controlado de revisão
externa para o município fictício de Serra Cristal.

A incorporação de uma evidência documental fictícia
redireciona o município da frente de novos mercados
para a frente de expansão complementar.

A revisão preserva:

- A quantidade original de registros comerciais.
- A intensidade comercial original.
- A ausência de confirmação operacional.
- A ausência de recomendação de abertura.
- O bloqueio de publicação pela classificação.

| Indicador | Antes | Depois |
|---|---:|---:|
| Mercados candidatos distintos | 4 | 4 |
| Novos mercados | 1 | 0 |
| Expansões complementares | 2 | 3 |
| Evoluções de formatos | 2 | 2 |
| Registros originais de Serra Cristal | 0 | 0 |

O cenário não representa uma pesquisa real
ou uma execução das automações de IA.

### Validação

A versão inicial da demonstração apresentou
28 de 28 validações internas aprovadas.

Após a integração da classificação estratégica
e da revisão externa simulada, a demonstração
passou a apresentar:

- 28 validações comerciais.
- 21 validações estratégicas.
- 49 de 49 validações internas aprovadas.

### Requisitos de execução

A demonstração utiliza exclusivamente recursos
da biblioteca padrão do Python.

Não requer:

- Instalação das dependências do pipeline nacional.
- Credenciais de serviços externos.
- Docker.
- n8n.
- Power BI.
- Bases originais ou processadas do estudo nacional.

Comando de execução:

```bash
python scripts/run_demo.py
```

### Referências de versionamento

| Commit | Descrição |
|---|---|
| `7b8e733` | feat: add reproducible synthetic commercial intelligence demo |
| `d4ec6c0` | feat: integrate shared strategic rules into synthetic demo |

### Limitações

A demonstração não reproduz integralmente
o pipeline analítico nacional.

As referências estratégicas e as visões comparativas
são fornecidas como cenários controlados.

Não são executadas pesquisas externas, automações
de inteligência artificial, integrações geoespaciais
ou construção do dashboard.

A execução local foi validada.

A execução em uma clonagem limpa do repositório
permanece pendente de verificação.

---

## DEC-055 — Compartilhamento das regras estratégicas e comerciais

**Data:** 14/12/2026

**Status:** Implementado e validado tecnicamente.

### Contexto

A construção da demonstração sintética identificou
a necessidade de reutilizar as regras comerciais
e estratégicas do processamento nacional.

A manutenção de implementações paralelas poderia
introduzir divergências entre os resultados
da demonstração e o comportamento dos módulos
utilizados no estudo original.

### Decisão

Compartilhar funções de produção entre o pipeline
nacional e a demonstração sintética.

As refatorações devem preservar os critérios
metodológicos e os resultados nacionais existentes.

### Compartilhamento das regras estratégicas

As funções de classificação estratégica foram
extraídas do script:

scripts/build_expansion_strategy.py

Para o módulo:

scripts/strategic_rules.py

O módulo compartilhado contempla:

- Conversão e tratamento de valores numéricos.
- Conversão de valores booleanos.
- Tratamento de informações ausentes.
- Comparações com referências estratégicas.
- Classificação de novos mercados.
- Classificação de expansão complementar.
- Classificação de evolução de formatos.
- Identificação de sobreposição de frentes.
- Integração do contexto de evidências externas.
- Preservação dos campos comerciais originais.
- Indicadores de governança da classificação.

A função classify_market passou a ser utilizada
pelo processamento nacional e pela demonstração.

O script nacional permaneceu responsável
pela orquestração do processamento integral,
carregamento das bases e geração dos resultados.

Foi preservada a separação entre a classificação
estratégica e a avaliação de viabilidade comercial.

### Compartilhamento das regras comerciais

O módulo:

scripts/build_commercial_indicators.py

Foi ajustado para permitir o compartilhamento
das funções de agregação comercial e construção
dos indicadores municipais.

A função aggregate_commercial_records passou
a aceitar explicitamente a referência temporal
esperada para os registros comerciais.

A função build_indicators passou a aceitar
explicitamente a referência temporal utilizada
na construção dos indicadores.

O processamento nacional mantém como referência
padrão a data de captura original:

2026-12-09

A demonstração sintética utiliza None como
referência temporal, evitando atribuir uma
data real de coleta aos registros fictícios.

A implementação preserva as verificações de:

- Compatibilidade da referência temporal.
- Associação municipal dos registros.
- Validade dos códigos municipais.
- Formatos comerciais reconhecidos.
- Agregação por município e formato.
- Consistência dos indicadores populacionais.
- Consistência dos percentuais comerciais.

A demonstração deixou de manter uma implementação
paralela da agregação comercial.

### Arquitetura resultante

| Módulo compartilhado | Responsabilidade |
|---|---|
| normalization.py | Normalização textual e territorial e classificação de formatos. |
| identifiers.py | Geração de chaves e assinaturas comerciais. |
| validation.py | Auditoria de registros e possíveis duplicidades. |
| build_commercial_indicators.py | Agregação comercial, indicadores e validações. |
| strategic_rules.py | Classificação estratégica. |

A orquestração permanece separada conforme
a finalidade de cada processamento.

```mermaid
flowchart TD
    A["Bases originais"]
    B["Bases sintéticas"]
    C["Normalização e identificação"]
    D["Indicadores comerciais compartilhados"]
    E["Regras estratégicas compartilhadas"]
    F["Resultados nacionais"]
    G["Resultados sintéticos"]

    A --> C
    B --> C
    C --> D --> E
    E --> F
    E --> G

    classDef destaque fill:#FF002B,color:#FFFFFF,stroke:#FF002B
    classDef etapa fill:#242424,color:#FFFFFF,stroke:#666666

    class D,E destaque
    class A,B,C,F,G etapa
```

### Referências de versionamento

| Commit | Descrição |
|---|---|
| `446b56a` | refactor: extract shared strategic rules and preserve national results |
| `d7a2489` | refactor: share commercial aggregation between national pipeline and demo |

### Validação

Após as refatorações, foram executados:

- Processamento nacional dos indicadores comerciais.
- Processamento nacional da matriz estratégica.
- Demonstração com dados sintéticos.
- Verificações de regressão por SHA-256.

Resultados:

- 25 de 25 validações dos indicadores comerciais.
- 42 de 42 validações da matriz estratégica.
- 49 de 49 validações da demonstração sintética.

### Limitações

O compartilhamento das funções não implica
que a demonstração execute todas as etapas
do processamento nacional.

As referências comparativas e as visões
estratégicas permanecem controladas na
demonstração sintética.

### Resultado

Redução da duplicação das regras de negócio,
preservando a separação entre os dados originais
e os dados fictícios.

A arquitetura permite avaliar componentes
da metodologia sem distribuir as bases
comerciais individuais.

---

## DEC-056 — Regressão e preservação dos resultados nacionais

**Data:** 14/12/2026

**Status:** Implementado e validado tecnicamente.

### Contexto

As refatorações realizadas para compartilhar
as regras comerciais e estratégicas poderiam
introduzir alterações não intencionais nos
resultados analíticos nacionais.

A preservação das contagens agregadas, isoladamente,
não seria suficiente para assegurar a igualdade
dos arquivos analíticos produzidos.

### Decisão

Realizar verificações de regressão utilizando
comparações de conteúdo por SHA-256.

O objetivo é verificar se os arquivos nacionais
produzidos pelas implementações anteriores e
refatoradas permanecem idênticos byte a byte.

### Arquivos avaliados

- data/processed/municipal_commercial_intelligence.csv
- data/processed/municipal_expansion_strategy.csv

### Regressão das regras estratégicas

Após a extração das regras estratégicas,
foi executada uma comparação entre a implementação
original e a implementação refatorada.

A versão original do script foi recuperada
temporariamente a partir do histórico Git.

Foram realizadas as seguintes etapas:

1. Preservação temporária do arquivo analítico
   produzido pela implementação refatorada.

2. Recuperação da implementação original
   a partir do histórico versionado.

3. Execução da implementação original.

4. Comparação dos arquivos produzidos.

5. Restauração do arquivo analítico refatorado.

6. Remoção do script temporário de regressão.

A implementação original e a implementação
refatorada produziram arquivos com o mesmo
hash SHA-256.

### Regressão das regras comerciais

Antes da refatoração da agregação comercial,
foram registrados os hashes SHA-256 das bases
de indicadores comerciais e da matriz estratégica.

Após a refatoração, foram executados novamente
os dois processamentos nacionais.

Os hashes obtidos permaneceram idênticos
aos valores registrados anteriormente.

### Registro de integridade

Arquivo:

data/processed/municipal_commercial_intelligence.csv

SHA-256:

```text
9CC08F33EAF870A6CFC2EE5B7EBF7EFBC60002108AA937284B23D9D1558864FE
```

Arquivo:

data/processed/municipal_expansion_strategy.csv

SHA-256:

```text
7A3546A0E0038E3F920D1AB0551B3C0C5489B6AE991120FAC9967E458A1FD202
```

### Resultados estruturais

| Base | Registros | Variáveis | Validações |
|---|---:|---:|---:|
| Indicadores comerciais municipais | 5.571 | 56 | 25/25 |
| Matriz estratégica nacional | 5.571 | 116 | 42/42 |

### Preservação dos resultados comerciais

Permaneceram preservados:

- 769 registros comerciais originais.
- 481 registros classificados como lojas.
- 245 registros classificados como quiosques.
- 43 registros com formato não identificado.
- 358 municípios com registros comerciais.
- 5.213 municípios sem registros comerciais.
- 206 mercados candidatos distintos.
- 42 candidatos a novos mercados.
- 142 candidatos à expansão complementar.
- 101 candidatos à evolução de formatos.
- 79 municípios com sobreposição de frentes.

### Referências de versionamento

| Commit | Descrição |
|---|---|
| `446b56a` | refactor: extract shared strategic rules and preserve national results |
| `d7a2489` | refactor: share commercial aggregation between national pipeline and demo |

### Governança

Os arquivos analíticos nacionais permanecem
armazenados no ambiente local.

O registro dos hashes documenta as verificações
de integridade realizadas sem disponibilizar
as bases comerciais individuais.

### Limitações

A igualdade dos hashes comprova a igualdade
dos arquivos nas comparações realizadas.

Essa verificação não comprova:

- Correção absoluta da metodologia original.
- Validade comercial dos mercados candidatos.
- Ausência de defeitos em todos os cenários possíveis.
- Reprodutibilidade integral em outros ambientes.
- Segurança de todos os componentes do projeto.

Os hashes correspondem aos arquivos específicos
produzidos durante as verificações locais.

### Resultado

As duas bases analíticas nacionais permaneceram
idênticas byte a byte nas comparações realizadas.

As refatorações não alteraram os resultados
comerciais originais do MVP.

---

## DEC-057 — Reestruturação e ampliação dos testes automatizados

**Data:** 14/12/2026

**Status:** Implementado e validado localmente.

### Contexto

Os testes existentes contemplavam principalmente
funções auxiliares de normalização, identificação,
armazenamento e auditoria.

A avaliação técnica identificou a necessidade
de ampliar os testes para os componentes centrais
da metodologia.

Também foi identificada a existência de um script
de teste de identificadores que apresentava
resultados no terminal sem verificações capazes
de reprovar automaticamente a execução.

Esse script também realizava operações de escrita
em arquivos do ambiente analítico local.

### Decisão

Reestruturar os testes utilizando unittest,
com descoberta automática e verificações
explícitas dos comportamentos esperados.

A suíte deve contemplar:

- Testes unitários.
- Testes de entradas inválidas.
- Testes de limites das regras.
- Testes de preservação dos dados.
- Testes de integração.
- Testes de falha simulada.

Os testes não devem depender das bases comerciais
originais ou modificar os registros analíticos
utilizados no estudo nacional.

### Bloco A — Módulos auxiliares

Foram consolidados os testes dos módulos:

- normalization.py
- identifiers.py
- storage.py
- validation.py

Arquivos resultantes:

- scripts/test_normalization.py
- scripts/test_identifiers.py
- scripts/test_storage.py
- scripts/test_validation.py

Os testes anteriormente distribuídos nos arquivos:

- scripts/test_commercial_identifiers.py
- scripts/test_identifier_rules.py

Foram consolidados na nova estrutura.

Os arquivos redundantes foram removidos
do repositório.

Os testes de armazenamento passaram a utilizar
diretórios temporários isolados.

As verificações contemplam:

- Classificação dos formatos comerciais.
- Normalização de textos.
- Normalização das 27 unidades federativas.
- Rejeição de unidades federativas inválidas.
- Geração de chaves e assinaturas comerciais.
- Diferenciação de formatos em uma mesma localização.
- Geração de identificadores UUID4.
- Carregamento e armazenamento de registros.
- Preservação do histórico de registros.
- Auditoria de possíveis duplicidades.
- Preservação das entradas utilizadas nos testes.

Resultado:

- 22 de 22 testes aprovados.

### Verificação de mutação controlada

Foi realizada uma alteração proposital em uma
cópia temporária do módulo de normalização.

A alteração substituiu o retorno:

```python
return "Quiosque"
```

Por:

```python
return "Loja"
```

O objetivo foi verificar se a suíte identificaria
uma classificação comercial incorreta.

Resultados:

- 6 métodos de teste executados.
- 3 falhas em subtestes.
- Reprovação da execução alterada.
- Módulo original preservado por SHA-256.
- Diretório temporário removido.

As falhas corresponderam aos cenários de
classificação dos sufixos QQ, QSQ e qq.

Após o encerramento do experimento, a suíte
original foi executada novamente.

Resultado:

- 22 de 22 testes aprovados.

A verificação confirma a capacidade da suíte
de detectar a mutação específica introduzida.

Não representa uma avaliação abrangente
de mutation testing.

### Bloco B — Indicadores comerciais e regras estratégicas

Foram implementados os arquivos:

- scripts/test_commercial_indicators.py
- scripts/test_strategic_rules.py

Os testes dos indicadores comerciais contemplam:

- Tratamento de valores populacionais.
- Cálculo de percentuais.
- Agregação por município e formato.
- Rejeição de referências temporais incompatíveis.
- Rejeição de registros sem associação municipal.
- Rejeição de códigos municipais inválidos.
- Rejeição de formatos inesperados.
- Tratamento de referências temporais sintéticas.
- Construção dos indicadores comerciais.
- Preservação de municípios sem registros.
- Tratamento de população ausente ou inválida.
- Preservação dos dados de entrada.
- Consistência dos indicadores populacionais.
- Consistência dos percentuais comerciais.

Os testes das regras estratégicas contemplam:

- Conversão de valores numéricos e booleanos.
- Tratamento de informações ausentes.
- Limites inclusivos e exclusivos das referências.
- Classificação de novos mercados.
- Classificação de expansão complementar.
- Classificação de evolução de formatos.
- Sobreposição de frentes estratégicas.
- Intensidade comercial igual à mediana.
- Referência regional sem informação populacional.
- Insuficiência de informações econômicas.
- Redirecionamento por evidências externas.
- Revisões sem presença comercial localizada.
- Preservação dos dados originais.
- Indicadores de governança.

Resultados:

- 16 de 16 testes dos indicadores comerciais.
- 16 de 16 testes das regras estratégicas.
- 54 de 54 testes acumulados na suíte.

### Bloco C — Integração da demonstração

Foi implementado o arquivo:

scripts/test_demo.py

Os testes verificam o funcionamento conjunto
dos componentes utilizados na demonstração.

| Cenário | Finalidade |
|---|---|
| Carregamento das bases | Verificar a disponibilidade e estrutura básica das entradas. |
| Normalização e identificação | Verificar a integração das regras auxiliares. |
| UF inválida | Rejeitar registros territorialmente inválidos. |
| Integração municipal | Verificar a associação dos registros. |
| Código municipal duplicado | Rejeitar inconsistências de identificação. |
| Município ambíguo | Rejeitar associações não determinísticas. |
| Município não localizado | Rejeitar registros sem correspondência. |
| Indicadores integrados | Verificar a reconciliação dos resultados comerciais. |
| Classificação estratégica | Verificar as frentes e a revisão externa simulada. |
| Execução independente do diretório | Verificar a resolução dos caminhos dos arquivos. |
| Integridade dos arquivos | Verificar a preservação das entradas sintéticas. |
| Falha simulada | Verificar a interrupção diante de uma validação reprovada. |

Resultado:

- 12 de 12 testes de integração aprovados.

### Execução em processo separado

A demonstração foi executada por meio de subprocess,
utilizando o mesmo interpretador Python da suíte.

O diretório de trabalho foi substituído por um
diretório temporário externo ao projeto.

Foram verificadas:

- Conclusão da execução com código de saída zero.
- Ausência de mensagens no fluxo de erro.
- Presença dos resultados esperados.
- Aprovação das 49 validações internas.
- Ausência de mensagens de falha.
- Ausência de arquivos gerados no diretório temporário.

A execução confirma que a demonstração localiza
suas entradas independentemente do diretório
de trabalho utilizado.

Essa verificação não substitui a execução
em uma clonagem limpa do repositório.

### Verificação de integridade das entradas

Os três arquivos de entrada da demonstração
foram submetidos à comparação de hashes SHA-256
antes e depois da execução.

Arquivos avaliados:

- municipalities.csv
- commercial_records.json
- strategic_scenarios.json

Os hashes permaneceram idênticos nas
comparações realizadas.

### Falha simulada de validação

Foi utilizado unittest.mock para substituir
temporariamente o retorno de uma função
de validação interna da demonstração.

A substituição simulou uma validação reprovada,
sem modificar o código-fonte original.

Foram verificadas:

- Emissão da mensagem de falha esperada.
- Interrupção da execução por RuntimeError.
- Ausência da mensagem de conclusão com sucesso.

A função original foi restaurada ao final
do contexto de teste.

### Consolidação da suíte

| Grupo de testes | Quantidade |
|---|---:|
| Identificação | 8 |
| Normalização | 6 |
| Armazenamento | 3 |
| Validação | 5 |
| Indicadores comerciais | 16 |
| Regras estratégicas | 16 |
| Integração da demonstração | 12 |
| Total | 66 |

### Evolução dos testes

| Etapa | Testes acumulados aprovados |
|---|---:|
| Bloco A | 22 |
| Bloco B | 54 |
| Bloco C | 66 |

### Execução

Comando para descoberta e execução da suíte:

```bash
python -m unittest discover -s scripts -p "test_*.py" -v
```

Resultado da execução local final de 14/12/2026:

```text
Ran 66 tests in 0.457s

OK
```

O tempo registrado corresponde à execução
específica realizada no ambiente de desenvolvimento.

A demonstração também foi executada separadamente,
apresentando 49 de 49 validações internas aprovadas.

### Referências de versionamento

| Commit | Descrição |
|---|---|
| `24dda97` | test: consolidate auxiliary tests into isolated unittest suite |
| `4a89b86` | test: cover commercial indicators and strategic classification rules |
| `d2fc61e` | test: validate synthetic demo integration and standalone execution |

### Governança

Os testes utilizam dados fictícios, entradas
controladas e diretórios temporários.

Não exigem credenciais, bases comerciais originais
ou execução das automações de pesquisa externa.

A suíte utiliza recursos da biblioteca padrão
do Python.

### Limitações

A quantidade de testes aprovados não representa
uma medida de cobertura percentual do código.

Não foi realizada uma análise abrangente
de cobertura de linhas ou ramificações.

A verificação de mutação contempla uma alteração
específica e não constitui uma avaliação completa
da capacidade de detecção de defeitos.

Os testes não validam integralmente:

- As automações de inteligência artificial.
- A qualidade das fontes externas.
- A precisão estatística da classificação comercial.
- A viabilidade financeira dos mercados candidatos.
- A segurança de todos os componentes do projeto.

As verificações de integridade possuem escopos
específicos e não representam uma auditoria completa
dos acessos ao sistema de arquivos ou à rede.

### Resultado

Suíte automatizada consolidada com 66 testes
aprovados, contemplando módulos auxiliares,
indicadores comerciais, regras estratégicas
e integração da demonstração.

As 49 validações internas da demonstração
permaneceram aprovadas.

---

## DEC-058 — Documentação e limites de reprodutibilidade

**Data:** 14/12/2026

**Status:** Documentação atualizada localmente, com validação independente pendente.

### Contexto

A conclusão da demonstração sintética e da suíte
automatizada tornou necessário atualizar a
documentação pública do projeto.

A documentação deve permitir que terceiros
compreendam a metodologia, identifiquem
seus componentes executáveis e reconheçam
os limites de reprodução do estudo nacional.

### Decisão

Atualizar o README principal e a documentação
específica da demonstração sintética.

Preservar os resultados comerciais, a identidade
visual e o posicionamento do estudo independente.

Registrar os aprimoramentos técnicos sem
apresentá-los como uma ampliação do escopo
analítico original.

### README principal

Arquivo:

README.md

Atualizações realizadas:

- Resumo dos critérios das três frentes estratégicas.
- Explicitação das referências comparativas.
- Documentação das cinco visões de investigação.
- Distinção entre evidências e confirmação operacional.
- Adequação da linguagem utilizada para o piloto de IA.
- Correção da estrutura pública do repositório.
- Documentação da arquitetura compartilhada.
- Instruções de clonagem e execução da demonstração.
- Resultados sintéticos esperados.
- Documentação da revisão externa simulada.
- Instruções de execução dos testes automatizados.
- Distribuição dos 66 testes.
- Documentação das 49 validações internas.
- Registro da verificação de mutação controlada.
- Registro da verificação de falha simulada.
- Documentação das verificações de integridade.
- Documentação das verificações de regressão.
- Explicitação dos limites de reprodutibilidade.
- Transparência sobre a situação de autorização
  de reutilização dos dados comerciais.
- Atualização do status dos aprimoramentos técnicos.

### Comunicação dos resultados dos testes

Foram adicionados indicadores visuais ao cabeçalho
do README, representando:

- 66 testes automatizados aprovados.
- 49 validações internas da demonstração aprovadas.

Esses indicadores correspondem aos resultados
das execuções locais realizadas.

Não representam indicadores dinâmicos vinculados
a uma infraestrutura automatizada de CI/CD.

### Documentação da demonstração

Arquivo:

examples/synthetic/README.md

Atualizações realizadas:

- Natureza fictícia dos dados.
- Descrição dos arquivos de entrada.
- Documentação dos campos sintéticos.
- Arquitetura compartilhada.
- Requisitos de execução.
- Instruções de clonagem.
- Resultados comerciais esperados.
- Distribuição municipal e por formato.
- Referências estratégicas fixas.
- Classificações estratégicas esperadas.
- Revisão externa simulada.
- Validações internas.
- Testes automatizados.
- Preservação dos arquivos de entrada.
- Governança e limitações.

### Reprodutibilidade de componentes

A documentação distingue dois níveis
de reprodutibilidade.

#### Demonstração sintética

Permite executar componentes selecionados
da metodologia utilizando dados fictícios
disponibilizados no repositório.

Reutiliza funções dos módulos empregados
no processamento analítico nacional.

Não exige acesso às bases comerciais originais
ou aos serviços externos utilizados no estudo.

#### Pipeline analítico nacional

A reprodução integral depende das bases
originais e processadas, das configurações
locais e dos recursos utilizados durante
o desenvolvimento.

Esses elementos não integram integralmente
a distribuição pública do projeto.

A disponibilização do código-fonte e da
documentação não implica reprodução integral
dos resultados nacionais após a clonagem.

### Adequação da comunicação do piloto de IA

O estudo piloto contempla quatro municípios.

A identificação de um candidato comercial
adicional pela revisão humana constitui
um indício da contribuição dessa etapa
para a investigação.

O resultado não permite:

- Estimar a taxa de erro da inteligência artificial.
- Generalizar seu desempenho em escala nacional.
- Comprovar a eficácia integral da metodologia.
- Confirmar a situação operacional das unidades.

### Transparência sobre autorização

A autorização expressa da marca para reutilização
das informações do localizador permanece
não confirmada.

Essa condição foi incorporada ao README principal.

O acesso público à fonte não é interpretado
como autorização automática de reutilização
ou redistribuição de suas informações.

Os registros comerciais individuais permanecem
fora da distribuição pública.

A consulta à marca permanece pendente.

### Validação documental

Os documentos são mantidos em UTF-8 sem BOM.

Foram realizadas verificações de decodificação
UTF-8 e ausência de BOM nos seguintes arquivos:

- README.md
- examples/synthetic/README.md
- docs/DECISIONS.md

As verificações anteriores à inclusão desta
decisão foram aprovadas.

A leitura do registro de decisões pelo PowerShell
com codificação UTF-8 explícita confirmou
a apresentação correta dos caracteres
no trecho final inspecionado.

A documentação atualizada deverá ser submetida
à conferência final antes do versionamento.

### Pendências

- Verificação da execução em uma clonagem limpa.
- Confirmação dos resultados da demonstração
  na clonagem independente.
- Confirmação da execução da suíte de testes
  na clonagem independente.
- Verificação da apresentação pública
  da documentação no GitHub.
- Consulta à Chilli Beans sobre reutilização
  das informações do localizador.

### Resultado

Documentação ampliada para apresentar
a metodologia, os componentes executáveis,
as verificações técnicas realizadas
e os limites do projeto.

Os aprimoramentos preservam os resultados
comerciais originais do MVP e não representam
novas recomendações de expansão.

---

## DEC-059 — Validação de reprodutibilidade em clonagem local limpa

**Data:** 14/12/2026

**Status:** Implementado e validado em clonagem local limpa.

### Contexto

A demonstração sintética e a suíte de testes automatizados
foram inicialmente desenvolvidas e executadas no ambiente
original do projeto.

Embora as execuções locais tenham sido aprovadas,
permanecia necessário verificar se os componentes
executáveis dependiam de arquivos não versionados,
configurações locais ou bibliotecas externas instaladas
durante o desenvolvimento.

### Decisão

Realizar uma clonagem local limpa do repositório,
utilizando exclusivamente o conteúdo versionado
e um ambiente virtual Python recém-criado.

A validação deve reproduzir a experiência de obtenção
dos arquivos versionados por um terceiro, sem depender
das bases originais ou processadas do estudo nacional.

### Referência de versionamento

Commit utilizado na clonagem:

```text
959ef1f
docs: document reproducibility, testing and post-MVP decisions
```

A clonagem foi realizada antes da publicação
dos aprimoramentos no GitHub.

Foi utilizado o parâmetro --no-local para evitar
as otimizações de compartilhamento de arquivos
normalmente aplicadas pelo Git em clonagens locais.

### Ambiente de validação

| Componente | Característica |
|---|---|
| Sistema operacional | Windows |
| Python | 3.14.2 |
| Ambiente virtual | Recém-criado |
| pip | 25.3 |
| Origem dos arquivos | Repositório Git local |
| Diretório de execução | Pasta temporária exclusiva |
| Dependências externas do projeto | Não instaladas |
| Bases comerciais originais | Ausentes |
| Bases analíticas processadas | Ausentes |

O interpretador Python utilizado na validação
foi identificado explicitamente pelo caminho
do novo ambiente virtual.

Foi confirmada a distinção entre o ambiente virtual
de validação e a instalação base do Python.

### Verificação dos arquivos locais

Antes da criação do ambiente virtual de validação,
foi confirmada a ausência dos seguintes componentes:

- data/raw/
- data/processed/
- config/
- .venv/
- .env
- dashboard/Chilli_Expansion_Intelligence.pbix

As seis verificações apresentaram resultado negativo,
conforme esperado.

### Verificação dos componentes executáveis

Foi confirmada a presença dos seguintes arquivos:

- examples/synthetic/municipalities.csv
- examples/synthetic/commercial_records.json
- examples/synthetic/strategic_scenarios.json
- scripts/run_demo.py
- scripts/test_demo.py
- scripts/strategic_rules.py

As seis verificações apresentaram resultado positivo.

### Independência das dependências Python

Foi criado um novo ambiente virtual sem instalação
das dependências declaradas em requirements.txt.

A listagem dos pacotes instalados apresentou:

```text
Package Version
------- -------
pip     25.3
```

A demonstração e os testes foram executados utilizando
diretamente o interpretador do ambiente virtual
recém-criado.

Não foram instaladas bibliotecas externas utilizadas
no pipeline analítico nacional.

### Execução da demonstração

Comando utilizado no ambiente de validação:

```powershell
& $validationPython -B -X utf8 scripts/run_demo.py
```

A variável validationPython correspondia ao caminho
do interpretador Python da clonagem temporária.

O parâmetro -B foi utilizado para evitar a geração
de arquivos de bytecode Python.

O parâmetro -X utf8 foi utilizado para habilitar
explicitamente o modo UTF-8.

### Resultados comerciais reproduzidos

| Indicador | Ambiente original | Clonagem limpa |
|---|---:|---:|
| Municípios | 6 | 6 |
| Registros comerciais | 7 | 7 |
| Lojas | 3 | 3 |
| Quiosques | 3 | 3 |
| Formatos não identificados | 1 | 1 |
| Municípios com presença | 4 | 4 |
| Municípios sem presença | 2 | 2 |
| População total | 805.000 | 805.000 |
| População em municípios com presença | 660.000 | 660.000 |
| Cobertura municipal | 66,67% | 66,67% |
| Cobertura populacional | 81,99% | 81,99% |

Os resultados comerciais sintéticos corresponderam
aos resultados esperados e anteriormente obtidos
no ambiente original.

### Resultados estratégicos reproduzidos

| Município fictício | Classificação inicial |
|---|---|
| Vila Aurora | Evolução de formatos |
| Nova Horizonte | Expansão complementar |
| Vale das Flores | Expansão complementar e evolução de formatos |
| Serra Cristal | Novos mercados |
| Porto Solar | Nenhuma frente |
| Campo das Águas | Nenhuma frente |

A classificação estratégica reproduziu:

- 4 mercados candidatos distintos.
- 1 candidato a novos mercados.
- 2 candidatos à expansão complementar.
- 2 candidatos à evolução de formatos.
- 1 município com sobreposição de frentes.

### Revisão externa simulada

O cenário de revisão externa de Serra Cristal
reproduziu o comportamento esperado.

| Indicador | Antes | Depois |
|---|---|---|
| Frente estratégica | Novos mercados | Expansão complementar |
| Registros comerciais originais | 0 | 0 |
| Intensidade comercial | 0,00 | 0,00 |

O redirecionamento estratégico preservou
os registros comerciais originais.

As verificações de governança também permaneceram
aprovadas, sem confirmação operacional,
recomendação de abertura ou liberação para publicação.

### Validações internas

| Grupo | Resultado |
|---|---:|
| Validações comerciais | 28/28 |
| Validações estratégicas | 21/21 |
| Total | 49/49 |

Resultado apresentado no terminal:

```text
Validações aprovadas: 49/49

DEMONSTRAÇÃO CONCLUÍDA COM SUCESSO
Nenhuma base original foi modificada.
Nenhuma API externa foi utilizada.
Todos os resultados são fictícios.
```

### Execução dos testes automatizados

Comando utilizado:

```powershell
& $validationPython -B -X utf8 -m unittest discover -s scripts -p "test_*.py" -v
```

Resultados:

| Grupo | Testes aprovados |
|---|---:|
| Identificação | 8/8 |
| Normalização | 6/6 |
| Armazenamento | 3/3 |
| Validação | 5/5 |
| Indicadores comerciais | 16/16 |
| Regras estratégicas | 16/16 |
| Integração da demonstração | 12/12 |
| Total | 66/66 |

Resultado apresentado no terminal:

```text
Ran 66 tests in 0.467s

OK
```

O tempo registrado corresponde à execução específica
realizada no ambiente temporário de validação.

### Comparação entre ambientes

| Verificação | Ambiente original | Clonagem limpa |
|---|---:|---:|
| Testes automatizados | 66/66 | 66/66 |
| Validações internas | 49/49 | 49/49 |
| Mercados sintéticos candidatos | 4 | 4 |
| Registros comerciais sintéticos | 7 | 7 |

Os resultados foram reproduzidos sem instalação
das dependências externas do pipeline nacional.

### Integridade após a execução

Após a conclusão da demonstração e dos testes,
foram realizadas verificações adicionais.

Resultados:

- Nenhuma alteração nos arquivos versionados.
- Nenhum arquivo novo não ignorado pelo Git.
- Ausência das bases originais.
- Ausência das bases processadas.
- Nenhuma dependência externa do projeto instalada.
- Preservação dos arquivos sintéticos verificada
  pelos testes de integridade.
- Árvore de trabalho limpa.

A listagem final dos pacotes instalados permaneceu:

```text
Package Version
------- -------
pip     25.3
```

O Git apresentou:

```text
nothing to commit, working tree clean
```

### Encerramento do ambiente temporário

Após a conclusão das verificações, foi realizado
o retorno ao repositório original.

A pasta temporária foi removida mediante
verificação explícita do caminho de exclusão
e do diretório de trabalho.

Após a remoção, foi confirmada:

- Ausência da pasta temporária.
- Presença do ambiente virtual original.
- Presença das bases originais.
- Presença das bases processadas.
- Presença do arquivo Power BI.
- Disponibilidade do Python 3.14.2.
- Preservação dos dez commits locais.
- Árvore de trabalho original limpa.

As verificações de presença dos recursos originais
não constituem uma nova auditoria integral
do conteúdo desses arquivos.

### Governança

A validação utilizou exclusivamente os arquivos
versionados disponíveis na clonagem e os dados
fictícios da demonstração.

Não foi necessário disponibilizar registros
comerciais individuais, bases analíticas nacionais
ou credenciais do projeto na clonagem.

A situação de autorização de reutilização
das informações do localizador comercial
permanece inalterada.

### Limitações

A validação foi realizada no mesmo computador
utilizado durante o desenvolvimento.

A independência verificada contempla os arquivos
versionados e as dependências Python instaladas
no novo ambiente virtual.

Não representa:

- Validação em diferentes sistemas operacionais.
- Validação em diferentes versões do Python.
- Isolamento completo do sistema operacional.
- Isolamento integral das variáveis de ambiente.
- Auditoria de credenciais disponíveis no computador.
- Auditoria independente de acessos à rede.
- Cobertura integral do código-fonte.
- Reprodução completa do pipeline analítico nacional.
- Validação das automações de inteligência artificial.
- Comprovação de viabilidade comercial.

A clonagem diretamente do GitHub permanece
pendente até a publicação dos aprimoramentos.

### Resultado

A demonstração sintética e a suíte automatizada
foram executadas com sucesso em uma clonagem
local limpa, utilizando Python 3.14.2 e um novo
ambiente virtual sem dependências externas
do projeto instaladas.

Foram reproduzidos os resultados comerciais
e estratégicos sintéticos, com aprovação
de 49 validações internas e 66 testes automatizados.

A verificação estabelece evidência prática
de reprodutibilidade dos componentes executáveis
disponibilizados no repositório, dentro
das condições e limitações documentadas.