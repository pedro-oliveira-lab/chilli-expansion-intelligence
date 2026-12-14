# Base de demonstração sintética

> Chilli Beans | Expansão Inteligente

Esta base foi desenvolvida exclusivamente para demonstrar
etapas selecionadas da metodologia do projeto
Chilli Beans | Expansão Inteligente.

A demonstração permite experimentar funções de inteligência
territorial, integração comercial e classificação estratégica
sem depender das bases originais utilizadas no estudo nacional.

## 01 | Natureza dos dados

Todos os municípios, registros comerciais, identificadores
municipais, indicadores analíticos e evidências apresentados
nesta demonstração são fictícios.

As siglas das unidades federativas brasileiras são utilizadas
apenas para exercitar as funções de normalização territorial.

Os identificadores iniciados por SYN não correspondem
a códigos oficiais do IBGE.

Os registros comerciais não representam operações reais
da Chilli Beans ou de qualquer outra empresa.

Nenhum dado original do localizador da Chilli Beans
foi utilizado na construção desta amostra.

## 02 | Arquivos

| Arquivo | Finalidade |
|---|---|
| `municipalities.csv` | Base territorial sintética com seis municípios. |
| `commercial_records.json` | Sete registros comerciais fictícios. |
| `strategic_scenarios.json` | Referências comparativas, perfis econômicos, visões de investigação, resultados esperados e cenário de revisão externa simulada. |
| `README.md` | Documentação da demonstração. |

### Base territorial

O arquivo `municipalities.csv` contém os seguintes campos:

| Campo | Descrição |
|---|---|
| `ibge_code` | Identificador municipal sintético. |
| `city` | Nome fictício do município. |
| `state` | Sigla da unidade federativa. |
| `population` | População municipal simulada. |
| `income_priority_1_count` | Volume econômico prioritário simulado. |
| `clothing_footwear_attraction_index` | Índice fictício de atração regional de vestuário e calçados. |

### Registros comerciais

O arquivo `commercial_records.json` contém os seguintes campos:

| Campo | Descrição |
|---|---|
| `name` | Nome fictício do registro comercial. |
| `city` | Município associado ao registro. |
| `state` | Nome ou sigla da unidade federativa. |

Os registros incluem variações de identificação territorial
e nomenclaturas comerciais que permitem exercitar as funções
de normalização e classificação de formatos.

Os sufixos LJ e LJR representam lojas, enquanto QQ e QSQ
representam quiosques, conforme as regras adotadas no projeto.

Registros sem sufixos reconhecidos permanecem classificados
como formatos não identificados.

### Cenários estratégicos

O arquivo `strategic_scenarios.json` complementa a base
territorial com cenários controlados de classificação.

| Campo | Finalidade |
|---|---|
| `synthetic` | Identificação da natureza fictícia dos dados. |
| `description` | Descrição dos cenários. |
| `reference_method` | Método de definição das referências comparativas. |
| `references` | Valores comparativos sintéticos fixos. |
| `municipal_profiles` | Indicadores econômicos complementares. |
| `comparative_views` | Visões comparativas simuladas. |
| `expected_fronts` | Classificações estratégicas esperadas. |
| `external_review_scenario` | Cenário controlado de revisão externa. |

## 03 | Finalidade da demonstração

A demonstração permite exercitar as seguintes etapas:

- Carregamento das bases sintéticas.
- Normalização textual e territorial.
- Classificação dos formatos comerciais.
- Geração de identificadores e assinaturas.
- Auditoria de possíveis duplicidades.
- Associação dos registros aos municípios.
- Agregação dos registros comerciais.
- Construção dos indicadores municipais.
- Classificação das frentes estratégicas.
- Identificação de sobreposição entre frentes.
- Redirecionamento estratégico por evidências externas simuladas.
- Validação dos resultados e preservação das bases de entrada.

## 04 | Arquitetura compartilhada

A demonstração não constitui uma implementação independente
das regras comerciais e estratégicas do projeto.

Ela reutiliza funções dos módulos empregados no processamento
analítico nacional.

| Módulo | Responsabilidade |
|---|---|
| `scripts/normalization.py` | Normalização textual, territorial e classificação de formatos. |
| `scripts/identifiers.py` | Geração de chaves e assinaturas comerciais. |
| `scripts/validation.py` | Auditoria de registros e possíveis duplicidades. |
| `scripts/build_commercial_indicators.py` | Agregação comercial, indicadores e validações. |
| `scripts/strategic_rules.py` | Classificação estratégica dos municípios. |
| `scripts/run_demo.py` | Orquestração e validação da demonstração sintética. |

```mermaid
flowchart TD
    A["Bases sintéticas"]
    B["Normalização e identificação"]
    C["Integração municipal"]
    D["Agregação e indicadores comerciais"]
    E["Classificação estratégica"]
    F["Revisão externa simulada"]
    G["Validação dos resultados"]

    A --> B --> C --> D --> E --> F --> G

    classDef destaque fill:#FF002B,color:#FFFFFF,stroke:#FF002B
    classDef etapa fill:#242424,color:#FFFFFF,stroke:#666666

    class D,E destaque
    class A,B,C,F,G etapa
```

O compartilhamento das funções permite verificar comportamentos
das regras de negócio utilizando dados fictícios, sem distribuir
os registros comerciais originais.

As refatorações necessárias para esse compartilhamento foram
submetidas a verificações de regressão dos resultados nacionais.

## 05 | Como executar

### Pré-requisitos

- Git, para clonagem do repositório.
- Python 3.14, versão utilizada no desenvolvimento.

A versão específica utilizada durante o desenvolvimento
foi Python 3.14.2.

A demonstração utiliza exclusivamente recursos da biblioteca
padrão do Python.

Não é necessário:

- Instalar as dependências de `requirements.txt`.
- Configurar credenciais ou chaves de API.
- Executar Docker ou n8n.
- Possuir Power BI.
- Obter as bases comerciais originais.
- Obter as bases territoriais do IBGE.

### Clonar o repositório

```bash
git clone https://github.com/pedro-oliveira-lab/chilli-expansion-intelligence.git
cd chilli-expansion-intelligence
```

### Executar a demonstração

A partir da raiz do repositório:

```bash
python scripts/run_demo.py
```

Caso o comando `python` não esteja disponível, utilize
o comando correspondente à instalação do Python 3.14
no seu sistema.

A demonstração identifica os caminhos dos arquivos
sintéticos a partir da localização do próprio script.

Seu funcionamento também foi testado a partir de
um diretório temporário externo à pasta do projeto.

## 06 | Resultados comerciais esperados

| Indicador | Resultado esperado |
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

### Distribuição municipal

| Identificador | Município fictício | UF | População | Registros |
|---|---|---|---:|---:|
| SYN001 | Vila Aurora | SP | 250.000 | 4 |
| SYN002 | Nova Horizonte | MG | 180.000 | 1 |
| SYN003 | Vale das Flores | PR | 150.000 | 1 |
| SYN004 | Serra Cristal | RJ | 120.000 | 0 |
| SYN005 | Porto Solar | BA | 80.000 | 1 |
| SYN006 | Campo das Águas | GO | 25.000 | 0 |
| **Total** | | | **805.000** | **7** |

### Distribuição por formato

| Município fictício | Lojas | Quiosques | Não identificados |
|---|---:|---:|---:|
| Vila Aurora | 2 | 2 | 0 |
| Nova Horizonte | 1 | 0 | 0 |
| Vale das Flores | 0 | 1 | 0 |
| Serra Cristal | 0 | 0 | 0 |
| Porto Solar | 0 | 0 | 1 |
| Campo das Águas | 0 | 0 | 0 |
| **Total** | **3** | **3** | **1** |

### Intensidade comercial

A intensidade comercial corresponde à quantidade de
registros comerciais por 100 mil habitantes.

| Município fictício | Registros por 100 mil habitantes |
|---|---:|
| Vila Aurora | 1,60 |
| Nova Horizonte | 0,56 |
| Vale das Flores | 0,67 |
| Serra Cristal | 0,00 |
| Porto Solar | 1,25 |
| Campo das Águas | 0,00 |

Municípios sem registros comerciais permanecem na base
analítica, com intensidade comercial igual a zero quando
possuem população válida.

Indicadores que dependem da existência de registros,
como população por registro comercial e participação
percentual dos formatos, permanecem ausentes nesses casos.

Essa distinção preserva a diferença entre ausência
de registros e ausência de informação.

## 07 | Referências estratégicas sintéticas

A classificação estratégica utiliza referências
comparativas fixas, definidas exclusivamente para
exercitar cenários controlados.

| Indicador | Referência sintética |
|---|---:|
| População municipal | 150.000 |
| Volume econômico prioritário | 60.000 |
| Concentração econômica prioritária | 40,00% |
| Volume econômico secundário | 5.000 |
| Índice de atração regional de vestuário e calçados | 100.000 |
| Registros comerciais por 100 mil habitantes | 1,00 |

Esses valores não correspondem às medianas calculadas
no estudo nacional.

As referências foram definidas para permitir a verificação
de diferentes comportamentos das regras estratégicas,
incluindo:

- Municípios sem registros comerciais.
- Municípios com baixa intensidade comercial.
- Municípios com registros de quiosques.
- Municípios com múltiplas frentes estratégicas.
- Municípios fora dos recortes exploratórios.
- Redirecionamento por evidências externas.

As visões comparativas também são fornecidas como
cenários controlados, não sendo recalculadas a partir
da distribuição dos seis municípios.

Os percentuais econômicos sintéticos são indicadores
fornecidos diretamente nos cenários e não são derivados
da população municipal simulada.

## 08 | Classificação estratégica esperada

A classificação utiliza as três frentes estratégicas
definidas no projeto.

| Município fictício | Novos mercados | Expansão complementar | Evolução de formatos |
|---|---|---|---|
| Vila Aurora | Não | Não | Sim |
| Nova Horizonte | Não | Sim | Não |
| Vale das Flores | Não | Sim | Sim |
| Serra Cristal | Sim | Não | Não |
| Porto Solar | Não | Não | Não |
| Campo das Águas | Não | Não | Não |

### Resultados iniciais

| Indicador | Resultado |
|---|---:|
| Mercados candidatos distintos | 4 |
| Novos mercados | 1 |
| Expansões complementares | 2 |
| Evoluções de formatos | 2 |
| Municípios com sobreposição de frentes | 1 |
| Municípios sem frentes estratégicas | 2 |

As frentes estratégicas não são mutuamente exclusivas.

Vale das Flores integra simultaneamente as frentes
de expansão complementar e evolução de formatos.

Por essa razão, a soma das classificações supera
a quantidade de mercados candidatos distintos.

Os resultados representam classificações exploratórias,
não recomendações comerciais ou financeiras.

## 09 | Revisão externa simulada

A demonstração inclui um cenário de revisão externa
para o município fictício de Serra Cristal.

Na classificação inicial, o município não possui
registros comerciais e integra uma das visões
comparativas de investigação.

Por essa razão, é inicialmente classificado
na frente de novos mercados.

Posteriormente, uma evidência documental fictícia
é incorporada ao contexto da investigação.

```mermaid
flowchart TD
    A["Serra Cristal"]
    B["Sem registros comerciais"]
    C["Novos mercados"]
    D["Revisão externa simulada"]
    E["Presença corroborada documentalmente"]
    F["Expansão complementar"]
    G["Registros originais preservados"]

    A --> B --> C --> D --> E --> F --> G

    classDef destaque fill:#FF002B,color:#FFFFFF,stroke:#FF002B
    classDef etapa fill:#242424,color:#FFFFFF,stroke:#666666

    class C,F destaque
    class A,B,D,E,G etapa
```

### Comparação antes e depois

| Indicador | Antes | Depois |
|---|---|---|
| Frente estratégica | Novos mercados | Expansão complementar |
| Registros comerciais originais | 0 | 0 |
| Intensidade comercial | 0,00 | 0,00 |
| Confirmação operacional | Não estabelecida | Não estabelecida |
| Viabilidade comercial confirmada | Não | Não |
| Recomendação de abertura | Não | Não |
| Liberação para publicação | Não | Não |

### Distribuição das frentes após a revisão simulada

| Indicador | Antes | Depois |
|---|---:|---:|
| Mercados candidatos distintos | 4 | 4 |
| Novos mercados | 1 | 0 |
| Expansões complementares | 2 | 3 |
| Evoluções de formatos | 2 | 2 |
| Municípios com sobreposição de frentes | 1 | 1 |

A evidência externa simulada modifica o contexto
estratégico da investigação, sem adicionar registros
à captura comercial original.

A intensidade comercial não é recalculada com base
em candidatos documentais.

A revisão externa não representa uma pesquisa real
nem uma execução das automações de inteligência artificial.

O cenário foi desenvolvido para verificar o comportamento
das regras estratégicas diante de uma mudança no contexto
de evidências.

## 10 | Validações internas

A demonstração possui 49 verificações internas.

| Grupo de validações | Quantidade |
|---|---:|
| Integração e indicadores comerciais | 28 |
| Classificação estratégica e revisão externa | 21 |
| **Total** | **49** |

As validações verificam, entre outros comportamentos:

- Quantidade de municípios e registros.
- Unicidade dos identificadores.
- Normalização territorial.
- Associação municipal.
- Detecção de duplicidades simuladas.
- Reconciliação dos indicadores comerciais.
- Preservação dos municípios sem registros.
- Ausência de uma data real de coleta.
- Classificações estratégicas esperadas.
- Sobreposição de frentes.
- Preservação dos campos comerciais.
- Redirecionamento por revisão externa simulada.
- Ausência de confirmação operacional.
- Ausência de recomendação de abertura.
- Bloqueio de publicação pela classificação.

Ao final da execução, espera-se a seguinte confirmação:

```text
Validações aprovadas: 49/49

DEMONSTRAÇÃO CONCLUÍDA COM SUCESSO
Nenhuma base original foi modificada.
Nenhuma API externa foi utilizada.
Todos os resultados são fictícios.
```

Caso alguma validação seja reprovada, a demonstração
interrompe sua execução e não apresenta a confirmação
de sucesso.

## 11 | Testes automatizados

Além das validações internas, o projeto disponibiliza
uma suíte automatizada utilizando `unittest`.

### Executar os testes de integração da demonstração

A partir da raiz do repositório:

```bash
python -m unittest discover -s scripts -p "test_demo.py" -v
```

Resultado esperado:

```text
Ran 12 tests in ...s

OK
```

### Executar a suíte completa

```bash
python -m unittest discover -s scripts -p "test_*.py" -v
```

Resultado esperado:

```text
Ran 66 tests in ...s

OK
```

### Distribuição da suíte

| Grupo | Testes |
|---|---:|
| Identificação | 8 |
| Normalização | 6 |
| Armazenamento | 3 |
| Validação | 5 |
| Indicadores comerciais | 16 |
| Regras estratégicas | 16 |
| Integração da demonstração | 12 |
| **Total** | **66** |

Os testes de integração verificam o funcionamento conjunto
dos módulos e incluem cenários de entradas inválidas,
execução em processo separado, preservação dos arquivos
sintéticos e falha simulada de validação.

A integridade dos três arquivos de entrada é verificada
por comparação de hashes SHA-256 antes e depois
da execução da demonstração.

Na execução local de 14/12/2026, os 66 testes automatizados
e as 49 validações internas foram aprovados.

As duas contagens representam verificações distintas,
com objetivos complementares e comportamentos parcialmente
sobrepostos.

### Validação em clonagem local limpa

Em 14/12/2026, a demonstração foi executada
em uma clonagem local limpa do commit `959ef1f`,
utilizando um ambiente virtual recém-criado.

| Componente | Resultado |
|---|---|
| Sistema operacional | Windows |
| Python | 3.14.2 |
| Pacotes instalados | Apenas pip 25.3 |
| Bases originais e processadas | Ausentes |
| Dependências externas do projeto | Não instaladas |
| Validações internas | 49/49 aprovadas |
| Testes automatizados | 66/66 aprovados |
| Resultados comerciais e estratégicos | Reproduzidos |
| Árvore de trabalho após execução | Limpa |

A execução confirmou a reprodutibilidade
da demonstração nas condições verificadas,
sem necessidade de instalação das dependências
externas do pipeline nacional.

A validação ocorreu no mesmo computador
utilizado durante o desenvolvimento.

Não constitui uma validação multiplataforma,
um isolamento integral do sistema operacional
ou uma reprodução completa do estudo nacional.

A clonagem diretamente do GitHub permanece pendente.

O procedimento completo está registrado na DEC-059
do [histórico de decisões](../../docs/DECISIONS.md).

## 12 | Governança e preservação dos dados

A demonstração foi estruturada para permitir a avaliação
de componentes da metodologia sem disponibilizar
os registros comerciais originais.

Durante sua execução:

- Não são utilizadas credenciais.
- Não são realizadas chamadas a APIs externas.
- Não são executadas pesquisas comerciais reais.
- Não são atribuídas datas reais de coleta.
- Não são modificadas as bases de entrada.
- Não são produzidas recomendações de abertura.
- Não são confirmadas operações comerciais reais.

Os resultados são apresentados no terminal.

A demonstração não exige a criação de bases analíticas
persistentes nem a disponibilização de arquivos
comerciais individuais.

## 13 | Limitações

A demonstração não reproduz integralmente o estudo
nacional nem seus resultados comerciais.

Os indicadores sintéticos não possuem validade
estatística, territorial ou comercial.

As referências comparativas são fixas e foram
desenvolvidas exclusivamente para exercitar
comportamentos selecionados das regras estratégicas.

As visões comparativas são fornecidas como entradas
controladas, não sendo reproduzido o processo nacional
de construção dessas visões.

A demonstração não executa:

- Coleta de informações do localizador da Chilli Beans.
- Integração com as APIs do IBGE.
- Construção integral da base territorial nacional.
- Cálculo das medianas nacionais.
- Processamento geoespacial.
- Pesquisa externa com Tavily.
- Análise de evidências com Gemini.
- Automação de investigação com n8n.
- Construção do dashboard Power BI.

Os testes automatizados e as validações internas
não representam cobertura integral do código,
auditoria completa de segurança ou comprovação
de viabilidade comercial.

A demonstração deve ser interpretada como uma
amostra executável de componentes compartilhados
da metodologia.

## 14 | Documentação complementar

- [README principal do projeto](../../README.md)
- [Registro de decisões metodológicas](../../docs/DECISIONS.md)
- [Documentação das fontes de dados](../../docs/DATA_SOURCES.md)

---

**Chilli Beans | Expansão Inteligente**

Projeto independente de portfólio profissional.

Dados que revelam territórios.
Inteligência que conecta mercados.