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
- Status: - Coleta, processamento e armazenamento implementados e testados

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

### Implementação técnica

- Script: scripts/collect_ibge_localities.py
- Dependência externa: requests
- Registros processados na primeira coleta: 5571
- Quantidade de campos extraídos: 7

### Armazenamento

- Dados brutos: data/raw/ibge_localities_AAAA-MM-DD.json
- Dados tratados: data/processed/ibge_localities.csv

### Validações implementadas

- Duplicidade de códigos municipais.
- Formato dos códigos municipais.
- Existência de campos vazios.
- Quantidade de unidades federativas.
- Quantidade de regiões geográficas.
- Correspondência entre registros recebidos e processados.

A validação integrada com as bases populacionais
e de rendimento permanece pendente.

---

## SRC-002 — Estimativas da População

- Instituição: IBGE
- Sistema: SIDRA
- Tabela: 6579
- Variável: 9324
- Formato: JSON
- Granularidade: Municipal
- Status: Coleta, processamento, armazenamento e integração territorial implementados e testados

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

### Implementação técnica

- Script de coleta: scripts/collect_ibge_population.py
- Script de integração: scripts/integrate_ibge_data.py
- Dependência externa: requests
- Tabela SIDRA: 6579
- Variável: 9324
- Ano de referência coletado: 2026
- Registros municipais processados: 5571
- População total calculada: 214211951

### Armazenamento

- Dados brutos: data/raw/ibge_population_AAAA-MM-DD.json
- Dados tratados: data/processed/ibge_population.csv
- Base integrada: data/processed/ibge_integrated.csv

### Resultados da auditoria

- Códigos municipais únicos: 5571
- Códigos duplicados: 0
- Códigos inválidos: 0
- Populações negativas: 0
- Populações iguais a zero: 0
- Ano de referência consistente: 2026

### Integração com a SRC-001

- Chave de relacionamento: ibge_code
- Cardinalidade: um para um (1:1)
- Municípios correspondentes: 5571
- Cobertura territorial entre as bases: 100%
- Divergências de códigos municipais: 0
- Quantidade de campos integrados: 9
- Preservação da população total após integração: aprovada

### Limitações

- A população corresponde a uma estimativa.
- O parâmetro p/last retorna o último período disponível.
- A conferência com o total nacional oficial permanece pendente.
- A integração com os indicadores de rendimento permanece pendente.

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

### Resultado da integração

**Status:** Coletada, auditada, processada e integrada.

**Cobertura municipal:** 99,9820%.

**Arquivo individual:**
data/processed/ibge_income.csv

**Arquivo integrado:**
data/processed/ibge_enriched.csv

**Scripts de integração e exportação:**
- scripts/integrate_ibge_income.py
- scripts/export_ibge_enriched.py

A integração preserva todos os municípios da base
territorial, sinalizando explicitamente a ausência
de informações de rendimento.

Os valores originais das classes de rendimento
foram preservados após o tratamento dos caracteres
especiais conforme a documentação oficial do SIDRA.

---

## Governança

As fontes serão utilizadas respeitando as condições
de acesso, licenciamento e atribuição aplicáveis.

A investigação documental está registrada no
arquivo DECISIONS.md.

A validação programática, a completude das bases
e as condições específicas de licenciamento
permanecem pendentes.

### Tratamento de valores especiais

A documentação oficial da API SIDRA foi consultada
em 09/12/2026, na seção "Caracteres especiais".

Fonte: https://apisidra.ibge.gov.br/

A investigação identificou:

- Registros de dados: 66.852
- Registros nacionais: 12
- Registros municipais: 66.840
- Municípios únicos: 5.570
- Categorias de rendimento: 12
- Ano de referência: 2022
- Ocorrências do símbolo "-": 9.788

Segundo a documentação oficial, o símbolo "-"
representa zero absoluto, não resultante de cálculo
ou arredondamento.

Regra de transformação aprovada:

- Converter valores numéricos para números inteiros.
- Converter o símbolo "-" para zero.
- Preservar o valor original para rastreabilidade.
- Sinalizar valores especiais inesperados.
- Não confundir ausência de informação com zero.

Os demais símbolos documentados pelo SIDRA serão
tratados conforme a necessidade de futuras coletas.

### Resultados da auditoria de integridade

- Registros recebidos: 66.852
- Registros processados: 66.852
- Chaves únicas: 66.852
- Registros duplicados: 0
- Zeros absolutos convertidos: 9.788
- Valores inesperados: 0
- Valores negativos identificados: 0
- Municípios únicos: 5.570
- Territórios incompletos: 0
- Territórios com divergências nos totais: 3.159
- Maior diferença absoluta: 3 pessoas
- Maior diferença relativa: 0,193798%

### Conclusão da auditoria

Status: Aprovada com ressalvas para o MVP.

Os valores originais serão preservados conforme
a decisão metodológica registrada no DECISIONS.md.

A origem das divergências permanece não confirmada.

### Pendências

- Armazenamento dos dados brutos em JSON.
- Armazenamento dos dados tratados em CSV.
- Integração com as fontes SRC-001 e SRC-002.
- Identificação das divergências territoriais entre fontes.
- Construção dos indicadores econômicos municipais.

