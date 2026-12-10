from pathlib import Path

import pandas as pd


# =====================================================
# CONFIGURAÇÕES
# =====================================================

INPUT_PATH = Path(
    "data/processed/diagnostics/municipal_profile.csv"
)

OUTPUT_DIR = Path(
    "data/processed/opportunities"
)

TOP_N = 15
EXCEPTION_N = 4

EXPECTED_TOTAL = 5571
EXPECTED_ACTIVE = 358
EXPECTED_INACTIVE = 5213
EXPECTED_RECORDS = 769

PERSPECTIVES = {

    "population": {
        "indicator": "population",
        "label": "Dimensão demográfica"
    },

    "commercial_attraction": {
        "indicator": "clothing_footwear_attraction_index",
        "label": "Atração comercial"
    },

    "economic_volume": {
        "indicator": "income_priority_1_count",
        "label": "Dimensão econômica"
    },

    "economic_concentration": {
        "indicator": "income_priority_1_pct",
        "label": "Concentração econômica"
    }

}

PROFILE_COLUMNS = [

    "ibge_code",
    "city",
    "state",
    "region",

    "population",
    "population_reference_year",

    "income_reference_year",
    "income_priority_1_count",
    "income_priority_1_pct",
    "income_priority_2_count",
    "income_priority_2_pct",
    "income_priority_3_count",
    "income_priority_3_pct",

    "regic_reference_year",
    "general_attraction_index",
    "clothing_footwear_attraction_index",
    "urban_hierarchy_name",

    "arrangement_code",
    "arrangement_name",

    "commercial_records",
    "store_records",
    "kiosk_records",
    "unknown_format_records",
    "commercial_records_per_100k",

    "commercial_snapshot_date"

]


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
# CARREGAMENTO
# =====================================================

def load_data():

    df = pd.read_csv(

        INPUT_PATH,

        dtype={
            "ibge_code": str,
            "arrangement_code": str
        }

    )

    missing = [

        column
        for column in PROFILE_COLUMNS
        if column not in df.columns

    ]

    if missing:

        raise ValueError(
            f"Colunas obrigatórias ausentes: {missing}"
        )

    return df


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


def validate_input(df):

    counts = df[

        [
            "commercial_records",
            "store_records",
            "kiosk_records",
            "unknown_format_records"
        ]

    ]

    checks = {

        "5571 territórios":
            len(df) == EXPECTED_TOTAL,

        "Códigos municipais únicos":
            df["ibge_code"].is_unique,

        "Códigos municipais preenchidos":
            df["ibge_code"].notna().all(),

        "População válida":
            df["population"].notna().all()
            and df["population"].gt(0).all(),

        "Registros comerciais válidos":
            counts.notna().all().all()
            and counts.ge(0).all().all()
            and counts.mod(1).eq(0).all().all(),

        "769 registros comerciais":
            df["commercial_records"].sum()
            == EXPECTED_RECORDS,

        "358 territórios com presença":
            df["commercial_records"].gt(0).sum()
            == EXPECTED_ACTIVE,

        "5213 territórios sem presença":
            df["commercial_records"].eq(0).sum()
            == EXPECTED_INACTIVE,

        "Formatos comerciais reconciliados":
            (

                df["store_records"]
                + df["kiosk_records"]
                + df["unknown_format_records"]

            ).eq(df["commercial_records"]).all(),

        "Ausência de renda preservada":
            df["income_priority_1_count"]
            .isna().sum() == 1,

        "Ausência de atração preservada":
            df["clothing_footwear_attraction_index"]
            .isna().sum() == 295

    }

    run_checks(
        "VALIDAÇÕES DA BASE",
        checks
    )


# =====================================================
# CONTEXTO DOS ARRANJOS POPULACIONAIS
# =====================================================

def add_arrangement_context(df):

    df = df.copy()

    identified = df.loc[

        df["arrangement_code"].notna()

    ].copy()

    identified["member_with_presence"] = (

        identified["commercial_records"] > 0

    ).astype(int)

    context = (

        identified

        .groupby("arrangement_code")

        .agg(

            arrangement_members_identified=(
                "ibge_code",
                "size"
            ),

            arrangement_members_with_presence=(
                "member_with_presence",
                "sum"
            ),

            arrangement_commercial_records=(
                "commercial_records",
                "sum"
            )

        )

        .reset_index()

    )

    df = df.merge(

        context,

        on="arrangement_code",

        how="left",

        validate="many_to_one"

    )

    df["other_identified_members_records"] = (

        df["arrangement_commercial_records"]

        - df["commercial_records"]

    )

    return df


# =====================================================
# REFERÊNCIAS DOS MERCADOS ATUAIS
# =====================================================

def build_reference_profile(active):

    indicators = [

        "population",

        "income_priority_1_count",
        "income_priority_1_pct",

        "income_priority_2_count",
        "income_priority_2_pct",

        "income_priority_3_count",
        "income_priority_3_pct",

        "clothing_footwear_attraction_index",

        "commercial_records_per_100k"

    ]

    rows = []

    for indicator in indicators:

        values = active[indicator].dropna()

        rows.append({

            "indicator": indicator,

            "valid_observations":
                len(values),

            "missing_observations":
                len(active) - len(values),

            "q1":
                values.quantile(0.25),

            "median":
                values.median(),

            "q3":
                values.quantile(0.75)

        })

    return pd.DataFrame(rows)


# =====================================================
# RANKINGS EXPLORATÓRIOS
# =====================================================

def build_rankings(inactive):

    rankings = []

    for name, config in PERSPECTIVES.items():

        indicator = config["indicator"]

        eligible = inactive.loc[

            inactive[indicator].notna()

        ].copy()

        selected = (

            eligible

            .sort_values(

                by=[indicator, "ibge_code"],

                ascending=[False, True]

            )

            .head(TOP_N)

            .copy()

        )

        selected.insert(

            0,

            "perspective",

            name

        )

        selected.insert(

            1,

            "perspective_label",

            config["label"]

        )

        selected.insert(

            2,

            "rank",

            range(1, len(selected) + 1)

        )

        selected["ranking_indicator"] = indicator

        selected["ranking_value"] = (

            selected[indicator]

        )

        rankings.append(selected)

    return pd.concat(

        rankings,

        ignore_index=True

    )


# =====================================================
# EXCEÇÕES COMERCIAIS
# =====================================================

def build_exceptions(active):

    selected = (

        active

        .sort_values(

            by=["population", "ibge_code"],

            ascending=[True, True]

        )

        .head(EXCEPTION_N)

        .copy()

    )

    selected.insert(

        0,

        "exception_rank",

        range(1, len(selected) + 1)

    )

    return selected


# =====================================================
# CONVERGÊNCIA DE EVIDÊNCIAS
# =====================================================

def build_convergence(rankings, inactive):

    appearances = (

        rankings

        .groupby("ibge_code")

        .agg(

            perspectives_count=(
                "perspective",
                "nunique"
            ),

            perspectives=(
                "perspective",
                lambda values: " | ".join(
                    sorted(set(values))
                )
            )

        )

        .reset_index()

    )

    positions = rankings.pivot(

        index="ibge_code",

        columns="perspective",

        values="rank"

    )

    positions = positions.rename(

        columns={

            name: f"rank_{name}"

            for name in PERSPECTIVES

        }

    ).reset_index()

    convergence = appearances.merge(

        positions,

        on="ibge_code",

        how="left",

        validate="one_to_one"

    )

    convergence = convergence.merge(

        inactive,

        on="ibge_code",

        how="left",

        validate="one_to_one"

    )

    return convergence.sort_values(

        by=[
            "perspectives_count",
            "population",
            "ibge_code"
        ],

        ascending=[False, False, True]

    ).reset_index(drop=True)


# =====================================================
# VALIDAÇÕES DOS RESULTADOS
# =====================================================

def validate_results(
    df,
    active,
    inactive,
    reference,
    rankings,
    exceptions,
    convergence
):

    context_missing = df[
        "arrangement_code"
    ].isna()

    context_columns = [

        "arrangement_members_identified",
        "arrangement_members_with_presence",
        "arrangement_commercial_records",
        "other_identified_members_records"

    ]

    checks = {

        "Universo territorial preservado":
            len(df) == EXPECTED_TOTAL,

        "Registros comerciais preservados":
            df["commercial_records"].sum()
            == EXPECTED_RECORDS,

        "Universos reconciliados":
            len(active) + len(inactive)
            == EXPECTED_TOTAL,

        "Universos sem interseção":
            set(active["ibge_code"]).isdisjoint(
                inactive["ibge_code"]
            ),

        "Nove referências estatísticas":
            len(reference) == 9,

        "Quatro perspectivas exploratórias":
            rankings["perspective"].nunique() == 4,

        "60 posições exploratórias":
            len(rankings) == TOP_N * 4,

        "15 municípios por perspectiva":
            rankings.groupby("perspective")
            .size().eq(TOP_N).all(),

        "Rankings sem presença registrada":
            rankings["commercial_records"].eq(0).all(),

        "Rankings sem indicadores ausentes":
            rankings["ranking_value"].notna().all(),

        "Rankings sem duplicidades internas":
            not rankings.duplicated(
                ["perspective", "ibge_code"]
            ).any(),

        "Quatro exceções identificadas":
            len(exceptions) == EXCEPTION_N,

        "Exceções com presença registrada":
            exceptions["commercial_records"].gt(0).all(),

        "Convergência sem duplicidades":
            convergence["ibge_code"].is_unique,

        "Convergência reconciliada":
            convergence["perspectives_count"].sum()
            == len(rankings),

        "Municípios convergentes reconciliados":
            len(convergence)
            == rankings["ibge_code"].nunique(),

        "Convergência sem presença registrada":
            convergence["commercial_records"]
            .eq(0).all(),

        "Contexto ausente preservado":
            df.loc[
                context_missing,
                context_columns
            ].isna().all().all(),

        "Registros de outros membros não negativos":
            df["other_identified_members_records"]
            .dropna().ge(0).all()

    }

    run_checks(

        "VALIDAÇÕES DOS RESULTADOS",

        checks

    )


# =====================================================
# RELATÓRIO
# =====================================================

def print_market(row):

    print(

        f'{row["city"]} - {row["state"]}'

        f' | Pop: {format_number(row["population"])}'

        f' | B+C: '
        f'{format_number(row["income_priority_1_count"])}'

        f' ({format_number(row["income_priority_1_pct"], 2)}%)'

        f' | IA: '
        f'{format_number(row["clothing_footwear_attraction_index"], 2)}'

        f' | Registros: '
        f'{format_number(row["commercial_records"])}'

    )

    if pd.notna(row["arrangement_code"]):

        print(

            f'    Arranjo: {row["arrangement_name"]}'

            f' | Registros em outros membros: '

            f'{format_number(row["other_identified_members_records"])}'

        )

    else:

        print(
            "    Arranjo: vínculo não identificado"
        )


def print_report(
    reference,
    rankings,
    exceptions,
    convergence
):

    print("\n" + "=" * 75)

    print("REFERÊNCIAS DOS MERCADOS ATUAIS")

    print("=" * 75)

    for _, row in reference.iterrows():

        print(

            f'{row["indicator"]}'

            f' | Q1: {format_number(row["q1"], 2)}'

            f' | Mediana: {format_number(row["median"], 2)}'

            f' | Q3: {format_number(row["q3"], 2)}'

        )

    for name, config in PERSPECTIVES.items():

        print("\n" + "=" * 75)

        print(
            config["label"].upper()
        )

        print("=" * 75)

        selected = rankings.loc[

            rankings["perspective"] == name

        ]

        for _, row in selected.iterrows():

            print(
                f'\nPosição {row["rank"]}'
            )

            print_market(row)

    print("\n" + "=" * 75)

    print("EXCEÇÕES — MENORES MERCADOS COM PRESENÇA")

    print("=" * 75)

    for _, row in exceptions.iterrows():

        print()

        print_market(row)

        print(

            f'    Lojas: {row["store_records"]}'

            f' | Quiosques: {row["kiosk_records"]}'

            f' | Não identificados: '

            f'{row["unknown_format_records"]}'

        )

    print("\n" + "=" * 75)

    print("CONVERGÊNCIA DE EVIDÊNCIAS")

    print("=" * 75)

    print(

        "Municípios distintos encontrados:",

        len(convergence)

    )

    for count in [4, 3, 2, 1]:

        total = convergence[
            "perspectives_count"
        ].eq(count).sum()

        print(

            f"Presentes em {count} perspectiva(s):",

            total

        )

    repeated = convergence.loc[

        convergence["perspectives_count"] >= 2

    ]

    for _, row in repeated.iterrows():

        print()

        print_market(row)

        print(

            f'    Perspectivas: '

            f'{row["perspectives_count"]}/4'

        )

        print(

            f'    {row["perspectives"]}'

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

    print("=" * 75)

    print("CHILLI BEANS - INTELIGÊNCIA DE EXPANSÃO")

    print("GARIMPO DE OPORTUNIDADES")

    print("=" * 75)

    df = load_data()

    validate_input(df)

    df = add_arrangement_context(df)

    active = df.loc[

        df["commercial_records"] > 0

    ].copy()

    inactive = df.loc[

        df["commercial_records"] == 0

    ].copy()

    reference = build_reference_profile(active)

    rankings = build_rankings(inactive)

    exceptions = build_exceptions(active)

    convergence = build_convergence(

        rankings,

        inactive

    )

    validate_results(

        df,

        active,

        inactive,

        reference,

        rankings,

        exceptions,

        convergence

    )

    print_report(

        reference,

        rankings,

        exceptions,

        convergence

    )

    outputs = {

        "market_reference_profile.csv":
            reference,

        "exploratory_rankings.csv":
            rankings,

        "commercial_exceptions.csv":
            exceptions,

        "market_convergence.csv":
            convergence,

        "unserved_market_profile.csv":
            inactive

    }

    export_results(outputs)

    print("\n" + "=" * 75)

    print("GARIMPO DE OPORTUNIDADES CONCLUÍDO")

    print("=" * 75)


if __name__ == "__main__":

    main()