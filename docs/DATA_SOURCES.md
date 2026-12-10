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

---

## SRC-004 — Regiões de Influência das Cidades (REGIC 2018)

### Identificação da fonte

- Instituição: Instituto Brasileiro de Geografia e Estatística (IBGE)
- Pesquisa: Regiões de Influência das Cidades (REGIC)
- Ano de referência: 2018
- Ano de publicação: 2020
- Data de acesso: 09/12/2026
- Abrangência: Brasil
- Formato: XLSX
- Método de obtenção: Download de arquivos disponibilizados pelo IBGE
- Status: Em validação e processamento

### Endereço oficial

https://www.ibge.gov.br/geociencias/organizacao-do-territorio/redes-e-fluxos-geograficos/15798-regioes-de-influencia-das-cidades.html

### Objetivo da utilização

Identificar centralidades urbanas e relações de influência
entre municípios brasileiros, especialmente aquelas
associadas à procura por bens e serviços.

A fonte será utilizada como componente complementar
da análise de oportunidades de expansão comercial,
permitindo investigar municípios que exercem influência
sobre consumidores de outras localidades.

A análise será integrada aos indicadores populacionais,
econômicos e territoriais do projeto.

### Relevância estratégica

A população residente de um município não representa,
isoladamente, toda a sua área de influência comercial.

Determinados municípios podem exercer atração sobre
moradores de localidades vizinhas, ampliando sua
relevância como centros de comércio e serviços.

A utilização da REGIC permitirá investigar:

- Centralidades comerciais regionais;
- Relações de influência entre municípios;
- Destinos procurados para consumo de bens e serviços;
- Atratividade relacionada a vestuário e calçados;
- Hierarquia urbana;
- Participação em Arranjos Populacionais;
- Possíveis mercados de interesse para investigação
  de oportunidades de expansão.

Os indicadores não serão interpretados como evidência
isolada de demanda ou viabilidade comercial.

### Arquivos utilizados

Arquivo compactado original:

REGIC2018_Municipios_Ligacoes_e_atracao_xlsx.zip

Arquivos de dados:

- REGIC2018_Quest_Atracao_Municipios.xlsx
- REGIC2018_Quest_Ligacoes_entre_Municipios.xlsx

Documentação metodológica:

- liv101728(2).pdf — Publicação principal da REGIC 2018;
- liv101729.pdf — Nota Metodológica da REGIC 2018.

### Armazenamento

Diretório dos arquivos originais:

data/raw/regic_2018/

Os arquivos originais serão preservados sem alterações.

Os dados processados serão armazenados em:

data/processed/

Os arquivos de dados não serão versionados diretamente
no Git, conforme as regras estabelecidas no .gitignore.

### Estrutura dos arquivos

#### Base de atração municipal

Arquivo:

REGIC2018_Quest_Atracao_Municipios.xlsx

Abas:

- BD_MUN_QUEST
- Descrição de variáveis

Estrutura identificada:

- 5.277 registros;
- 20 variáveis;
- 1 linha de cabeçalho;
- Dicionário de variáveis disponibilizado pelo IBGE.

#### Base de ligações municipais

Arquivo:

REGIC2018_Quest_Ligacoes_entre_Municipios.xlsx

Abas:

- BD_LIG_MUN_QUEST
- Descrição das variáveis

Estrutura identificada:

- 67.376 registros;
- 47 variáveis;
- 1 linha de cabeçalho;
- Dicionário de variáveis disponibilizado pelo IBGE.

### Metodologia da pesquisa

A REGIC identifica a hierarquia dos centros urbanos
brasileiros e as relações de influência estabelecidas
entre diferentes localidades.

A pesquisa considera municípios isolados e Arranjos
Populacionais como unidades de análise urbana.

Os questionários investigaram destinos procurados
pela população para diferentes finalidades de consumo
de bens e serviços.

Foram considerados nove temas provenientes dos
questionários e um décimo tema derivado da pesquisa
de Ligações Rodoviárias e Hidroviárias 2016.

Os temas contemplados são:

1. Vestuário e calçados;
2. Móveis e eletroeletrônicos;
3. Saúde de baixa e média complexidades;
4. Saúde de alta complexidade;
5. Ensino superior;
6. Atividades culturais;
7. Atividades esportivas;
8. Aeroportos;
9. Circulação de jornais;
10. Transporte público coletivo.

Os percentuais representam estimativas obtidas
por meio da metodologia da pesquisa, não registros
individuais de deslocamentos efetivamente realizados.

### Índice de atração

O Índice de Atração considera a população residente
dos municípios de origem e os percentuais atribuídos
aos respectivos destinos.

Representação simplificada:

IA(j) = soma de [P(i) × percentual(i,j)]

Onde:

- j: município ou unidade urbana de destino;
- i: município ou unidade urbana de origem;
- P(i): população de referência da origem;
- percentual(i,j): participação atribuída ao destino,
  expressa como proporção.

O índice constitui um parâmetro comparativo de
atratividade territorial.

Não representa:

- Quantidade efetiva de consumidores;
- Número de viagens realizadas;
- Volume financeiro de consumo;
- Faturamento potencial;
- Demanda comprovada por determinado produto.

Os indicadores originais serão preservados com
referência temporal de 2018.

Não serão recalculados utilizando as estimativas
populacionais de 2026.

### Principais variáveis de interesse

#### Base de atração

| Variável | Descrição |
|---|---|
| CODMUN | Geocódigo do município |
| NOME_MUN | Nome do município |
| HIERAR_MUN | Hierarquia municipal |
| INT_ARR | Participação em Arranjo Populacional |
| HIERAR_CID | Código da hierarquia urbana |
| NOME_HIERAR_CID | Nome da hierarquia urbana |
| COD_ARR | Geocódigo do Arranjo Populacional |
| NOME_ARR | Nome do Arranjo Populacional |
| POP2018 | População municipal em 2018 |
| IA | Índice de atração geral |
| IA_Q1 | Índice de atração para vestuário e calçados |

#### Base de ligações

| Variável | Descrição |
|---|---|
| ID | Identificador da ligação |
| MUN_ORIGEM | Geocódigo municipal de origem |
| MUN_DESTINO | Geocódigo municipal de destino |
| POP2018_O | População da origem em 2018 |
| POP2018_D | População do destino em 2018 |
| COD_ARR_O | Arranjo Populacional de origem |
| COD_ARR_D | Arranjo Populacional de destino |
| Q1 | Percentual estimado de deslocamentos para vestuário e calçados |
| PERC_LIG | Participação estimada do destino nos deslocamentos gerais |
| IA | Índice de atração geral da ligação |
| IA_Q1 | Índice de atração temático da ligação |
| X_ORIGEM | Longitude da sede municipal de origem |
| Y_ORIGEM | Latitude da sede municipal de origem |
| X_DESTINO | Longitude da sede municipal de destino |
| Y_DESTINO | Latitude da sede municipal de destino |

As demais variáveis originais permanecerão disponíveis
nos arquivos brutos para consultas e análises futuras.

### Priorização temática

O indicador IA_Q1 será utilizado como principal
indicador de atração comercial proveniente da REGIC,
por representar a procura por vestuário e calçados.

O indicador IA será utilizado como informação
complementar de influência geral.

A escolha de IA_Q1 considera sua proximidade temática
com o segmento de moda e acessórios.

Entretanto, o indicador não mede especificamente
o consumo de óculos, relógios ou acessórios.

Sua utilização constitui uma aproximação analítica
(proxy), e não uma medida direta de demanda pelos
produtos comercializados pela Chilli Beans.

### Estratégia territorial

O projeto adotará uma abordagem híbrida:

- Município como unidade principal de integração;
- Arranjos Populacionais como contexto regional;
- Preservação dos códigos municipais originais;
- Preservação dos vínculos com Arranjos Populacionais;
- Preservação da hierarquia urbana de referência;
- Separação entre indicadores municipais e agregações
  regionais.

Não serão atribuídos automaticamente indicadores
integrais de um Arranjo Populacional a cada município
que o compõe.

Eventuais agregações regionais deverão respeitar
a granularidade dos dados e evitar dupla contagem.

### Auditoria preliminar de integridade

Data da auditoria: 09/12/2026.

| Indicador | Resultado |
|---|---:|
| Registros de atração | 5.277 |
| Códigos de atração únicos | 5.277 |
| Registros de ligações | 67.376 |
| IDs de ligação únicos | 67.376 |
| Códigos de atração duplicados | 0 |
| IDs de ligação duplicados | 0 |
| Municípios de origem | 5.503 |
| Municípios de destino reconhecidos | 5.276 |
| Categorias especiais de destino | 1 |
| Arranjos identificados na base de atração | 266 |
| Municípios vinculados a arranjos na base de atração | 892 |

Nos indicadores Q1, PERC_LIG, IA e IA_Q1 da base
de ligações, não foram identificados:

- Valores nulos;
- Valores não numéricos;
- Valores negativos.

### Cobertura territorial

A comparação com a base territorial atual do projeto,
composta por 5.571 municípios, apresentou:

| Base | Correspondências | Cobertura |
|---|---:|---:|
| Atração | 5.276 | 94,7047% |
| Origens | 5.503 | 98,7794% |
| Destinos | 5.276 | 94,7047% |

Foram identificados:

- 68 municípios atuais ausentes como origem;
- 295 municípios atuais ausentes na base de atração;
- 295 municípios atuais ausentes como destino;
- 1 código especial sem correspondência municipal.

A metodologia oficial informa que 67 municípios
foram excluídos da aplicação dos questionários
em razão dos critérios de centralidade.

A correspondência entre essa lista oficial e os
municípios ausentes na auditoria ainda deverá
ser confirmada.

A diferença temporal entre a REGIC 2018 e a base
territorial atual também deverá ser considerada.

A ausência de registros não será interpretada
automaticamente como ausência de atratividade
comercial.

### Validação cruzada do índice temático

Foi realizada a comparação entre os valores oficiais
de IA_Q1 da base de atração e a soma das contribuições
de IA_Q1 da base de ligações, agrupadas por destino.

Resultados:

- Registros comparados: 5.277;
- Registros não comparados: 0;
- Divergências superiores a 0,01: 0;
- Reconciliação dentro da tolerância: 100%.

A tolerância absoluta de 0,01 foi adotada pelo projeto
exclusivamente para auditoria numérica, não constituindo
um parâmetro oficial do IBGE.

Os índices oficiais não foram substituídos ou alterados.

### Escalas dos indicadores

| Variável | Escala observada |
|---|---|
| Q1 | Percentual entre 0 e 100 |
| PERC_LIG | Proporção entre 0 e 1 |
| IA | Índice de atração geral |
| IA_Q1 | Índice de atração temático |

As escalas originais serão preservadas.

Eventuais conversões para apresentação visual
deverão respeitar as respectivas unidades.

### Categoria estatística especial

Foi identificado o código 0, denominado
"Outros / Não circula jornal".

A Nota Metodológica da REGIC esclarece a existência
da categoria "outros destinos" e a possibilidade
de indicação de ausência de circulação de jornais.

Resultados da investigação:

| Indicador | Resultado |
|---|---:|
| Registros especiais na base de atração | 1 |
| Ligações destinadas à categoria especial | 3.888 |
| Ligações com destinos municipais | 63.488 |
| Ligações especiais com Q1 positivo | 860 |
| IA da categoria especial | 2.379.854,69235186 |
| IA_Q1 da categoria especial | 1.394.139,12666667 |

A categoria não possui população, hierarquia urbana,
Arranjo Populacional ou coordenadas geográficas
próprias.

### Tratamento da categoria especial

Foi aprovada a preservação integral dos registros
associados ao código 0, com classificação explícita
como categoria estatística especial.

Na base de ligações, será criada a variável:

destination_type

Classificações previstas:

- municipality: destino municipal reconhecido;
- special_category: categoria estatística especial.

Na base de atração será aplicada uma classificação
equivalente.

A categoria especial:

- Será preservada nas bases processadas;
- Participará das auditorias de integridade;
- Não será considerada um município;
- Não será utilizada em rankings municipais;
- Não será representada em mapas territoriais;
- Não receberá população ou coordenadas fictícias;
- Não terá seus indicadores redistribuídos.

Os percentuais originais não serão renormalizados
em decorrência da exclusão da categoria especial
das visualizações geográficas.

Essa classificação constitui uma decisão metodológica
do projeto, não uma variável original do IBGE.

### Estratégia de integração

A integração será realizada utilizando os geocódigos
municipais do IBGE.

Os códigos serão tratados como texto para manter
compatibilidade com as demais fontes do projeto.

A base territorial atual permanecerá como referência
principal da integração.

Todos os municípios da base territorial serão
preservados, inclusive aqueles sem correspondência
na REGIC.

A ausência de indicadores será representada como
indisponibilidade de informação, não como valor zero.

As referências temporais serão mantidas separadamente:

- REGIC: 2018;
- Rendimento domiciliar: 2022;
- Estimativa populacional: 2026.

### Governança e utilização responsável

- Data da validação: 09/12/2026
- Status: Validada para o escopo do projeto

A utilização dos dados da REGIC 2018 seguirá
as condições gerais de utilização do IBGE,
analisadas anteriormente neste projeto.

Na verificação realizada, não foram identificadas
condições específicas adicionais para a fonte.

O projeto deverá:

- Identificar explicitamente o IBGE como fonte;
- Preservar os arquivos originais;
- Respeitar a metodologia da pesquisa;
- Informar o ano de referência dos indicadores;
- Documentar todas as transformações realizadas;
- Distinguir indicadores oficiais de indicadores
  derivados pelo projeto;
- Informar as limitações metodológicas;
- Não sugerir vínculo institucional ou endosso
  do IBGE ao projeto.

A utilização dos dados terá finalidade analítica,
educacional e demonstrativa, compondo um estudo
independente de inteligência de expansão comercial.

A divulgação dos resultados deverá respeitar
as condições gerais de utilização do IBGE.

### Limitações

- Os indicadores possuem referência temporal de 2018;
- Os padrões de consumo podem ter sofrido alterações;
- Os percentuais são estimativas metodológicas;
- Os índices não representam consumidores efetivos;
- A pesquisa não mede diretamente o mercado de óculos
  ou acessórios;
- A cobertura territorial não é integral;
- Alterações territoriais posteriores a 2018 podem
  comprometer determinadas comparações;
- A composição dos Arranjos Populacionais corresponde
  ao contexto histórico da pesquisa;
- As coordenadas representam sedes municipais,
  não estabelecimentos comerciais;
- A fonte não comprova isoladamente a viabilidade
  de implantação de novas unidades comerciais.

### Ferramentas utilizadas

- Python;
- openpyxl;
- pathlib;
- csv;
- collections.

### Scripts de inspeção e auditoria

- scripts/inspect_regic.py
- scripts/inspect_regic_dictionary.py
- scripts/audit_regic.py
- scripts/inspect_regic_special.py
- scripts/audit_regic_arrangements.py

### Status da validação

Etapas concluídas:

- Identificação da fonte;
- Obtenção dos arquivos;
- Inspeção estrutural;
- Leitura dos dicionários de variáveis;
- Estudo da metodologia;
- Auditoria preliminar de integridade;
- Validação cruzada do índice IA_Q1;
- Investigação da categoria especial;
- Definição do tratamento da categoria especial.

Pendências:

- Confirmação dos municípios ausentes como origem;
- Validação da composição dos Arranjos Populacionais;
- Verificação específica da governança;
- Transformação e classificação dos registros;
- Auditoria final dos dados processados;
- Integração com a base municipal do projeto.

### Referências

IBGE. Regiões de Influência das Cidades 2018.
Rio de Janeiro: IBGE, 2020.

IBGE. Regiões de Influência das Cidades 2018:
Nota Metodológica.

IBGE. Dicionários de variáveis das bases municipais
de atração e ligações da REGIC 2018.

### Validação das ausências como origem

Data da validação: 09/12/2026.

A comparação entre a base territorial atual e os
municípios de origem da REGIC 2018 identificou
68 municípios sem correspondência.

A lista foi comparada com o Anexo 5, página 185,
da publicação principal da REGIC 2018.

Resultados:

- Municípios ausentes como origem: 68;
- Exclusões metodológicas previstas pelo IBGE: 67;
- Diferenças decorrentes da referência temporal: 1;
- Ausências sem justificativa identificada: 0.

O município adicional corresponde a Boa Esperança
do Norte (MT), código IBGE 5101837, instalado em
2025, posteriormente à referência da pesquisa.

Reconciliação territorial:

5.571 - 1 - 67 = 5.503 municípios de origem.

A ausência como origem não implica ausência de
atratividade comercial ou inexistência de
indicadores como destino.

Os municípios excluídos da aplicação dos
questionários poderão apresentar indicadores
de atração decorrentes das respostas fornecidas
por outros municípios.

A validação das ausências como origem foi
concluída por comparação com a documentação
oficial do IBGE.

Referência:

IBGE. Regiões de Influência das Cidades 2018.
Anexo 5, página 185.

### Auditoria dos Arranjos Populacionais

Data da auditoria: 09/12/2026.

Foi realizada a consolidação dos vínculos territoriais
identificados nas bases de atração e ligações
municipais da REGIC 2018.

| Indicador | Resultado |
|---|---:|
| Municípios vinculados na atração | 892 |
| Municípios vinculados nas origens | 880 |
| Municípios vinculados nos destinos | 892 |
| Municípios vinculados consolidados | 938 |
| Municípios adicionais | 46 |
| Arranjos identificados na atração | 266 |
| Arranjos identificados após consolidação | 267 |
| Conflitos entre códigos de arranjos informados | 0 |
| Conflitos entre nomes de arranjos informados | 0 |

A consolidação permitiu ampliar em aproximadamente
5,16% a quantidade de municípios com vínculos
identificados em relação à base de atração.

Foram identificados vínculos territoriais que
ultrapassam os limites das Unidades da Federação.

### Escopo de utilização dos arranjos

Para o MVP, os vínculos consolidados serão utilizados
exclusivamente como contexto territorial complementar.

Não serão produzidos indicadores agregados por
Arranjo Populacional nesta versão.

A composição integral dos arranjos, disponibilizada
no Anexo 4 da publicação principal da REGIC 2018,
será validada em uma evolução futura.

A ausência de vínculo identificado não será
interpretada automaticamente como confirmação
de município isolado.

A auditoria demonstrou consistência entre os vínculos
preenchidos, mas não comprova cobertura integral
da composição oficial dos arranjos.

Script utilizado:

scripts/audit_regic_arrangements.py

Status:

- Auditoria de consistência: concluída;
- Consolidação investigativa: concluída;
- Validação integral da composição: evolução futura;
- Implementação na base processada: pendente.

### Processamento e integração municipal

Data de execução: 09/12/2026.

Scripts utilizados:

- scripts/process_regic.py
- scripts/integrate_regic.py

Arquivos processados:

| Arquivo | Registros |
|---|---:|
| regic_attraction.csv | 5.277 |
| regic_connections.csv | 67.376 |
| regic_arrangements.csv | 938 |
| ibge_territorial_intelligence.csv | 5.571 |

A base municipal integrada possui 43 variáveis
e reúne as fontes SRC-001, SRC-002, SRC-003
e SRC-004.

### Resultados da auditoria final da integração

| Indicador | Resultado |
|---|---:|
| Municípios preservados | 5.571 |
| Variáveis integradas | 43 |
| Municípios com atração disponível | 5.276 |
| Municípios sem registro de atração | 295 |
| Municípios presentes como origem | 5.503 |
| Municípios ausentes como origem | 68 |
| Municípios com vínculo identificado | 938 |
| Arranjos identificados | 267 |
| Verificações estruturais aprovadas | 21 |
| Divergências no índice geral | 0 |
| Divergências no índice temático | 0 |
| Categorias especiais na base municipal | 0 |

A reconciliação dos índices IA e IA_Q1 foi
realizada utilizando tolerância absoluta de 0,01.

Todos os campos da base econômica anterior
foram preservados durante a integração.

Os indicadores indisponíveis foram mantidos
como valores ausentes.

A tabela de ligações permanece independente
da base municipal, evitando multiplicação
de registros e dupla contagem.

### Status final

Processamento e integração concluídos com sucesso
dentro do escopo definido para o MVP.

A validação integral da composição dos Arranjos
Populacionais e a construção de indicadores
regionais agregados permanecem reservadas
para evoluções futuras.

---

## SRC-005 — IBGE Malha Municipal Digital 2025

### Identificação

- Instituição: IBGE
- Produto: Malha Municipal Digital (MMD)
- Ano de referência: 2025
- Ano da publicação metodológica: 2026
- Data de coleta: 10/12/2026
- Método de coleta: Download manual
- Status: Coletada e validada tecnicamente

### Fonte oficial

https://www.ibge.gov.br/geociencias/organizacao-do-territorio/malhas-territoriais/15774-malhas.html?edicao=43129

### Documentação

Malha Municipal Digital e Áreas Territoriais 2025

Notas metodológicas 01/2026 — Informações técnicas
e legais para a utilização dos dados publicados.

https://biblioteca.ibge.gov.br/visualizacao/livros/liv102268.pdf

### Arquivos originais

- BR_Municipios_2025.zip
- BR_UF_2025.zip
- liv102268.pdf

### Armazenamento

data/raw/ibge_geospatial_2025/

Arquivos extraídos:

- states/
- municipalities/

Os arquivos compactados originais foram preservados.

### Características técnicas

- Formato: Esri Shapefile
- Geometria: Polygon / MultiPolygon
- Sistema geodésico: SIRGAS 2000
- Sistema de referência: EPSG:4674
- Coordenadas: Latitude e Longitude
- Codificação: UTF-8

### Universo geográfico esperado

Malha estadual:

- 27 unidades federativas.

Malha municipal:

- 5.569 municípios.
- 1 Distrito Federal.
- 1 Distrito Estadual de Fernando de Noronha.
- 2 áreas estaduais operacionais.
- Total: 5.573 geocódigos.

As áreas estaduais operacionais correspondem à
Lagoa dos Patos e à Lagoa Mirim.

### Chaves de integração

Integração municipal:

- CD_MUN: Código IBGE de sete dígitos.
- Correspondência na base analítica: ibge_code.

Integração estadual:

- SIGLA_UF: Sigla da unidade federativa.
- Correspondência na base analítica: state.

### Governança e licença

O IBGE disponibiliza a Malha Municipal Digital
e seus produtos derivados sob licença compatível
com Creative Commons BY 4.0.

A licença permite distribuição, adaptação e criação
de produtos derivados, inclusive para fins comerciais,
mediante atribuição dos créditos à fonte original.

Eventuais processos de generalização cartográfica
deverão ser informados ao usuário final.

Os arquivos LEIA-ME das duas malhas foram analisados
e remetem à nota metodológica vigente.

### Limitações

- Os limites territoriais possuem caráter aproximado.
- A malha não constitui demarcação legal oficial.
- O IBGE não se responsabiliza por efeitos
  indesejados decorrentes da utilização dos dados.
- A integridade interna das geometrias ainda
  deverá ser validada.
- Os pontos representativos dos territórios não
  correspondem à localização de estabelecimentos.

### Aplicação no projeto

- Construção do mapa executivo estadual.
- Construção do mapa estratégico municipal.
- Representação por círculos proporcionais.
- Integração com indicadores comerciais.
- Detalhamento territorial sob demanda.
- Visualizações geoespaciais em Python e Power BI.

### Atribuição prevista

Fonte cartográfica: IBGE, Malha Municipal Digital 2025.
Elaboração própria.