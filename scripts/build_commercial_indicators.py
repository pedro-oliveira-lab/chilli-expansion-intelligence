import csv

from pathlib import Path
from collections import Counter, defaultdict
from math import isclose


# CONFIGURAÇÕES

SNAPSHOT_DATE = "2026-12-09"

EXPECTED_MUNICIPALITIES = 5571
EXPECTED_COMMERCIAL_RECORDS = 769
EXPECTED_MUNICIPALITIES_WITH_PRESENCE = 358
EXPECTED_MUNICIPALITIES_WITHOUT_PRESENCE = 5213
EXPECTED_TERRITORIAL_COLUMNS = 43

EXPECTED_FORMATS = {
    "Loja": 481,
    "Quiosque": 245,
    "Não identificado": 43
}

TERRITORIAL_PATH = Path(
    "data/processed/ibge_territorial_intelligence.csv"
)

COMMERCIAL_PATH = Path(
    "data/processed/chilli_beans/commercial_municipalities.csv"
)

OUTPUT_PATH = Path(
    "data/processed/municipal_commercial_intelligence.csv"
)

COMMERCIAL_FIELDS = [
    "commercial_snapshot_date",
    "commercial_records",
    "store_records",
    "kiosk_records",
    "unknown_format_records",
    "commercial_presence",
    "store_presence",
    "kiosk_presence",
    "store_share_pct",
    "kiosk_share_pct",
    "unknown_format_share_pct",
    "commercial_records_per_100k",
    "population_per_commercial_record"
]


# LEITURA DOS ARQUIVOS

def load_csv(path):

    with path.open(
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        return list(reader), reader.fieldnames


# FUNÇÕES AUXILIARES

def parse_population(value):

    try:

        population = int(value)

        if population <= 0:
            return None

        return population

    except (ValueError, TypeError):

        return None


def calculate_percentage(value, total):

    if total == 0:
        return None

    return round(value / total * 100, 6)


# AGREGAÇÃO COMERCIAL POR MUNICÍPIO

def aggregate_commercial_records(
    records, valid_codes, *, expected_snapshot_date=SNAPSHOT_DATE
):

    municipal_counts = defaultdict(Counter)

    for record in records:

        record_id = record["snapshot_record_id"]

        if record["snapshot_date"] != expected_snapshot_date:

            raise ValueError(
                f"Data incompatível: {record_id}"
            )

        if record["match_status"] != "matched":

            raise ValueError(
                f"Registro não associado: {record_id}"
            )

        code = record["ibge_code"]

        if code not in valid_codes:

            raise ValueError(
                f"Código IBGE inválido: {code}"
            )

        unit_format = record["format"]

        if unit_format not in EXPECTED_FORMATS:

            raise ValueError(
                f"Formato comercial inesperado: {unit_format}"
            )

        municipal_counts[code][unit_format] += 1

    return municipal_counts


# CONSTRUÇÃO DOS INDICADORES

def build_indicators(
    municipality, counts, *, snapshot_date=SNAPSHOT_DATE
):

    stores = counts["Loja"]

    kiosks = counts["Quiosque"]

    unknown = counts["Não identificado"]

    total = stores + kiosks + unknown

    population = parse_population(
        municipality["population"]
    )

    records_per_100k = None

    population_per_record = None

    if population is not None:

        records_per_100k = round(
            total / population * 100000,
            6
        )

        if total > 0:

            population_per_record = round(
                population / total,
                6
            )

    indicators = {

        "commercial_snapshot_date": snapshot_date,

        "commercial_records": total,

        "store_records": stores,

        "kiosk_records": kiosks,

        "unknown_format_records": unknown,

        "commercial_presence": total > 0,

        "store_presence": stores > 0,

        "kiosk_presence": kiosks > 0,

        "store_share_pct": calculate_percentage(
            stores,
            total
        ),

        "kiosk_share_pct": calculate_percentage(
            kiosks,
            total
        ),

        "unknown_format_share_pct": calculate_percentage(
            unknown,
            total
        ),

        "commercial_records_per_100k": records_per_100k,

        "population_per_commercial_record":
            population_per_record

    }

    return {
        **municipality,
        **indicators
    }


# VALIDAÇÃO DOS INDICADORES

def validate_format_percentages(record):

    total = record["commercial_records"]

    percentages = [

        record["store_share_pct"],

        record["kiosk_share_pct"],

        record["unknown_format_share_pct"]

    ]

    if total == 0:

        return all(
            value is None
            for value in percentages
        )

    expected = [

        record["store_records"] / total * 100,

        record["kiosk_records"] / total * 100,

        record["unknown_format_records"] / total * 100

    ]

    if any(value is None for value in percentages):

        return False

    return (

        all(
            isclose(
                actual,
                target,
                rel_tol=0,
                abs_tol=0.000001
            )
            for actual, target in zip(
                percentages,
                expected
            )
        )

        and isclose(
            sum(percentages),
            100,
            rel_tol=0,
            abs_tol=0.000003
        )

    )


def validate_population_indicators(record):

    population = parse_population(
        record["population"]
    )

    total = record["commercial_records"]

    rate = record["commercial_records_per_100k"]

    population_per_record = (
        record["population_per_commercial_record"]
    )

    if population is None:

        return (

            rate is None

            and population_per_record is None

        )

    expected_rate = total / population * 100000

    if rate is None:

        return False

    if not isclose(
        rate,
        expected_rate,
        rel_tol=0,
        abs_tol=0.000001
    ):

        return False

    if total == 0:

        return population_per_record is None

    if population_per_record is None:

        return False

    return isclose(

        population_per_record,

        population / total,

        rel_tol=0,

        abs_tol=0.000001

    )


# PROCESSAMENTO PRINCIPAL

def main():

    print("=" * 65)

    print("CHILLI BEANS - INTELIGÊNCIA COMERCIAL MUNICIPAL")

    print("=" * 65)

    territorial_records, territorial_fields = load_csv(
        TERRITORIAL_PATH
    )

    commercial_records, commercial_fields = load_csv(
        COMMERCIAL_PATH
    )

    valid_codes = {
        record["ibge_code"]
        for record in territorial_records
    }

    if len(valid_codes) != len(territorial_records):

        raise ValueError(
            "A base territorial contém códigos IBGE duplicados."
        )

    overlapping_fields = (
        set(territorial_fields)
        & set(COMMERCIAL_FIELDS)
    )

    if overlapping_fields:

        raise ValueError(
            f"Colunas comerciais já existentes: "
            f"{overlapping_fields}"
        )

    territorial_by_code = {

        record["ibge_code"]: record

        for record in territorial_records

    }

    print(
        f"\nMunicípios na base territorial: "
        f"{len(territorial_records)}"
    )

    print(
        f"Registros na base comercial: "
        f"{len(commercial_records)}"
    )

    municipal_counts = aggregate_commercial_records(

        commercial_records,

        valid_codes

    )

    enriched_records = []

    for municipality in territorial_records:

        code = municipality["ibge_code"]

        counts = municipal_counts.get(
            code,
            Counter()
        )

        enriched = build_indicators(
            municipality,
            counts
        )

        enriched_records.append(enriched)

    # RESULTADOS CONSOLIDADOS

    total_records = sum(

        record["commercial_records"]

        for record in enriched_records

    )

    total_stores = sum(

        record["store_records"]

        for record in enriched_records

    )

    total_kiosks = sum(

        record["kiosk_records"]

        for record in enriched_records

    )

    total_unknown = sum(

        record["unknown_format_records"]

        for record in enriched_records

    )

    with_presence = [

        record

        for record in enriched_records

        if record["commercial_presence"]

    ]

    without_presence = [

        record

        for record in enriched_records

        if not record["commercial_presence"]

    ]

    municipalities_with_stores = sum(

        record["store_presence"]

        for record in enriched_records

    )

    municipalities_with_kiosks = sum(

        record["kiosk_presence"]

        for record in enriched_records

    )

    population_total = sum(

        parse_population(record["population"]) or 0

        for record in enriched_records

    )

    population_with_presence = sum(

        parse_population(record["population"]) or 0

        for record in with_presence

    )

    population_without_presence = sum(

        parse_population(record["population"]) or 0

        for record in without_presence

    )

    coverage = (

        len(with_presence) / len(enriched_records) * 100

        if enriched_records else 0

    )

    population_coverage = (

        population_with_presence / population_total * 100

        if population_total > 0 else 0

    )

    print("\nPRESENÇA COMERCIAL")

    print(f"Total de registros: {total_records}")

    print(f"Lojas: {total_stores}")

    print(f"Quiosques: {total_kiosks}")

    print(f"Formato não identificado: {total_unknown}")

    print(
        f"Municípios com presença registrada: "
        f"{len(with_presence)}"
    )

    print(
        f"Municípios sem presença registrada: "
        f"{len(without_presence)}"
    )

    print(
        f"Municípios com lojas: "
        f"{municipalities_with_stores}"
    )

    print(
        f"Municípios com quiosques: "
        f"{municipalities_with_kiosks}"
    )

    print(f"Cobertura municipal: {coverage:.2f}%")

    print("\nCONTEXTO POPULACIONAL")

    print(
        f"População total da base: "
        f"{population_total:,}"
    )

    print(
        f"População em municípios com presença: "
        f"{population_with_presence:,}"
    )

    print(
        f"População em municípios sem presença: "
        f"{population_without_presence:,}"
    )

    print(
        f"Percentual populacional em municípios "
        f"com presença: {population_coverage:.2f}%"
    )

    # RECONCILIAÇÃO GEOGRÁFICA

    commercial_state_counts = Counter(

        record["state_ibge"]

        for record in commercial_records

    )

    aggregated_state_counts = Counter()

    for record in enriched_records:

        aggregated_state_counts[record["state"]] += (
            record["commercial_records"]
        )

    print("\nDISTRIBUIÇÃO POR UF")

    print(
        f"{'UF':<5}"
        f"{'Registros':>12}"
        f"{'Participação':>15}"
    )

    for state, count in sorted(

        aggregated_state_counts.items(),

        key=lambda item: (-item[1], item[0])

    ):

        share = (

            count / total_records * 100

            if total_records else 0

        )

        print(
            f"{state:<5}"
            f"{count:>12}"
            f"{share:>14.2f}%"
        )

    # MAIORES CONCENTRAÇÕES MUNICIPAIS

    top_municipalities = sorted(

        with_presence,

        key=lambda record: (

            -record["commercial_records"],

            record["ibge_code"]

        )

    )[:15]

    print("\nTOP 15 - CONCENTRAÇÃO COMERCIAL")

    print(

        f"{'Município':<28}"

        f"{'UF':<5}"

        f"{'Total':>7}"

        f"{'Lojas':>8}"

        f"{'Quiosques':>11}"

        f"{'N/I':>6}"

    )

    for record in top_municipalities:

        print(

            f"{record['city']:<28}"

            f"{record['state']:<5}"

            f"{record['commercial_records']:>7}"

            f"{record['store_records']:>8}"

            f"{record['kiosk_records']:>11}"

            f"{record['unknown_format_records']:>6}"

        )

    # VALIDAÇÕES

    output_fields = (

        territorial_fields + COMMERCIAL_FIELDS

    )

    checks = {

        "Base territorial com 5571 municípios":
            len(territorial_records)
            == EXPECTED_MUNICIPALITIES,

        "Base territorial com 43 colunas":
            len(territorial_fields)
            == EXPECTED_TERRITORIAL_COLUMNS,

        "Base comercial com 769 registros":
            len(commercial_records)
            == EXPECTED_COMMERCIAL_RECORDS,

        "Identificadores comerciais únicos":
            len({
                record["snapshot_record_id"]
                for record in commercial_records
            }) == len(commercial_records),

        "Todos os municípios preservados":
            len(enriched_records)
            == len(territorial_records),

        "Códigos municipais preservados":
            {
                record["ibge_code"]
                for record in enriched_records
            } == valid_codes,

        "Códigos municipais únicos":
            len({
                record["ibge_code"]
                for record in enriched_records
            }) == len(enriched_records),

        "Todos os dados territoriais preservados":
            all(
                all(
                    record[field]
                    == territorial_by_code[
                        record["ibge_code"]
                    ][field]
                    for field in territorial_fields
                )
                for record in enriched_records
            ),

        "Total comercial reconciliado":
            total_records
            == EXPECTED_COMMERCIAL_RECORDS,

        "Total de lojas reconciliado":
            total_stores
            == EXPECTED_FORMATS["Loja"],

        "Total de quiosques reconciliado":
            total_kiosks
            == EXPECTED_FORMATS["Quiosque"],

        "Formatos desconhecidos reconciliados":
            total_unknown
            == EXPECTED_FORMATS["Não identificado"],

        "Formatos reconciliados por município":
            all(
                record["commercial_records"]
                == record["store_records"]
                + record["kiosk_records"]
                + record["unknown_format_records"]
                for record in enriched_records
            ),

        "358 municípios com presença registrada":
            len(with_presence)
            == EXPECTED_MUNICIPALITIES_WITH_PRESENCE,

        "5213 municípios sem presença registrada":
            len(without_presence)
            == EXPECTED_MUNICIPALITIES_WITHOUT_PRESENCE,

        "Presença comercial consistente":
            all(
                record["commercial_presence"]
                == (record["commercial_records"] > 0)
                for record in enriched_records
            ),

        "Presença de lojas consistente":
            all(
                record["store_presence"]
                == (record["store_records"] > 0)
                for record in enriched_records
            ),

        "Presença de quiosques consistente":
            all(
                record["kiosk_presence"]
                == (record["kiosk_records"] > 0)
                for record in enriched_records
            ),

        "Percentuais comerciais consistentes":
            all(
                validate_format_percentages(record)
                for record in enriched_records
            ),

        "Indicadores populacionais consistentes":
            all(
                validate_population_indicators(record)
                for record in enriched_records
            ),

        "Distribuição geográfica reconciliada":
            all(
                aggregated_state_counts[state]
                == commercial_state_counts[state]
                for state in (
                    set(aggregated_state_counts)
                    | set(commercial_state_counts)
                )
            ),

        "População total reconciliada":
            population_with_presence
            + population_without_presence
            == population_total,

        "13 indicadores comerciais adicionados":
            len(COMMERCIAL_FIELDS) == 13,

        "Base final com 56 colunas":
            len(output_fields) == 56,

        "Estrutura de saída consistente":
            all(
                set(record.keys()) == set(output_fields)
                for record in enriched_records
            )

    }

    print("\nVALIDAÇÕES")

    for description, passed in checks.items():

        status = "OK" if passed else "FALHA"

        print(f"[{status}] {description}")

    print(

        f"\nValidações aprovadas: "

        f"{sum(checks.values())}/{len(checks)}"

    )

    if not all(checks.values()):

        raise RuntimeError(

            "Processamento interrompido. "

            "O arquivo de saída não foi atualizado."

        )

    # EXPORTAÇÃO

    OUTPUT_PATH.parent.mkdir(

        parents=True,

        exist_ok=True

    )

    with OUTPUT_PATH.open(

        "w",

        encoding="utf-8-sig",

        newline=""

    ) as file:

        writer = csv.DictWriter(

            file,

            fieldnames=output_fields

        )

        writer.writeheader()

        writer.writerows(enriched_records)

    print("\nEXPORTAÇÃO CONCLUÍDA")

    print(f"Arquivo: {OUTPUT_PATH}")

    print(f"Registros: {len(enriched_records)}")

    print(f"Colunas: {len(output_fields)}")

    print("=" * 65)


if __name__ == "__main__":

    main()