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