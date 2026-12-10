from pathlib import Path

import pandas as pd


# =====================================================
# CONFIGURAÇÕES
# =====================================================

INPUT_PATH = Path(
    "data/processed/"
    "municipal_commercial_intelligence.csv"
)

OUTPUT_DIR = Path(
    "data/processed/diagnostics"
)

EXPECTED_MUNICIPALITIES = 5571
EXPECTED_RECORDS = 769
EXPECTED_ACTIVE = 358
EXPECTED_STORES = 481
EXPECTED_KIOSKS = 245
EXPECTED_UNKNOWN = 43

INCOME_GROUPS = ["a", "b", "c", "d"]

PRIORITIES = {
    "priority_1": "Grupos B + C",
    "priority_2": "Grupo D",
    "priority_3": "Grupo A"
}

POPULATION_BINS = [
    0,
    10000,
    20000,
    50000,
    100000,
    200000,
    500000,
    1000000,
    float("inf")
]

POPULATION_LABELS = [
    "Até 10 mil",
    "Mais de 10 até 20 mil",
    "Mais de 20 até 50 mil",
    "Mais de 50 até 100 mil",
    "Mais de 100 até 200 mil",
    "Mais de 200 até 500 mil",
    "Mais de 500 mil até 1 milhão",
    "Mais de 1 milhão"
]


# =====================================================
# FORMATAÇÃO
# =====================================================

def format_integer(value):

    if pd.isna(value):
        return "Não disponível"

    return f"{int(value):,}".replace(",", ".")


def format_decimal(value, decimals=2):

    if pd.isna(value):
        return "Não disponível"

    return (
        f"{value:,.{decimals}f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


def percentage(numerator, denominator):

    if pd.isna(denominator) or denominator <= 0:
        return float("nan")

    return numerator / denominator * 100


# =====================================================
# CARREGAMENTO
# =====================================================

def load_data():

    df = pd.read_csv(
        INPUT_PATH,
        dtype={"ibge_code": str}
    )

    return df


# =====================================================
# VALIDAÇÃO DA BASE
# =====================================================

def validate_data(df):

    required_columns = [

        "ibge_code",
        "city",
        "state",
        "region",

        "population",
        "population_reference_year",

        "income_total_residents",
        "income_reference_year",

        "general_attraction_index",
        "clothing_footwear_attraction_index",

        "urban_hierarchy_name",

        "commercial_records",
        "store_records",
        "kiosk_records",
        "unknown_format_records",

        "commercial_records_per_100k"

    ]

    for group in INCOME_GROUPS:

        required_columns.extend([
            f"income_group_{group}_count",
            f"income_group_{group}_pct"
        ])

    missing_columns = [

        column
        for column in required_columns
        if column not in df.columns

    ]

    if missing_columns:

        raise ValueError(
            f"Colunas ausentes: {missing_columns}"
        )

    commercial_columns = [
        "commercial_records",
        "store_records",
        "kiosk_records",
        "unknown_format_records"
    ]

    counts = df[commercial_columns]

    format_total = (

        df["store_records"]
        + df["kiosk_records"]
        + df["unknown_format_records"]

    )

    checks = {

        "Colunas obrigatórias presentes":
            not missing_columns,

        "5571 territórios municipais":
            len(df) == EXPECTED_MUNICIPALITIES,

        "Códigos municipais únicos":
            df["ibge_code"].is_unique,

        "Códigos municipais preenchidos":
            df["ibge_code"].notna().all(),

        "População válida":
            df["population"].notna().all()
            and df["population"].gt(0).all(),

        "População nacional preservada":
            df["population"].sum() == 214211951,

        "Registros comerciais preenchidos":
            counts.notna().all().all(),

        "Registros comerciais não negativos":
            counts.ge(0).all().all(),

        "Registros comerciais inteiros":
            counts.mod(1).eq(0).all().all(),

        "769 registros comerciais":
            df["commercial_records"].sum()
            == EXPECTED_RECORDS,

        "481 registros de lojas":
            df["store_records"].sum()
            == EXPECTED_STORES,

        "245 registros de quiosques":
            df["kiosk_records"].sum()
            == EXPECTED_KIOSKS,

        "43 registros sem formato identificado":
            df["unknown_format_records"].sum()
            == EXPECTED_UNKNOWN,

        "Formatos reconciliados por município":
            format_total.eq(
                df["commercial_records"]
            ).all(),

        "358 territórios com presença":
            df["commercial_records"].gt(0).sum()
            == EXPECTED_ACTIVE,

        "5213 territórios sem presença":
            df["commercial_records"].eq(0).sum()
            == 5213,

        "279 territórios com lojas":
            df["store_records"].gt(0).sum()
            == 279,

        "138 territórios com quiosques":
            df["kiosk_records"].gt(0).sum()
            == 138,

        "5570 territórios com dados de renda":
            df["income_total_residents"]
            .notna().sum() == 5570

    }

    print("\nVALIDAÇÕES DA BASE")

    for description, passed in checks.items():

        status = "OK" if passed else "ERRO"

        print(f"[{status}] {description}")

    print(
        f"\nValidações aprovadas: "
        f"{sum(checks.values())}/{len(checks)}"
    )

    if not all(checks.values()):

        raise ValueError(
            "Base inconsistente. "
            "Diagnóstico interrompido."
        )


# =====================================================
# PRIORIDADES ECONÔMICAS
# =====================================================

def build_income_priorities(df):

    df = df.copy()

    # Prioridade 1: grupos B + C.

    df["income_priority_1_count"] = (

        df["income_group_b_count"]
        + df["income_group_c_count"]

    )

    # Prioridade 2: grupo D.

    df["income_priority_2_count"] = (
        df["income_group_d_count"]
    )

    # Prioridade 3: grupo A.

    df["income_priority_3_count"] = (
        df["income_group_a_count"]
    )

    # O denominador pertence ao universo
    # original do indicador de renda.

    denominator = df[
        "income_total_residents"
    ].where(
        df["income_total_residents"] > 0
    )

    for priority in PRIORITIES:

        count_column = (
            f"income_{priority}_count"
        )

        pct_column = (
            f"income_{priority}_pct"
        )

        df[pct_column] = (

            df[count_column]
            / denominator
            * 100

        )

    return df


# =====================================================
# FAIXAS POPULACIONAIS
# =====================================================

def build_population_groups(df):

    df = df.copy()

    df["population_group"] = pd.cut(

        df["population"],

        bins=POPULATION_BINS,

        labels=POPULATION_LABELS,

        include_lowest=True,

        right=True

    )

    return df


# =====================================================
# UNIVERSOS COMPARATIVOS
# =====================================================

def build_universes(df):

    return {

        "brazil":
            df.copy(),

        "with_presence":
            df.loc[
                df["commercial_records"] > 0
            ].copy(),

        "without_presence":
            df.loc[
                df["commercial_records"] == 0
            ].copy(),

        "with_stores":
            df.loc[
                df["store_records"] > 0
            ].copy(),

        "with_kiosks":
            df.loc[
                df["kiosk_records"] > 0
            ].copy()

    }


# =====================================================
# RESUMO DOS UNIVERSOS
# =====================================================

def build_profile_summary(universes):

    rows = []

    for name, group in universes.items():

        rows.append({

            "universe": name,

            "municipalities": len(group),

            "population":
                group["population"].sum(),

            "commercial_records":
                group["commercial_records"].sum(),

            "store_records":
                group["store_records"].sum(),

            "kiosk_records":
                group["kiosk_records"].sum(),

            "unknown_format_records":
                group["unknown_format_records"].sum(),

            "municipalities_with_income":
                group["income_total_residents"]
                .notna().sum(),

            "municipalities_with_attraction":
                group[
                    "clothing_footwear_attraction_index"
                ].notna().sum(),

            "municipalities_with_hierarchy":
                group["urban_hierarchy_name"]
                .notna().sum(),

            "population_median":
                group["population"].median(),

            "population_mean":
                group["population"].mean()

        })

    return pd.DataFrame(rows)


# =====================================================
# ESTATÍSTICAS DESCRITIVAS
# =====================================================

def build_descriptive_statistics(universes):

    indicators = [

        "population",

        "income_priority_1_count",
        "income_priority_1_pct",

        "income_priority_2_count",
        "income_priority_2_pct",

        "income_priority_3_count",
        "income_priority_3_pct",

        "general_attraction_index",
        "clothing_footwear_attraction_index",

        "commercial_records",
        "store_records",
        "kiosk_records",

        "commercial_records_per_100k"

    ]

    rows = []

    for name, group in universes.items():

        for indicator in indicators:

            values = pd.to_numeric(

                group[indicator],

                errors="raise"

            ).dropna()

            rows.append({

                "universe": name,

                "indicator": indicator,

                "municipalities_total":
                    len(group),

                "valid_observations":
                    len(values),

                "missing_observations":
                    len(group) - len(values),

                "minimum":
                    values.min(),

                "q1":
                    values.quantile(0.25),

                "median":
                    values.median(),

                "mean":
                    values.mean(),

                "q3":
                    values.quantile(0.75),

                "maximum":
                    values.max(),

                "standard_deviation":
                    values.std()

            })

    return pd.DataFrame(rows)


# =====================================================
# DISTRIBUIÇÃO POPULACIONAL
# =====================================================

def build_population_distribution(df):

    rows = []

    for population_group in POPULATION_LABELS:

        group = df.loc[

            df["population_group"]
            == population_group

        ]

        total = len(group)

        active = group[
            "commercial_records"
        ].gt(0).sum()

        stores = group[
            "store_records"
        ].gt(0).sum()

        kiosks = group[
            "kiosk_records"
        ].gt(0).sum()

        rows.append({

            "population_group":
                population_group,

            "municipalities":
                total,

            "municipalities_with_presence":
                active,

            "municipalities_without_presence":
                total - active,

            "municipalities_with_stores":
                stores,

            "municipalities_with_kiosks":
                kiosks,

            "presence_pct":
                percentage(active, total),

            "share_of_active_municipalities_pct":
                percentage(active, EXPECTED_ACTIVE),

            "population":
                group["population"].sum(),

            "commercial_records":
                group["commercial_records"].sum(),

            "store_records":
                group["store_records"].sum(),

            "kiosk_records":
                group["kiosk_records"].sum()

        })

    return pd.DataFrame(rows)


# =====================================================
# HIERARQUIA URBANA
# =====================================================

def build_urban_hierarchy_profile(df):

    working = df.copy()

    # Ausência de classificação não é
    # interpretada como baixa hierarquia.

    working["hierarchy_analysis"] = (

        working["urban_hierarchy_name"]
        .fillna("Não disponível")

    )

    rows = []

    for hierarchy, group in working.groupby(
        "hierarchy_analysis"
    ):

        total = len(group)

        active = group[
            "commercial_records"
        ].gt(0).sum()

        rows.append({

            "urban_hierarchy":
                hierarchy,

            "municipalities":
                total,

            "municipalities_with_presence":
                active,

            "municipalities_without_presence":
                total - active,

            "presence_pct":
                percentage(active, total),

            "population":
                group["population"].sum(),

            "commercial_records":
                group["commercial_records"].sum(),

            "store_records":
                group["store_records"].sum(),

            "kiosk_records":
                group["kiosk_records"].sum(),

            "municipalities_with_stores":
                group["store_records"].gt(0).sum(),

            "municipalities_with_kiosks":
                group["kiosk_records"].gt(0).sum()

        })

    return pd.DataFrame(rows)


# =====================================================
# PERFIL ECONÔMICO
# =====================================================

def build_income_profile(universes):

    rows = []

    for name, group in universes.items():

        for priority, description in PRIORITIES.items():

            count_column = (
                f"income_{priority}_count"
            )

            pct_column = (
                f"income_{priority}_pct"
            )

            valid = group.loc[

                group[count_column].notna()

                & group["income_total_residents"]
                .notna()

                & group["income_total_residents"]
                .gt(0)

            ]

            total_income_residents = valid[
                "income_total_residents"
            ].sum(min_count=1)

            priority_residents = valid[
                count_column
            ].sum(min_count=1)

            rows.append({

                "universe":
                    name,

                "economic_priority":
                    priority,

                "income_groups":
                    description,

                "municipalities_total":
                    len(group),

                "municipalities_with_data":
                    len(valid),

                "municipalities_without_data":
                    len(group) - len(valid),

                "income_reference_population":
                    total_income_residents,

                "priority_residents":
                    priority_residents,

                "aggregate_share_pct":
                    percentage(
                        priority_residents,
                        total_income_residents
                    ),

                "municipal_share_mean_pct":
                    valid[pct_column].mean(),

                "municipal_share_median_pct":
                    valid[pct_column].median(),

                "municipal_count_median":
                    valid[count_column].median()

            })

    return pd.DataFrame(rows)


# =====================================================
# VALIDAÇÃO DOS RESULTADOS
# =====================================================

def validate_results(
    df,
    universes,
    summary,
    statistics,
    population_distribution,
    hierarchy,
    income
):

    original_groups_total = df[

        [
            f"income_group_{group}_count"
            for group in INCOME_GROUPS
        ]

    ].sum(
        axis=1,
        min_count=4
    )

    priority_total = df[

        [
            f"income_{priority}_count"
            for priority in PRIORITIES
        ]

    ].sum(
        axis=1,
        min_count=3
    )

    missing_income = df[
        "income_total_residents"
    ].isna()

    priority_columns = [

        f"income_{priority}_{suffix}"

        for priority in PRIORITIES

        for suffix in ["count", "pct"]

    ]

    active = universes["with_presence"]

    inactive = universes["without_presence"]

    checks = {

        "Cinco universos construídos":
            len(universes) == 5,

        "Cinco resumos gerados":
            len(summary) == 5,

        "Universos de presença reconciliados":
            len(active) + len(inactive)
            == len(df),

        "Universos de presença sem interseção":
            set(active["ibge_code"]).isdisjoint(
                inactive["ibge_code"]
            ),

        "Prioridades econômicas reconciliadas":
            priority_total.equals(
                original_groups_total
            )
            or (

                priority_total.eq(
                    original_groups_total
                )

                | (

                    priority_total.isna()

                    & original_groups_total.isna()

                )

            ).all(),

        "Ausências de renda preservadas":
            df.loc[
                missing_income,
                priority_columns
            ].isna().all().all(),

        "Todos os municípios classificados por população":
            df["population_group"].notna().all(),

        "Distribuição populacional reconciliada":
            population_distribution[
                "municipalities"
            ].sum() == len(df),

        "Presença por população reconciliada":
            population_distribution[
                "municipalities_with_presence"
            ].sum() == EXPECTED_ACTIVE,

        "Registros por população reconciliados":
            population_distribution[
                "commercial_records"
            ].sum() == EXPECTED_RECORDS,

        "Hierarquia urbana reconciliada":
            hierarchy["municipalities"].sum()
            == len(df),

        "Presença por hierarquia reconciliada":
            hierarchy[
                "municipalities_with_presence"
            ].sum() == EXPECTED_ACTIVE,

        "Registros por hierarquia reconciliados":
            hierarchy["commercial_records"].sum()
            == EXPECTED_RECORDS,

        "65 estatísticas descritivas geradas":
            len(statistics) == 65,

        "Observações estatísticas reconciliadas":
            (

                statistics["valid_observations"]

                + statistics["missing_observations"]

            ).eq(
                statistics["municipalities_total"]
            ).all(),

        "15 perfis econômicos gerados":
            len(income) == 15

    }

    print("\nVALIDAÇÕES DOS RESULTADOS")

    for description, passed in checks.items():

        status = "OK" if passed else "ERRO"

        print(f"[{status}] {description}")

    print(

        f"\nValidações aprovadas: "
        f"{sum(checks.values())}/{len(checks)}"

    )

    if not all(checks.values()):

        raise ValueError(
            "Resultados inconsistentes. "
            "Exportação interrompida."
        )


# =====================================================
# RELATÓRIO NO TERMINAL
# =====================================================

def print_diagnostics(
    universes,
    statistics,
    population_distribution,
    hierarchy,
    income
):

    labels = {

        "brazil": "Brasil",

        "with_presence": "Com presença",

        "without_presence": "Sem presença",

        "with_stores": "Com lojas",

        "with_kiosks": "Com quiosques"

    }

    print("\n" + "=" * 65)

    print("DIAGNÓSTICO 01 — PERFIL POPULACIONAL")

    print("=" * 65)

    for name, group in universes.items():

        print(f"\n{labels[name]}")

        print(
            "Municípios:",
            format_integer(len(group))
        )

        print(
            "População mínima:",
            format_integer(
                group["population"].min()
            )
        )

        print(
            "Q1:",
            format_decimal(
                group["population"].quantile(0.25),
                1
            )
        )

        print(
            "Mediana:",
            format_decimal(
                group["population"].median(),
                1
            )
        )

        print(
            "Média:",
            format_decimal(
                group["population"].mean(),
                1
            )
        )

        print(
            "Q3:",
            format_decimal(
                group["population"].quantile(0.75),
                1
            )
        )

        print(
            "População máxima:",
            format_integer(
                group["population"].max()
            )
        )

    print("\n" + "=" * 65)

    print("DIAGNÓSTICO 02 — DISTRIBUIÇÃO POPULACIONAL")

    print("=" * 65)

    for _, row in population_distribution.iterrows():

        print(f'\n{row["population_group"]}')

        print(
            "Total de municípios:",
            format_integer(
                row["municipalities"]
            )
        )

        print(
            "Com presença:",
            format_integer(
                row["municipalities_with_presence"]
            )
        )

        print(
            "Sem presença:",
            format_integer(
                row["municipalities_without_presence"]
            )
        )

        print(
            "Presença na faixa:",
            format_decimal(
                row["presence_pct"]
            ) + "%"
        )

    print("\n" + "=" * 65)

    print("DIAGNÓSTICO 03 — PERFIL ECONÔMICO")

    print("=" * 65)

    for name in universes:

        print(f"\n{labels[name]}")

        selected = income.loc[
            income["universe"] == name
        ]

        for _, row in selected.iterrows():

            print(
                f'\n{row["income_groups"]}'
            )

            print(
                "Pessoas:",
                format_integer(
                    row["priority_residents"]
                )
            )

            print(
                "Participação agregada:",
                format_decimal(
                    row["aggregate_share_pct"]
                ) + "%"
            )

            print(
                "Mediana percentual municipal:",
                format_decimal(
                    row["municipal_share_median_pct"]
                ) + "%"
            )

    print("\n" + "=" * 65)

    print("DIAGNÓSTICO 04 — HIERARQUIA URBANA")

    print("=" * 65)

    for _, row in hierarchy.iterrows():

        print(f'\n{row["urban_hierarchy"]}')

        print(
            "Total:",
            format_integer(
                row["municipalities"]
            )
        )

        print(
            "Com presença:",
            format_integer(
                row["municipalities_with_presence"]
            )
        )

        print(
            "Presença percentual:",
            format_decimal(
                row["presence_pct"]
            ) + "%"
        )

    print("\n" + "=" * 65)

    print("DIAGNÓSTICO 05 — ATRAÇÃO COMERCIAL")

    print("=" * 65)

    attraction = statistics.loc[

        statistics["indicator"]
        == "clothing_footwear_attraction_index"

    ]

    for _, row in attraction.iterrows():

        print(
            f'\n{labels[row["universe"]]}'
        )

        print(
            "Observações válidas:",
            format_integer(
                row["valid_observations"]
            )
        )

        print(
            "Dados indisponíveis:",
            format_integer(
                row["missing_observations"]
            )
        )

        print(
            "Q1:",
            format_decimal(row["q1"])
        )

        print(
            "Mediana:",
            format_decimal(row["median"])
        )

        print(
            "Q3:",
            format_decimal(row["q3"])
        )

        print(
            "Média:",
            format_decimal(row["mean"])
        )

    print("\n" + "=" * 65)

    print("DIAGNÓSTICO 06 — INTENSIDADE COMERCIAL")

    print("=" * 65)

    intensity = statistics.loc[

        statistics["indicator"]
        == "commercial_records_per_100k"

    ]

    for _, row in intensity.iterrows():

        print(
            f'\n{labels[row["universe"]]}'
        )

        print(
            "Mediana por 100 mil habitantes:",
            format_decimal(row["median"])
        )

        print(
            "Q1:",
            format_decimal(row["q1"])
        )

        print(
            "Q3:",
            format_decimal(row["q3"])
        )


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

    print("=" * 65)

    print("CHILLI BEANS - INTELIGÊNCIA DE EXPANSÃO")

    print("DIAGNÓSTICO DO PERFIL COMERCIAL")

    print("=" * 65)

    df = load_data()

    validate_data(df)

    df = build_income_priorities(df)

    df = build_population_groups(df)

    universes = build_universes(df)

    summary = build_profile_summary(
        universes
    )

    statistics = build_descriptive_statistics(
        universes
    )

    population_distribution = (
        build_population_distribution(df)
    )

    hierarchy = build_urban_hierarchy_profile(
        df
    )

    income = build_income_profile(
        universes
    )

    validate_results(

        df,

        universes,

        summary,

        statistics,

        population_distribution,

        hierarchy,

        income

    )

    print_diagnostics(

        universes,

        statistics,

        population_distribution,

        hierarchy,

        income

    )

    outputs = {

        "municipal_profile.csv":
            df,

        "profile_summary.csv":
            summary,

        "descriptive_statistics.csv":
            statistics,

        "population_distribution.csv":
            population_distribution,

        "urban_hierarchy_profile.csv":
            hierarchy,

        "income_profile.csv":
            income

    }

    export_results(outputs)

    print("\n" + "=" * 65)

    print("DIAGNÓSTICO COMERCIAL CONCLUÍDO")

    print("=" * 65)


if __name__ == "__main__":

    main()