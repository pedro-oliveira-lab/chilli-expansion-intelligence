# Catálogo de Fontes de Dados

Projeto: Chilli Beans | Expansão Inteligente

## Objetivo

Documentar a origem, finalidade, estrutura e
limitações das fontes utilizadas pelo projeto,
garantindo transparência e rastreabilidade.

---

## SRC-001 — IBGE Localidades

- Instituição: IBGE
- Tipo: API REST oficial
- Formato: JSON
- Abrangência: Nacional
- Granularidade: Municipal
- Status: Acesso validado em navegador

### Endpoint

https://servicodados.ibge.gov.br/api/v1/localidades/municipios

### Finalidade

Construir a referência territorial do projeto,
utilizando os códigos oficiais dos municípios.

### Informações de interesse

- Código IBGE do município.
- Nome do município.
- Unidade federativa.
- Região geográfica.
- Região geográfica imediata.
- Região geográfica intermediária.

---

## SRC-002 — Estimativas da População

- Instituição: IBGE
- Sistema: SIDRA
- Tabela: 6579
- Variável: 9324
- Formato: JSON
- Granularidade: Municipal
- Status: Acesso validado em navegador

### Endpoint

https://apisidra.ibge.gov.br/values/t/6579/n6/all/v/9324/p/last?formato=json

### Finalidade

Identificar a dimensão populacional dos municípios
brasileiros.

### Limitações

A população residente não representa necessariamente
a população consumidora ou circulante do município.

O período retornado deverá ser registrado a cada
extração.

---

## SRC-003 — Distribuição de Rendimento

- Instituição: IBGE
- Sistema: SIDRA
- Tabela: 10296
- Pesquisa: Censo Demográfico
- Período de referência: 2022
- Formato: JSON
- Granularidade: Nacional e municipal
- Status: Acesso validado em navegador

### Endpoint

https://apisidra.ibge.gov.br/values/t/10296/n1/all/n6/all/v/allxp/p/all/c2/6794/c86/95251/c386/all?formato=json

### Finalidade

Analisar a distribuição dos moradores por classes
de rendimento domiciliar per capita.

### Informações de interesse

- Código IBGE do município.
- Classe de rendimento.
- Quantidade de moradores.
- Período de referência.

### Limitações

Os dados representam o universo populacional
definido pela metodologia da tabela.

O rendimento é um indicador indireto de capacidade
econômica e não representa necessariamente renda
disponível para consumo.

Os dados possuem referência temporal de 2022.

---

## Governança

As fontes serão utilizadas respeitando as condições
de acesso, licenciamento e atribuição aplicáveis.

A investigação documental está registrada no
arquivo DECISIONS.md.

A validação programática, a completude das bases
e as condições específicas de licenciamento
permanecem pendentes.