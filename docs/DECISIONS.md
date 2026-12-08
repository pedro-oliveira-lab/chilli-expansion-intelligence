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