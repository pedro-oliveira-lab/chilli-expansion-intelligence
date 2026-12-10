
from pathlib import Path

import pandas as pd


# =====================================================
# CONFIGURAÇÕES
# =====================================================

INPUT_PATH = Path(
    "data/processed/opportunities/"
    "unserved_market_profile.csv"
)

REFERENCE_PATH = Path(
    "data/processed/opportunities/"
    "market_reference_profile.csv"
)

OUTPUT_DIR = Path(
    "data/processed/opportunities"
)

EXPECTED_MARKETS = 5213

INDICATORS = {

    "population": "População",

    "income_priority_1_count":
        "Quantidade B+C",

    "income_priority_1_pct":
        "Percentual B+C",

    "income_priority_2_count":
        "Quantidade D",

    "income_priority_2_pct":
        "Percentual D",

    "clothing_footwear_attraction_index":
        "Atração comercial"

}

INCOME_GROUPS = {

    "income_group_a_count": [

        "income_without_income",
        "income_up_to_025_sm",
        "income_025_to_05_sm",
        "income_05_to_1_sm"

    ],

    "income_group_b_count": [

        "income_1_to_2_sm"

    ],

    "income_group_c_count": [

        "income_2_to_3_sm",
        "income_3_to_5_sm"

    ],

    "income_group_d_count": [

        "income_5_to_10_sm",
        "income_10_to_15_sm",
        "income_15_to_20_sm",
        "income_above_20_sm"

    ]

}

BANDS = [

    "F1",
    "F2",
    "F3",
    "F4",
    "N/D"

]

BAND_LABELS = {

    "F1": "Faixa inferior",

    "F2": "Faixa intermediária inferior",

    "F3": "Faixa intermediária superior",

    "F4": "Faixa superior",

    "N/D": "Não disponível"

}


# =====================================================
# FORMATAÇÃO
# =====================================================

def format_number(value, decimals=0):

    if pd.isna(value):
        return "N/D"

    return (
        f"{value:,.{decimals}f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


# =====================================================
# VALIDAÇÕES
# =====================================================

def run_checks(title, checks):

    print(f"\n{title}")

    for description, passed in checks.items():

        status = "OK" if passed else "ERRO"

        print(f"[{status}] {description}")

    print(
        f"\nValidações aprovadas: "
        f"{sum(checks.values())}/{len(checks)}"
    )

    if not all(checks.values()):

        raise ValueError(
            "Validações não aprovadas. "
            "Processamento interrompido."
        )


def load_data():

    markets = pd.read_csv(

        INPUT_PATH,

        dtype={
            "ibge_code": str,
            "arrangement_code": str
        }

    )

    reference = pd.read_csv(
        REFERENCE_PATH
    )

    required = [

        "ibge_code",
        "city",
        "state",
        "commercial_records",
        "arrangement_code",
        "other_identified_members_records",
        "income_total_residents",
        "income_priority_3_count",
        "income_priority_3_pct"

    ] + list(INDICATORS)

    for group, columns in INCOME_GROUPS.items():

        required.append(group)

        required.extend(columns)

    missing = [

        column
        for column in required
        if column not in markets.columns

    ]

    if missing:

        raise ValueError(
            f"Colunas obrigatórias ausentes: {missing}"
        )

    return markets, reference


def validate_input(markets, reference):

    selected_reference = reference.loc[

        reference["indicator"].isin(INDICATORS)

    ]

    checks = {

        "5213 mercados sem presença":
            len(markets) == EXPECTED_MARKETS,

        "Códigos municipais únicos":
            markets["ibge_code"].is_unique,

        "Códigos municipais preenchidos":
            markets["ibge_code"].notna().all(),

        "Ausência comercial preservada":
            markets["commercial_records"].eq(0).all(),

        "População válida":
            markets["population"].notna().all()
            and markets["population"].gt(0).all(),

        "Referências estatísticas únicas":
            reference["indicator"].is_unique,

        "Seis referências disponíveis":
            len(selected_reference) == len(INDICATORS),

        "Quartis preenchidos":
            selected_reference[
                ["q1", "median", "q3"]
            ].notna().all().all(),

        "Quartis em ordem crescente":
            (
                selected_reference["q1"]
                <= selected_reference["median"]
            ).all()
            and (
                selected_reference["median"]
                <= selected_reference["q3"]
            ).all(),

        "Indicadores não negativos":
            all(
                markets[column].dropna().ge(0).all()
                for column in INDICATORS
            ),

        "Percentuais econômicos válidos":
            all(
                markets[column]
                .dropna()
                .between(0, 100)
                .all()
                for column in [
                    "income_priority_1_pct",
                    "income_priority_2_pct",
                    "income_priority_3_pct"
                ]
            ),

        "Ausência de renda preservada":
            markets["income_priority_1_count"]
            .isna().sum() == 1,

        "Ausência de atração preservada":
            markets[
                "clothing_footwear_attraction_index"
            ].isna().sum() == 293

    }

    run_checks(
        "VALIDAÇÕES DA BASE",
        checks
    )


# =====================================================
# AUDITORIA DOS GRUPOS ECONÔMICOS
# =====================================================

def equal_with_missing(actual, expected):

    return (

        actual.eq(expected)

        | (

            actual.isna()
            & expected.isna()

        )

    )


def validate_income_groups(markets):

    checks = {}

    for group, columns in INCOME_GROUPS.items():

        expected = markets[columns].sum(

            axis=1,

            min_count=len(columns)

        )

        matches = equal_with_missing(

            markets[group],

            expected

        )

        checks[
            f"Composição original de {group}"
        ] = matches.all()

        if not matches.all():

            print(
                f"\nDivergências em {group}: "
                f"{(~matches).sum()}"
            )

            sample = markets.loc[

                ~matches,

                ["ibge_code", "city", "state", group]

            ].copy()

            sample["expected_count"] = expected.loc[
                ~matches
            ]

            print(
                sample.head(10).to_string(index=False)
            )

    priorities = {

        "income_priority_1_count": (

            markets["income_group_b_count"]
            + markets["income_group_c_count"]

        ),

        "income_priority_2_count":
            markets["income_group_d_count"],

        "income_priority_3_count":
            markets["income_group_a_count"]

    }

    for column, expected in priorities.items():

        checks[
            f"Reconciliação de {column}"
        ] = equal_with_missing(

            markets[column],

            expected

        ).all()

    run_checks(

        "AUDITORIA DOS GRUPOS ECONÔMICOS",

        checks

    )


# =====================================================
# CLASSIFICAÇÃO COMPARATIVA
# =====================================================

def classify_band(value, q1, median, q3):

    if pd.isna(value):
        return "N/D"

    if value < q1:
        return "F1"

    if value < median:
        return "F2"

    if value <= q3:
        return "F3"

    return "F4"


def build_comparison(markets, reference):

    result = markets.copy()

    reference = reference.set_index(
        "indicator"
    )

    for indicator in INDICATORS:

        q1 = reference.loc[indicator, "q1"]

        median = reference.loc[indicator, "median"]

        q3 = reference.loc[indicator, "q3"]

        result[f"{indicator}_band"] = (

            result[indicator].apply(

                lambda value: classify_band(
                    value,
                    q1,
                    median,
                    q3
                )

            )

        )

    return result


# =====================================================
# CONTEXTO TERRITORIAL
# =====================================================

def classify_territorial_context(row):

    if pd.isna(row["arrangement_code"]):

        return "Vínculo não identificado"

    records = row[
        "other_identified_members_records"
    ]

    if pd.isna(records):

        return "Contexto indisponível"

    if records == 0:

        return "Sem registros no arranjo identificado"

    return "Com registros no arranjo identificado"


def add_territorial_context(comparison):

    result = comparison.copy()

    result["territorial_context"] = result.apply(

        classify_territorial_context,

        axis=1

    )

    return result


# =====================================================
# DISTRIBUIÇÃO DAS FAIXAS
# =====================================================

def build_distribution(comparison):

    rows = []

    for indicator, label in INDICATORS.items():

        column = f"{indicator}_band"

        for band in BANDS:

            selected = comparison.loc[

                comparison[column].eq(band)

            ]

            rows.append({

                "indicator": indicator,

                "indicator_label": label,

                "band": band,

                "band_label": BAND_LABELS[band],

                "municipalities": len(selected),

                "municipalities_pct": (
                    len(selected)
                    / len(comparison)
                    * 100
                )

            })

    return pd.DataFrame(rows)


# =====================================================
# PERSPECTIVAS COMPLEMENTARES
# =====================================================

def build_market_views(comparison):

    result = comparison.copy()

    upper_bands = ["F3", "F4"]

    result["demographic_reference"] = (

        result["population_band"]
        .isin(upper_bands)

    )

    result["economic_volume_reference"] = (

        result["income_priority_1_count_band"]
        .isin(upper_bands)

    )

    result["economic_concentration_reference"] = (

        result["income_priority_1_pct_band"]
        .isin(upper_bands)

    )

    result["regional_attraction_reference"] = (

        result[
            "clothing_footwear_attraction_index_band"
        ].isin(upper_bands)

    )

    result["secondary_economic_reference"] = (

        result["income_priority_2_count_band"]
        .isin(upper_bands)

        &

        result["income_priority_2_pct_band"]
        .isin(upper_bands)

    )

    # As perspectivas podem se sobrepor.
    # Não constituem critérios de elegibilidade.

    views = {

        "demographic_economic": (

            result["demographic_reference"]

            & result["economic_volume_reference"]

        ),

        "regional_economic": (

            result["regional_attraction_reference"]

            & result["economic_volume_reference"]

        ),

        "economic_consistency": (

            result["economic_volume_reference"]

            & result["economic_concentration_reference"]

        ),

        "multidimensional": (

            result["demographic_reference"]

            & result["economic_volume_reference"]

            & result["regional_attraction_reference"]

        ),

        "regional_alternative": (

            result["regional_attraction_reference"]

            & result["economic_concentration_reference"]

            & result["population_band"].isin(
                ["F1", "F2"]
            )

        )

    }

    for name, mask in views.items():

        result[f"view_{name}"] = mask

    return result


def build_view_summary(comparison):

    rows = []

    view_columns = [

        column

        for column in comparison.columns

        if column.startswith("view_")

    ]

    for column in view_columns:

        selected = comparison.loc[

            comparison[column]

        ]

        rows.append({

            "view": column.removeprefix("view_"),

            "municipalities": len(selected),

            "population":
                selected["population"].sum(),

            "income_priority_1_count":
                selected[
                    "income_priority_1_count"
                ].sum(min_count=1),

            "with_arrangement_records": (

                selected[
                    "other_identified_members_records"
                ].gt(0).sum()

            ),

            "without_arrangement_records": (

                selected[
                    "other_identified_members_records"
                ].eq(0).sum()

            ),

            "without_arrangement_context": (

                selected[
                    "other_identified_members_records"
                ].isna().sum()

            )

        })

    return pd.DataFrame(rows)


# =====================================================
# MERCADOS PARA INVESTIGAÇÃO
# =====================================================

def build_investigation_pool(comparison):

    view_columns = [

        column

        for column in comparison.columns

        if column.startswith("view_")

    ]

    selected = comparison.loc[

        comparison[view_columns].any(axis=1)

    ].copy()

    # Ordenação para leitura, não para recomendação.

    return selected.sort_values(

        ["state", "city", "ibge_code"]

    ).reset_index(drop=True)


# =====================================================
# VALIDAÇÕES DOS RESULTADOS
# =====================================================

def validate_results(
    markets,
    comparison,
    distribution,
    summary,
    pool
):

    band_columns = [

        f"{indicator}_band"

        for indicator in INDICATORS

    ]

    checks = {

        "5213 mercados preservados":
            len(comparison) == EXPECTED_MARKETS,

        "Códigos únicos preservados":
            comparison["ibge_code"].is_unique,

        "Códigos territoriais reconciliados":
            set(markets["ibge_code"])
            == set(comparison["ibge_code"]),

        "Ausência comercial preservada":
            comparison["commercial_records"]
            .eq(0).all(),

        "Seis classificações construídas":
            all(
                column in comparison.columns
                for column in band_columns
            ),

        "Faixas comparativas válidas":
            comparison[band_columns]
            .isin(BANDS).all().all(),

        "Dados indisponíveis preservados":
            all(

                comparison[indicator].isna().eq(

                    comparison[
                        f"{indicator}_band"
                    ].eq("N/D")

                ).all()

                for indicator in INDICATORS

            ),

        "30 distribuições construídas":
            len(distribution)
            == len(INDICATORS) * len(BANDS),

        "Distribuições reconciliadas":
            distribution.groupby("indicator")[
                "municipalities"
            ].sum().eq(EXPECTED_MARKETS).all(),

        "Cinco perspectivas construídas":
            len(summary) == 5,

        "Contextos territoriais reconciliados":
            (

                summary["with_arrangement_records"]

                + summary["without_arrangement_records"]

                + summary["without_arrangement_context"]

            ).eq(summary["municipalities"]).all(),

        "Mercados de investigação únicos":
            pool["ibge_code"].is_unique,

        "Mercados de investigação válidos":
            pool["commercial_records"].eq(0).all(),

        "Contexto territorial ausente preservado":
            comparison.loc[

                comparison["arrangement_code"].isna(),

                "territorial_context"

            ].eq("Vínculo não identificado").all(),

        "Indicadores originais preservados":
            comparison[markets.columns].equals(
                markets
            )

    }

    run_checks(

        "VALIDAÇÕES DOS RESULTADOS",

        checks

    )


# =====================================================
# RELATÓRIO
# =====================================================

def print_distribution(distribution):

    print("\n" + "=" * 75)

    print("DISTRIBUIÇÃO COMPARATIVA")

    print("=" * 75)

    for indicator, label in INDICATORS.items():

        print(f"\n{label.upper()}")

        selected = distribution.loc[

            distribution["indicator"].eq(indicator)

        ]

        for _, row in selected.iterrows():

            print(

                f'{row["band"]}'

                f' | {row["band_label"]}'

                f' | {format_number(row["municipalities"])}'

                f' ({format_number(row["municipalities_pct"], 2)}%)'

            )


def print_market(row):

    print(
        f'\n{row["city"]} - {row["state"]}'
    )

    for indicator, label in INDICATORS.items():

        decimals = (

            2 if indicator.endswith("_pct")

            or indicator.endswith("_index")

            else 0

        )

        print(

            f'  {label}: '

            f'{format_number(row[indicator], decimals)}'

            f' | {row[f"{indicator}_band"]}'

        )

    print(

        f'  Contexto: '

        f'{row["territorial_context"]}'

    )

    print(

        f'  Registros em outros membros: '

        f'{format_number(row["other_identified_members_records"])}'

    )


def print_report(comparison, summary, pool):

    print("\n" + "=" * 75)

    print("PERSPECTIVAS DE INVESTIGAÇÃO")

    print("=" * 75)

    for _, row in summary.iterrows():

        print(

            f'\n{row["view"]}'

            f'\n  Municípios: '

            f'{format_number(row["municipalities"])}'

            f'\n  Com registros no arranjo: '

            f'{row["with_arrangement_records"]}'

            f'\n  Sem registros no arranjo: '

            f'{row["without_arrangement_records"]}'

            f'\n  Sem contexto identificado: '

            f'{row["without_arrangement_context"]}'

        )

    print(

        f"\nMercados distintos para investigação: "
        f"{len(pool)}"

    )

    print("\n" + "=" * 75)

    print("MERCADOS MULTIDIMENSIONAIS")

    print("=" * 75)

    multidimensional = comparison.loc[

        comparison["view_multidimensional"]

    ].sort_values(

        ["state", "city"]

    )

    for _, row in multidimensional.iterrows():

        print_market(row)

    print("\n" + "=" * 75)

    print("MERCADOS REGIONAIS ALTERNATIVOS")

    print("=" * 75)

    regional = comparison.loc[

        comparison["view_regional_alternative"]

    ].sort_values(

        ["state", "city"]

    )

    for _, row in regional.iterrows():

        print_market(row)

    print("\n" + "=" * 75)

    print("ACOMPANHAMENTO DOS DESTAQUES ANTERIORES")

    print("=" * 75)

    highlights = {

        ("Macapá", "AP"),

        ("Americana", "SP"),

        ("Belford Roxo", "RJ"),

        ("Santa Cruz do Sul", "RS"),

        ("Lajeado", "RS"),

        ("Rio do Sul", "SC"),

        ("Nova Serrana", "MG")

    }

    for _, row in comparison.iterrows():

        if (row["city"], row["state"]) in highlights:

            print_market(row)


# =====================================================
# EXPORTAÇÃO
# =====================================================

def export_results(outputs):

    OUTPUT_DIR.mkdir(

        parents=True,

        exist_ok=True

    )

    print("\nARQUIVOS EXPORTADOS")

    for filename, table in outputs.items():

        path = OUTPUT_DIR / filename

        table.to_csv(

            path,

            index=False,

            encoding="utf-8-sig"

        )

        print(

            f"- {path} "

            f"({len(table)} registros)"

        )


# =====================================================
# PROCESSAMENTO PRINCIPAL
# =====================================================

def main():

    print("=" * 75)

    print("CHILLI BEANS - INTELIGÊNCIA DE EXPANSÃO")

    print("MATRIZ COMPARATIVA DE MERCADOS")

    print("=" * 75)

    markets, reference = load_data()

    validate_input(markets, reference)

    validate_income_groups(markets)

    comparison = build_comparison(

        markets,

        reference

    )

    comparison = add_territorial_context(
        comparison
    )

    comparison = build_market_views(
        comparison
    )

    distribution = build_distribution(
        comparison
    )

    summary = build_view_summary(
        comparison
    )

    pool = build_investigation_pool(
        comparison
    )

    validate_results(

        markets,

        comparison,

        distribution,

        summary,

        pool

    )

    print_distribution(distribution)

    print_report(

        comparison,

        summary,

        pool

    )

    outputs = {

        "market_comparison.csv":
            comparison,

        "market_band_distribution.csv":
            distribution,

        "market_view_summary.csv":
            summary,

        "market_investigation_pool.csv":
            pool

    }

    export_results(outputs)

    print("\n" + "=" * 75)

    print("MATRIZ COMPARATIVA CONCLUÍDA")

    print("=" * 75)


if __name__ == "__main__":

    main()
