from pathlib import Path

import geopandas as gpd
import pandas as pd


# CONFIGURAÇÕES

BASE_PATH = Path(
    "data/raw/ibge_geospatial_2025"
)

STATES_PATH = (
    BASE_PATH
    / "states"
    / "BR_UF_2025.shp"
)

MUNICIPALITIES_PATH = (
    BASE_PATH
    / "municipalities"
    / "BR_Municipios_2025.shp"
)

ANALYTICAL_PATH = Path(
    "data/processed/municipal_commercial_intelligence.csv"
)


# INSPEÇÃO GEOGRÁFICA

def inspect_geodataframe(name, data):

    print("\n" + "=" * 65)

    print(name)

    print("=" * 65)

    print(f"\nRegistros: {len(data)}")

    print(f"Colunas: {len(data.columns)}")

    print("\nATRIBUTOS DISPONÍVEIS")

    for column in data.columns:

        print(f"- {column}: {data[column].dtype}")

    print("\nSISTEMA DE REFERÊNCIA")

    print(f"CRS: {data.crs}")

    print(
        f"EPSG: "
        f"{data.crs.to_epsg() if data.crs else None}"
    )

    print("\nTIPOS DE GEOMETRIA")

    print(
        data.geometry.geom_type
        .value_counts(dropna=False)
        .to_string()
    )

    missing = data.geometry.isna()

    empty = data.geometry.is_empty

    invalid = (
        ~data.geometry.is_valid
        & ~missing
        & ~empty
    )

    print("\nQUALIDADE GEOMÉTRICA")

    print(f"Geometrias ausentes: {missing.sum()}")

    print(f"Geometrias vazias: {empty.sum()}")

    print(f"Geometrias inválidas: {invalid.sum()}")

    if invalid.any():

        print("\nREGISTROS COM GEOMETRIA INVÁLIDA")

        print(
            data.loc[invalid]
            .drop(columns="geometry")
            .to_string(index=False)
        )

    print("\nLIMITES GEOGRÁFICOS")

    min_x, min_y, max_x, max_y = data.total_bounds

    print(f"Longitude mínima: {min_x:.6f}")

    print(f"Latitude mínima: {min_y:.6f}")

    print(f"Longitude máxima: {max_x:.6f}")

    print(f"Latitude máxima: {max_y:.6f}")

    print("\nAMOSTRA DOS ATRIBUTOS")

    print(
        data.drop(columns="geometry")
        .head(5)
        .to_string(index=False)
    )

    return {

        "missing": int(missing.sum()),

        "empty": int(empty.sum()),

        "invalid": int(invalid.sum())

    }


# PROCESSAMENTO PRINCIPAL

def main():

    print("=" * 65)

    print("CHILLI BEANS - INSPEÇÃO GEOESPACIAL")

    print("=" * 65)

    print("\nCarregando malha estadual...")

    states = gpd.read_file(STATES_PATH)

    print("Carregando malha municipal...")

    municipalities = gpd.read_file(
        MUNICIPALITIES_PATH
    )

    print("Carregando base analítica...")

    analytical = pd.read_csv(

        ANALYTICAL_PATH,

        dtype={"ibge_code": str},

        encoding="utf-8-sig"

    )

    state_quality = inspect_geodataframe(

        "MALHA ESTADUAL",

        states

    )

    municipal_quality = inspect_geodataframe(

        "MALHA MUNICIPAL",

        municipalities

    )

    # CÓDIGOS GEOGRÁFICOS

    state_codes = (
        states["SIGLA_UF"]
        .astype("string")
        .str.strip()
    )

    municipal_codes = (
        municipalities["CD_MUN"]
        .astype("string")
        .str.strip()
    )

    analytical_codes = (
        analytical["ibge_code"]
        .astype("string")
        .str.strip()
    )

    geographic_code_set = set(
        municipal_codes.dropna()
    )

    analytical_code_set = set(
        analytical_codes.dropna()
    )

    # CORRESPONDÊNCIA TERRITORIAL

    matched_codes = (

        geographic_code_set

        & analytical_code_set

    )

    geographic_only = (

        geographic_code_set

        - analytical_code_set

    )

    analytical_only = (

        analytical_code_set

        - geographic_code_set

    )

    print("\n" + "=" * 65)

    print("CORRESPONDÊNCIA TERRITORIAL")

    print("=" * 65)

    print(
        f"\nCódigos na malha geográfica: "
        f"{len(geographic_code_set)}"
    )

    print(
        f"Códigos na base analítica: "
        f"{len(analytical_code_set)}"
    )

    print(
        f"Códigos correspondentes: "
        f"{len(matched_codes)}"
    )

    print(
        f"Códigos exclusivos da malha: "
        f"{len(geographic_only)}"
    )

    print(
        f"Códigos exclusivos da base analítica: "
        f"{len(analytical_only)}"
    )

    coverage = (

        len(matched_codes)
        / len(analytical_code_set)
        * 100

        if analytical_code_set else 0

    )

    print(
        f"Correspondência territorial: "
        f"{coverage:.2f}%"
    )

    print("\nREGISTROS EXCLUSIVOS DA MALHA")

    extra_records = municipalities.loc[

        municipal_codes.isin(geographic_only)

    ]

    if extra_records.empty:

        print("Nenhum.")

    else:

        print(
            extra_records
            .drop(columns="geometry")
            .to_string(index=False)
        )

    print("\nREGISTROS EXCLUSIVOS DA BASE ANALÍTICA")

    missing_records = analytical.loc[

        analytical_codes.isin(analytical_only)

    ]

    if missing_records.empty:

        print("Nenhum.")

    else:

        print(
            missing_records[
                ["ibge_code", "city", "state"]
            ].to_string(index=False)
        )

    # CORRESPONDÊNCIA ESTADUAL

    geographic_states = set(
        state_codes.dropna()
    )

    analytical_states = set(
        analytical["state"].dropna()
    )

    print("\nCORRESPONDÊNCIA ESTADUAL")

    print(
        f"UFs na malha: "
        f"{len(geographic_states)}"
    )

    print(
        f"UFs na base analítica: "
        f"{len(analytical_states)}"
    )

    print(
        f"UFs correspondentes: "
        f"{len(geographic_states & analytical_states)}"
    )

    # VALIDAÇÕES PRELIMINARES

    checks = {

        "27 registros estaduais":
            len(states) == 27,

        "5573 registros geográficos municipais":
            len(municipalities) == 5573,

        "5571 registros analíticos":
            len(analytical) == 5571,

        "Siglas estaduais preenchidas e únicas":
            state_codes.notna().all()
            and state_codes.is_unique,

        "Códigos geográficos preenchidos e únicos":
            municipal_codes.notna().all()
            and municipal_codes.is_unique,

        "Códigos analíticos preenchidos e únicos":
            analytical_codes.notna().all()
            and analytical_codes.is_unique,

        "Códigos geográficos com sete dígitos":
            municipal_codes.str.fullmatch(
                r"[0-9]{7}"
            ).fillna(False).all(),

        "CRS estadual EPSG:4674":
            states.crs is not None
            and states.crs.to_epsg() == 4674,

        "CRS municipal EPSG:4674":
            municipalities.crs is not None
            and municipalities.crs.to_epsg() == 4674,

        "Geometrias estaduais presentes":
            state_quality["missing"] == 0
            and state_quality["empty"] == 0,

        "Geometrias municipais presentes":
            municipal_quality["missing"] == 0
            and municipal_quality["empty"] == 0,

        "Geometrias estaduais válidas":
            state_quality["invalid"] == 0,

        "Geometrias municipais válidas":
            municipal_quality["invalid"] == 0,

        "Todas as UFs correspondentes":
            geographic_states == analytical_states,

        "Todos os códigos analíticos correspondentes":
            len(matched_codes) == 5571
            and not analytical_only,

        "Dois registros adicionais na malha":
            len(geographic_only) == 2

    }

    print("\n" + "=" * 65)

    print("VALIDAÇÕES PRELIMINARES")

    print("=" * 65)

    for description, passed in checks.items():

        status = "OK" if passed else "ATENÇÃO"

        print(f"[{status}] {description}")

    print(
        f"\nValidações aprovadas: "
        f"{sum(checks.values())}/{len(checks)}"
    )

    print("\nINSPEÇÃO CONCLUÍDA")

    print("Nenhum arquivo de origem foi alterado.")

    print("=" * 65)


if __name__ == "__main__":

    main()