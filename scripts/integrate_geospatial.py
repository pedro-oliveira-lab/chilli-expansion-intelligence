from pathlib import Path
from math import isclose

import geopandas as gpd
import pandas as pd

from pyproj import CRS
from pyproj.exceptions import CRSError


# CONFIGURAÇÕES

RAW_PATH = Path(
    "data/raw/ibge_geospatial_2025"
)

PROCESSED_PATH = Path(
    "data/processed"
)

STATES_PATH = (
    RAW_PATH
    / "states"
    / "BR_UF_2025.shp"
)

MUNICIPALITIES_PATH = (
    RAW_PATH
    / "municipalities"
    / "BR_Municipios_2025.shp"
)

ANALYTICAL_PATH = (
    PROCESSED_PATH
    / "municipal_commercial_intelligence.csv"
)

OUTPUT_DIR = (
    PROCESSED_PATH
    / "geospatial"
)

OUTPUT_PATH = (
    OUTPUT_DIR
    / "commercial_geospatial.gpkg"
)

TEMP_PATH = (
    OUTPUT_DIR
    / "commercial_geospatial_temp.gpkg"
)

EXPECTED_MUNICIPALITIES = 5571
EXPECTED_STATES = 27
EXPECTED_RECORDS = 769
EXPECTED_POPULATION = 214211951

EXPECTED_FORMATS = {
    "store_records": 481,
    "kiosk_records": 245,
    "unknown_format_records": 43
}

EXPECTED_STATE_RECORDS = {
    "AC": 3,
    "AL": 5,
    "AP": 0,
    "AM": 9,
    "BA": 40,
    "CE": 19,
    "DF": 19,
    "ES": 15,
    "GO": 27,
    "MA": 20,
    "MT": 23,
    "MS": 11,
    "MG": 80,
    "PA": 22,
    "PB": 12,
    "PR": 40,
    "PE": 26,
    "PI": 12,
    "RJ": 52,
    "RN": 13,
    "RS": 32,
    "RO": 9,
    "RR": 4,
    "SC": 42,
    "SP": 226,
    "SE": 3,
    "TO": 5
}

OPERATIONAL_CODES = {
    "4300001",
    "4300002"
}

COUNT_COLUMNS = [
    "commercial_records",
    "store_records",
    "kiosk_records",
    "unknown_format_records"
]


# PROJEÇÃO CARTOGRÁFICA

def get_projected_crs():

    try:

        crs = CRS.from_epsg(10857)

        print("\nProjeção EPSG:10857 disponível.")

        return crs

    except CRSError:

        print(
            "\nEPSG:10857 não disponível."
        )

        print(
            "Utilizando os parâmetros Albers "
            "documentados pelo IBGE."
        )

        return CRS.from_proj4(
            "+proj=aea "
            "+lat_0=-12 "
            "+lon_0=-54 "
            "+lat_1=-2 "
            "+lat_2=-22 "
            "+x_0=5000000 "
            "+y_0=10000000 "
            "+ellps=GRS80 "
            "+units=m "
            "+no_defs"
        )


# CARREGAMENTO DAS FONTES

def load_sources():

    print("\nCarregando malha estadual...")

    states = gpd.read_file(STATES_PATH)

    print("Carregando malha municipal...")

    municipalities = gpd.read_file(
        MUNICIPALITIES_PATH
    )

    print("Carregando inteligência comercial...")

    analytical = pd.read_csv(
        ANALYTICAL_PATH,
        dtype={"ibge_code": str},
        encoding="utf-8-sig"
    )

    states["SIGLA_UF"] = (
        states["SIGLA_UF"]
        .astype("string")
        .str.strip()
    )

    municipalities["CD_MUN"] = (
        municipalities["CD_MUN"]
        .astype("string")
        .str.strip()
    )

    analytical["ibge_code"] = (
        analytical["ibge_code"]
        .astype("string")
        .str.strip()
    )

    return states, municipalities, analytical


# INTEGRAÇÃO MUNICIPAL

def integrate_municipalities(
    municipalities,
    analytical
):

    geographic_codes = set(
        municipalities["CD_MUN"]
    )

    analytical_codes = set(
        analytical["ibge_code"]
    )

    extra_codes = (
        geographic_codes
        - analytical_codes
    )

    if extra_codes != OPERATIONAL_CODES:

        raise ValueError(
            "Registros geográficos adicionais "
            "diferentes dos esperados."
        )

    if analytical_codes - geographic_codes:

        raise ValueError(
            "Existem códigos analíticos "
            "sem correspondência geográfica."
        )

    geographic = municipalities.loc[
        municipalities["CD_MUN"].isin(
            analytical_codes
        ),
        [
            "CD_MUN",
            "NM_MUN",
            "SIGLA_UF",
            "AREA_KM2",
            "geometry"
        ]
    ].copy()

    geographic = geographic.rename(
        columns={
            "CD_MUN": "ibge_code",
            "NM_MUN": "geographic_city",
            "SIGLA_UF": "geographic_state",
            "AREA_KM2": "area_km2"
        }
    )

    integrated = geographic.merge(
        analytical,
        on="ibge_code",
        how="inner",
        validate="one_to_one"
    )

    return integrated


# AGREGAÇÃO ESTADUAL

def integrate_states(states, analytical):

    summary = (
        analytical
        .groupby("state", as_index=False)
        .agg(
            population=(
                "population", "sum"
            ),
            municipalities_count=(
                "ibge_code", "size"
            ),
            municipalities_with_presence=(
                "commercial_records",
                lambda values: (values > 0).sum()
            ),
            commercial_records=(
                "commercial_records", "sum"
            ),
            store_records=(
                "store_records", "sum"
            ),
            kiosk_records=(
                "kiosk_records", "sum"
            ),
            unknown_format_records=(
                "unknown_format_records", "sum"
            )
        )
    )

    summary["commercial_presence"] = (
        summary["commercial_records"] > 0
    )

    summary["municipal_coverage_pct"] = (
        summary["municipalities_with_presence"]
        / summary["municipalities_count"]
        * 100
    )

    summary["commercial_share_pct"] = (
        summary["commercial_records"]
        / summary["commercial_records"].sum()
        * 100
    )

    summary["commercial_records_per_100k"] = (
        summary["commercial_records"]
        / summary["population"].where(
            summary["population"] > 0
        )
        * 100000
    )

    summary["population_per_commercial_record"] = (
        summary["population"]
        / summary["commercial_records"].where(
            summary["commercial_records"] > 0
        )
    )

    summary["store_share_pct"] = (
        summary["store_records"]
        / summary["commercial_records"].where(
            summary["commercial_records"] > 0
        )
        * 100
    )

    summary["kiosk_share_pct"] = (
        summary["kiosk_records"]
        / summary["commercial_records"].where(
            summary["commercial_records"] > 0
        )
        * 100
    )

    summary["unknown_format_share_pct"] = (
        summary["unknown_format_records"]
        / summary["commercial_records"].where(
            summary["commercial_records"] > 0
        )
        * 100
    )

    summary["commercial_snapshot_date"] = (
        analytical["commercial_snapshot_date"]
        .iloc[0]
    )

    summary["population_reference_year"] = (
        analytical["population_reference_year"]
        .iloc[0]
    )

    geographic = states.rename(
        columns={
            "CD_UF": "state_code",
            "NM_UF": "state_name",
            "SIGLA_UF": "state",
            "CD_REGIAO": "region_code",
            "NM_REGIAO": "region",
            "SIGLA_RG": "region_abbreviation",
            "AREA_KM2": "area_km2"
        }
    )

    integrated = geographic.merge(
        summary,
        on="state",
        how="left",
        validate="one_to_one"
    )

    return integrated


# PONTOS REPRESENTATIVOS

def build_points(data):

    points = data.copy()

    points["geometry"] = (
        data.geometry.representative_point()
    )

    return points


# VALIDAÇÕES

def validate_layers(
    states,
    municipalities,
    state_points,
    municipality_points
):

    state_distribution = (
        states
        .set_index("state")["commercial_records"]
        .to_dict()
    )

    checks = {

        "27 registros estaduais":
            len(states) == EXPECTED_STATES,

        "5571 registros municipais":
            len(municipalities)
            == EXPECTED_MUNICIPALITIES,

        "Siglas estaduais únicas":
            states["state"].notna().all()
            and states["state"].is_unique,

        "Códigos municipais únicos":
            municipalities["ibge_code"].notna().all()
            and municipalities["ibge_code"].is_unique,

        "Correspondência das UFs municipais":
            (
                municipalities["state"]
                == municipalities["geographic_state"]
            ).all(),

        "769 registros na camada estadual":
            states["commercial_records"].sum()
            == EXPECTED_RECORDS,

        "769 registros na camada municipal":
            municipalities["commercial_records"].sum()
            == EXPECTED_RECORDS,

        "Formatos estaduais preservados":
            all(
                states[column].sum() == expected
                for column, expected
                in EXPECTED_FORMATS.items()
            ),

        "Formatos municipais preservados":
            all(
                municipalities[column].sum() == expected
                for column, expected
                in EXPECTED_FORMATS.items()
            ),

        "Distribuição estadual preservada":
            state_distribution
            == EXPECTED_STATE_RECORDS,

        "População estadual preservada":
            states["population"].sum()
            == EXPECTED_POPULATION,

        "População municipal preservada":
            municipalities["population"].sum()
            == EXPECTED_POPULATION,

        "358 municípios com presença":
            (
                municipalities["commercial_records"] > 0
            ).sum() == 358,

        "26 UFs com presença":
            (
                states["commercial_records"] > 0
            ).sum() == 26,

        "Amapá sem registros associados":
            state_distribution.get("AP") == 0,

        "Participação estadual total de 100%":
            isclose(
                states["commercial_share_pct"].sum(),
                100.0,
                abs_tol=0.000001
            ),

        "Áreas operacionais fora da análise":
            not municipalities["ibge_code"]
            .isin(OPERATIONAL_CODES).any(),

        "27 pontos estaduais":
            len(state_points) == EXPECTED_STATES,

        "5571 pontos municipais":
            len(municipality_points)
            == EXPECTED_MUNICIPALITIES,

        "Pontos estaduais dentro dos territórios":
            states.geometry.covers(
                state_points.geometry
            ).all(),

        "Pontos municipais dentro dos territórios":
            municipalities.geometry.covers(
                municipality_points.geometry
            ).all(),

        "Geometrias estaduais válidas":
            states.geometry.is_valid.all()
            and not states.geometry.is_empty.any(),

        "Geometrias municipais válidas":
            municipalities.geometry.is_valid.all()
            and not municipalities.geometry.is_empty.any(),

        "Projeção cartográfica consistente":
            states.crs is not None
            and states.crs.is_projected
            and states.crs == municipalities.crs
            and states.crs == state_points.crs
            and states.crs == municipality_points.crs

    }

    print("\n" + "=" * 65)

    print("VALIDAÇÕES DA INTEGRAÇÃO")

    print("=" * 65)

    for description, passed in checks.items():

        status = "OK" if passed else "ERRO"

        print(f"[{status}] {description}")

    print(
        f"\nValidações aprovadas: "
        f"{sum(checks.values())}/{len(checks)}"
    )

    if not all(checks.values()):

        raise ValueError(
            "Integração não aprovada. "
            "Exportação interrompida."
        )


# EXPORTAÇÃO GEOPACKAGE

def export_geopackage(layers):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    if TEMP_PATH.exists():

        TEMP_PATH.unlink()

    print("\nExportando GeoPackage...")

    try:

        for layer_name, data in layers.items():

            print(
                f"- {layer_name}: "
                f"{len(data)} registros"
            )

            data.to_file(
                TEMP_PATH,
                layer=layer_name,
                driver="GPKG",
                engine="pyogrio",
                index=False
            )

        saved_layers = gpd.list_layers(
            TEMP_PATH
        )

        if set(saved_layers["name"]) != set(layers):

            raise ValueError(
                "Camadas exportadas diferentes "
                "das esperadas."
            )

        for layer_name, original in layers.items():

            saved = gpd.read_file(
                TEMP_PATH,
                layer=layer_name
            )

            if len(saved) != len(original):

                raise ValueError(
                    f"Quantidade incorreta: {layer_name}"
                )

            if saved.crs != original.crs:

                raise ValueError(
                    f"CRS divergente: {layer_name}"
                )

            if (
                saved["commercial_records"].sum()
                != EXPECTED_RECORDS
            ):

                raise ValueError(
                    f"Total comercial divergente: "
                    f"{layer_name}"
                )

        TEMP_PATH.replace(OUTPUT_PATH)

    except Exception:

        if TEMP_PATH.exists():

            TEMP_PATH.unlink()

        raise

    print("\nCAMADAS EXPORTADAS")

    print(saved_layers.to_string(index=False))

    print(f"\nArquivo: {OUTPUT_PATH}")

    size_mib = (
        OUTPUT_PATH.stat().st_size
        / 1024 ** 2
    )

    print(f"Tamanho: {size_mib:.2f} MiB")

    print("Releitura das quatro camadas aprovada.")


# PROCESSAMENTO PRINCIPAL

def main():

    print("=" * 65)

    print("CHILLI BEANS - INTEGRAÇÃO GEOESPACIAL")

    print("=" * 65)

    states, municipalities, analytical = (
        load_sources()
    )

    required_numeric = [
        "population",
        *COUNT_COLUMNS
    ]

    for column in required_numeric:

        analytical[column] = pd.to_numeric(
            analytical[column],
            errors="raise"
        )

        values = analytical[column]

        if (
            values.isna().any()
            or (values < 0).any()
            or (values % 1 != 0).any()
        ):

            raise ValueError(
                f"Valores inválidos em {column}"
            )

    if not (
        analytical["commercial_records"]
        == analytical[
            [
                "store_records",
                "kiosk_records",
                "unknown_format_records"
            ]
        ].sum(axis=1)
    ).all():

        raise ValueError(
            "Divergência entre total e formatos."
        )

    for column in [
        "commercial_snapshot_date",
        "population_reference_year"
    ]:

        if (
            analytical[column].isna().any()
            or analytical[column].nunique() != 1
        ):

            raise ValueError(
                f"Referências inconsistentes: {column}"
            )

    print("\nIntegrando municípios...")

    municipal_data = integrate_municipalities(
        municipalities,
        analytical
    )

    print("Agregando indicadores estaduais...")

    state_data = integrate_states(
        states,
        analytical
    )

    projected_crs = get_projected_crs()

    print("\nTransformando sistemas de coordenadas...")

    state_data = state_data.to_crs(
        projected_crs
    )

    municipal_data = municipal_data.to_crs(
        projected_crs
    )

    print(f"Projeção: {projected_crs.name}")

    print("\nCalculando pontos representativos...")

    state_points = build_points(
        state_data
    )

    municipality_points = build_points(
        municipal_data
    )

    validate_layers(
        state_data,
        municipal_data,
        state_points,
        municipality_points
    )

    print("\n" + "=" * 65)

    print("DISTRIBUIÇÃO COMERCIAL ESTADUAL")

    print("=" * 65)

    summary = (
        state_data[
            [
                "state",
                "commercial_records",
                "store_records",
                "kiosk_records",
                "unknown_format_records"
            ]
        ]
        .sort_values(
            "commercial_records",
            ascending=False
        )
    )

    print(summary.to_string(index=False))

    layers = {
        "states": state_data,
        "municipalities": municipal_data,
        "state_points": state_points,
        "municipality_points": municipality_points
    }

    export_geopackage(layers)

    print("\n" + "=" * 65)

    print("INTEGRAÇÃO GEOESPACIAL CONCLUÍDA")

    print("Nenhuma fonte original foi alterada.")

    print("=" * 65)


if __name__ == "__main__":

    main()