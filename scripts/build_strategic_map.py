from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt


# =====================================================
# CONFIGURAÇÕES
# =====================================================

INPUT_PATH = Path(
    "data/processed/geospatial/"
    "commercial_geospatial.gpkg"
)

OUTPUT_DIR = Path(
    "data/processed/geospatial/visuals"
)

RED = "#FF002B"
RED_LIGHT = "#FF5267"
BACKGROUND = "#171717"
MAP_FILL = "#292929"
MAP_BORDER = "#909090"
DIVIDER = "#444444"
WHITE = "#FFFFFF"
SECONDARY = "#BBBBBB"
TRACK = "#333333"

BUBBLE_SCALE = 12
BUBBLE_ALPHA = 0.80
BORDER_WIDTH = 1.0

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.weight": "normal",
    "svg.fonttype": "none"
})


# =====================================================
# FORMATAÇÃO
# =====================================================

def format_integer(value):

    return f"{int(value):,}".replace(",", ".")


def format_percentage(value):

    return f"{value:.2f}".replace(".", ",") + "%"


# =====================================================
# CARREGAMENTO
# =====================================================

def load_data():

    states = gpd.read_file(
        INPUT_PATH,
        layer="states"
    )

    municipalities = gpd.read_file(
        INPUT_PATH,
        layer="municipality_points"
    )

    return states, municipalities


# =====================================================
# VALIDAÇÕES
# =====================================================

def validate_data(states, municipalities):

    counts = municipalities["commercial_records"]

    active = municipalities.loc[counts > 0]

    checks = {

        "27 geometrias estaduais":
            len(states) == 27,

        "5571 territórios municipais":
            len(municipalities) == 5571,

        "Códigos municipais únicos":
            municipalities["ibge_code"].is_unique,

        "Códigos municipais preenchidos":
            municipalities["ibge_code"].notna().all(),

        "Projeções consistentes":
            states.crs is not None
            and states.crs.is_projected
            and states.crs == municipalities.crs,

        "Pontos municipais presentes":
            municipalities.geometry.notna().all()
            and not municipalities.geometry.is_empty.any(),

        "Geometrias municipais do tipo Point":
            municipalities.geometry.geom_type.eq(
                "Point"
            ).all(),

        "Registros comerciais válidos":
            counts.notna().all()
            and counts.ge(0).all()
            and counts.mod(1).eq(0).all(),

        "Total comercial estadual":
            states["commercial_records"].sum() == 769,

        "Total comercial municipal":
            counts.sum() == 769,

        "358 territórios com presença":
            len(active) == 358,

        "5213 territórios sem presença":
            counts.eq(0).sum() == 5213,

        "26 UFs com presença":
            active["state"].nunique() == 26,

        "População total preservada":
            municipalities["population"].sum()
            == 214211951,

        "População dos territórios com presença":
            active["population"].sum()
            == 117603207

    }

    print("\nVALIDAÇÕES")

    for description, passed in checks.items():

        status = "OK" if passed else "ERRO"

        print(f"[{status}] {description}")

    print(
        f"\nValidações aprovadas: "
        f"{sum(checks.values())}/{len(checks)}"
    )

    if not all(checks.values()):

        raise ValueError(
            "Dados inconsistentes. "
            "Construção do mapa interrompida."
        )


# =====================================================
# INDICADORES
# =====================================================

def calculate_indicators(municipalities):

    active = municipalities.loc[
        municipalities["commercial_records"] > 0
    ].copy()

    total_municipalities = len(municipalities)

    total_population = (
        municipalities["population"].sum()
    )

    covered_population = (
        active["population"].sum()
    )

    return {

        "total_records":
            int(
                municipalities["commercial_records"]
                .sum()
            ),

        "total_municipalities":
            total_municipalities,

        "active_municipalities":
            len(active),

        "inactive_municipalities":
            total_municipalities - len(active),

        "municipal_share":
            len(active) / total_municipalities * 100,

        "population_share":
            covered_population / total_population * 100,

        "covered_population":
            int(covered_population),

        "uncovered_population":
            int(total_population - covered_population),

        "snapshot_date":
            str(
                municipalities["commercial_snapshot_date"]
                .iloc[0]
            ),

        "population_year":
            int(
                municipalities["population_reference_year"]
                .iloc[0]
            )

    }


# =====================================================
# ELEMENTOS VISUAIS
# =====================================================

def draw_divider(
    fig,
    y,
    x_start=0.045,
    x_end=0.955
):

    fig.add_artist(
        plt.Line2D(
            [x_start, x_end],
            [y, y],
            transform=fig.transFigure,
            color=DIVIDER,
            linewidth=0.8
        )
    )


def draw_kpi(fig, x, value, label):

    fig.text(
        x,
        0.805,
        value,
        fontsize=28,
        fontweight="bold",
        color=RED,
        va="bottom"
    )

    fig.text(
        x,
        0.783,
        label,
        fontsize=10,
        color=SECONDARY
    )


# =====================================================
# CABEÇALHO
# =====================================================

def draw_header(fig, indicators):

    fig.text(
        0.045,
        0.963,
        "CHILLI BEANS | EXPANSÃO INTELIGENTE",
        fontsize=12,
        fontweight="bold",
        color=RED_LIGHT
    )

    fig.text(
        0.045,
        0.917,
        "Além das capitais.",
        fontsize=34,
        fontweight="bold",
        color=WHITE
    )

    fig.text(
        0.045,
        0.878,
        "02 / INTELIGÊNCIA COMERCIAL MUNICIPAL",
        fontsize=11,
        color=SECONDARY
    )

    draw_divider(fig, 0.857)

    draw_kpi(
        fig,
        0.045,
        format_integer(
            indicators["active_municipalities"]
        ),
        "Territórios com presença registrada"
    )

    draw_kpi(
        fig,
        0.36,
        format_integer(
            indicators["inactive_municipalities"]
        ),
        "Territórios sem presença registrada"
    )

    draw_kpi(
        fig,
        0.69,
        format_integer(
            indicators["total_records"]
        ),
        "Registros comerciais"
    )

    draw_divider(fig, 0.765)


# =====================================================
# MAPA MUNICIPAL
# =====================================================

def draw_map(fig, states, municipalities):

    ax = fig.add_axes(
        [0.025, 0.115, 0.61, 0.63]
    )

    ax.set_facecolor(BACKGROUND)

    # Base cartográfica estadual.
    # Não desenhamos as 5571 divisas municipais.

    states.plot(
        ax=ax,
        color=MAP_FILL,
        edgecolor=MAP_BORDER,
        linewidth=BORDER_WIDTH,
        zorder=1
    )

    # Apenas territórios com presença registrada.

    active = municipalities.loc[
        municipalities["commercial_records"] > 0
    ].copy()

    # Círculos maiores primeiro.
    # Círculos menores permanecem visíveis por cima.

    active = active.sort_values(
        "commercial_records",
        ascending=False
    )

    ax.scatter(
        active.geometry.x,
        active.geometry.y,
        s=(
            active["commercial_records"]
            * BUBBLE_SCALE
        ),
        color=RED,
        alpha=BUBBLE_ALPHA,
        edgecolors=BACKGROUND,
        linewidths=0.3,
        zorder=3
    )

    # Siglas estaduais para orientação territorial.

    state_points = states.geometry.representative_point()

    for state, point in zip(
        states["state"],
        state_points
    ):

        ax.text(
            point.x,
            point.y,
            state,
            fontsize=8,
            color="#AAAAAA",
            ha="center",
            va="center",
            zorder=2
        )

    ax.set_aspect("equal")

    ax.margins(0.05)

    ax.set_axis_off()


# =====================================================
# RANKING MUNICIPAL
# =====================================================

def draw_ranking(fig, municipalities):

    ranking = (
        municipalities
        .sort_values(
            ["commercial_records", "city", "state"],
            ascending=[False, True, True]
        )
        .head(6)
        .reset_index(drop=True)
    )

    fig.text(
        0.655,
        0.735,
        "MAIORES CONCENTRAÇÕES",
        fontsize=12,
        fontweight="bold",
        color=WHITE
    )

    fig.text(
        0.655,
        0.711,
        "Registros comerciais por município",
        fontsize=10,
        color=SECONDARY
    )

    ax = fig.add_axes(
        [0.655, 0.445, 0.30, 0.245]
    )

    ax.set_facecolor(BACKGROUND)

    maximum = int(
        ranking["commercial_records"].max()
    )

    for position, row in ranking.iterrows():

        count = int(
            row["commercial_records"]
        )

        y = position * 1.5

        label = (
            f'{row["city"]} — {row["state"]}'
        )

        ax.text(
            0,
            y - 0.38,
            label,
            fontsize=10,
            color=WHITE,
            va="center"
        )

        ax.text(
            maximum * 1.05,
            y - 0.38,
            str(count),
            fontsize=10,
            fontweight="bold",
            color=WHITE,
            ha="right",
            va="center"
        )

        ax.barh(
            y + 0.20,
            maximum,
            color=TRACK,
            height=0.32
        )

        ax.barh(
            y + 0.20,
            count,
            color=RED,
            height=0.32
        )

    ax.set_xlim(
        0,
        maximum * 1.08
    )

    ax.set_ylim(
        -0.8,
        len(ranking) * 1.5 - 0.5
    )

    ax.invert_yaxis()

    ax.set_axis_off()

    draw_divider(
        fig,
        0.425,
        0.655,
        0.955
    )


# =====================================================
# INDICADORES ESTRATÉGICOS
# =====================================================

def draw_insights(fig, indicators):

    fig.text(
        0.655,
        0.400,
        "PRESENÇA E RELEVÂNCIA",
        fontsize=11,
        fontweight="bold",
        color=WHITE
    )

    fig.text(
        0.655,
        0.350,
        format_percentage(
            indicators["municipal_share"]
        ),
        fontsize=26,
        fontweight="bold",
        color=RED
    )

    fig.text(
        0.655,
        0.332,
        "dos territórios municipais possuem\n"
        "presença comercial registrada.",
        fontsize=10,
        color=WHITE,
        va="top",
        linespacing=1.3
    )

    fig.text(
        0.655,
        0.270,
        format_percentage(
            indicators["population_share"]
        ),
        fontsize=26,
        fontweight="bold",
        color=RED
    )

    fig.text(
        0.655,
        0.252,
        "da população brasileira reside\n"
        "nesses territórios.",
        fontsize=10,
        color=WHITE,
        va="top",
        linespacing=1.3
    )

    draw_divider(
        fig,
        0.210,
        0.655,
        0.955
    )


# =====================================================
# LEGENDA PROPORCIONAL
# =====================================================

def draw_bubble_legend(fig, municipalities):

    fig.text(
        0.655,
        0.185,
        "ESCALA DOS CÍRCULOS",
        fontsize=10,
        fontweight="bold",
        color=WHITE
    )

    maximum = int(
        municipalities["commercial_records"].max()
    )

    values = [1, 10, 30, maximum]

    positions = [0.10, 0.34, 0.60, 0.88]

    ax = fig.add_axes(
        [0.655, 0.115, 0.30, 0.06]
    )

    ax.set_facecolor(BACKGROUND)

    ax.scatter(
        positions,
        [0.68] * len(values),
        s=[
            value * BUBBLE_SCALE
            for value in values
        ],
        color=RED,
        alpha=BUBBLE_ALPHA,
        edgecolors=BACKGROUND,
        linewidths=0.3,
        clip_on=False
    )

    for position, value in zip(
        positions,
        values
    ):

        ax.text(
            position,
            0.02,
            str(value),
            fontsize=9,
            color=SECONDARY,
            ha="center"
        )

    ax.set_xlim(0, 1)

    ax.set_ylim(0, 1)

    ax.set_axis_off()


# =====================================================
# RODAPÉ METODOLÓGICO
# =====================================================

def draw_footer(fig, indicators):

    draw_divider(fig, 0.095)

    snapshot = indicators["snapshot_date"]

    population_year = indicators["population_year"]

    fig.text(
        0.045,
        0.073,
        "Fonte cartográfica: IBGE, "
        "Malha Municipal Digital 2025. "
        f"População: IBGE, estimativa {population_year}.",
        fontsize=9,
        color=SECONDARY
    )

    fig.text(
        0.045,
        0.052,
        f"Fonte comercial: localizador Chilli Beans, "
        f"snapshot {snapshot}. "
        "Círculos em pontos representativos municipais.",
        fontsize=9,
        color=SECONDARY
    )

    fig.text(
        0.045,
        0.031,
        "Ausência de registros não implica ausência "
        "de mercado. "
        "Estudo independente | Elaboração própria.",
        fontsize=9,
        color=SECONDARY
    )


# =====================================================
# COMPOSIÇÃO
# =====================================================

def build_map(states, municipalities):

    indicators = calculate_indicators(
        municipalities
    )

    fig = plt.figure(
        figsize=(16, 10),
        facecolor=BACKGROUND
    )

    draw_header(fig, indicators)

    draw_map(fig, states, municipalities)

    draw_ranking(fig, municipalities)

    draw_insights(fig, indicators)

    draw_bubble_legend(fig, municipalities)

    draw_footer(fig, indicators)

    return fig


# =====================================================
# EXPORTAÇÃO
# =====================================================

def export_map(fig):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    png_path = (
        OUTPUT_DIR
        / "strategic_presence_map_v1.png"
    )

    svg_path = (
        OUTPUT_DIR
        / "strategic_presence_map_v1.svg"
    )

    fig.savefig(
        png_path,
        dpi=300,
        facecolor=BACKGROUND
    )

    fig.savefig(
        svg_path,
        format="svg",
        facecolor=BACKGROUND
    )

    plt.close(fig)

    print("\nARQUIVOS EXPORTADOS")

    print(f"- {png_path}")

    print(f"- {svg_path}")


# =====================================================
# PROCESSAMENTO PRINCIPAL
# =====================================================

def main():

    print("=" * 65)

    print("CHILLI BEANS - DARK BUSINESS INTELLIGENCE")

    print("MAPA ESTRATÉGICO MUNICIPAL V1")

    print("=" * 65)

    print("\nCarregando camadas geoespaciais...")

    states, municipalities = load_data()

    validate_data(states, municipalities)

    print("\nConstruindo mapa estratégico...")

    fig = build_map(states, municipalities)

    export_map(fig)

    print("\n" + "=" * 65)

    print("MAPA ESTRATÉGICO MUNICIPAL CONCLUÍDO")

    print("=" * 65)


if __name__ == "__main__":

    main()