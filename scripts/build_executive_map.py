from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt

from matplotlib import patheffects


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

BUBBLE_SCALE = 8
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

    points = gpd.read_file(
        INPUT_PATH,
        layer="state_points"
    )

    municipalities = gpd.read_file(
        INPUT_PATH,
        layer="municipality_points"
    )

    return states, points, municipalities


# =====================================================
# VALIDAÇÕES
# =====================================================

def validate_data(states, points, municipalities):

    checks = {

        "27 geometrias estaduais":
            len(states) == 27,

        "27 pontos estaduais":
            len(points) == 27,

        "5571 territórios municipais":
            len(municipalities) == 5571,

        "Projeções consistentes":
            states.crs is not None
            and states.crs.is_projected
            and states.crs == points.crs
            and states.crs == municipalities.crs,

        "Total comercial estadual":
            states["commercial_records"].sum() == 769,

        "Total comercial dos pontos":
            points["commercial_records"].sum() == 769,

        "Total comercial municipal":
            municipalities["commercial_records"].sum()
            == 769,

        "26 UFs com presença":
            (states["commercial_records"] > 0).sum()
            == 26,

        "358 municípios com presença":
            (
                municipalities["commercial_records"] > 0
            ).sum() == 358,

        "População total preservada":
            municipalities["population"].sum()
            == 214211951

    }

    print("\nVALIDAÇÕES")

    for description, passed in checks.items():

        status = "OK" if passed else "ERRO"

        print(f"[{status}] {description}")

    if not all(checks.values()):

        raise ValueError(
            "Dados inconsistentes. "
            "Construção do mapa interrompida."
        )

    print(
        f"\nValidações aprovadas: "
        f"{sum(checks.values())}/{len(checks)}"
    )


# =====================================================
# INDICADORES
# =====================================================

def calculate_indicators(states, municipalities):

    total_records = int(
        states["commercial_records"].sum()
    )

    active_states = int(
        (states["commercial_records"] > 0).sum()
    )

    active_municipalities = municipalities.loc[
        municipalities["commercial_records"] > 0
    ]

    total_population = (
        municipalities["population"].sum()
    )

    covered_population = (
        active_municipalities["population"].sum()
    )

    sp_records = int(
        states.loc[
            states["state"] == "SP",
            "commercial_records"
        ].iloc[0]
    )

    return {

        "total_records": total_records,

        "active_states": active_states,

        "active_municipalities":
            len(active_municipalities),

        "sp_records": sp_records,

        "sp_share":
            sp_records / total_records * 100,

        "population_share":
            covered_population / total_population * 100,

        "snapshot_date":
            str(
                states["commercial_snapshot_date"]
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
        0.817,
        value,
        fontsize=30,
        fontweight="bold",
        color=RED,
        va="bottom"
    )

    fig.text(
        x,
        0.793,
        label,
        fontsize=11,
        color=SECONDARY,
        va="bottom"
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
        "Inteligência que conecta territórios.",
        fontsize=34,
        fontweight="bold",
        color=WHITE
    )

    fig.text(
        0.045,
        0.878,
        "01 / PRESENÇA COMERCIAL NO BRASIL",
        fontsize=11,
        color=SECONDARY
    )

    draw_divider(fig, 0.857)

    draw_kpi(
        fig,
        0.045,
        format_integer(
            indicators["total_records"]
        ),
        "Registros comerciais"
    )

    draw_kpi(
        fig,
        0.36,
        f'{indicators["active_states"]}/27',
        "UFs com presença registrada"
    )

    draw_kpi(
        fig,
        0.69,
        format_integer(
            indicators["active_municipalities"]
        ),
        "Territórios municipais com presença"
    )

    draw_divider(fig, 0.775)


# =====================================================
# MAPA EXECUTIVO
# =====================================================

def draw_map(fig, states, points):

    ax = fig.add_axes(
        [0.025, 0.115, 0.61, 0.64]
    )

    ax.set_facecolor(BACKGROUND)

    # Geometrias oficiais do IBGE

    states.plot(
        ax=ax,
        color=MAP_FILL,
        edgecolor=MAP_BORDER,
        linewidth=BORDER_WIDTH,
        zorder=1
    )

    # Apenas UFs com presença registrada

    active = points.loc[
        points["commercial_records"] > 0
    ].sort_values(
        "commercial_records",
        ascending=False
    )

    # Círculos com área proporcional

    ax.scatter(
        active.geometry.x,
        active.geometry.y,
        s=(
            active["commercial_records"]
            * BUBBLE_SCALE
        ),
        color=RED,
        alpha=0.92,
        edgecolors=BACKGROUND,
        linewidths=0.7,
        zorder=3
    )

    # Deslocamentos dos rótulos.
    # Os pontos geográficos permanecem intactos.

    offsets = {

        "AC": (-10, 10),
        "AL": (24, -2),
        "AM": (0, 13),
        "AP": (0, 10),
        "BA": (18, 12),
        "CE": (0, 14),
        "DF": (20, 10),
        "ES": (20, 8),
        "GO": (-20, 14),
        "MA": (-8, 13),
        "MG": (0, -24),
        "MS": (-15, 10),
        "MT": (0, 15),
        "PA": (0, 15),
        "PB": (26, 5),
        "PE": (26, -6),
        "PI": (0, 12),
        "PR": (-25, -3),
        "RJ": (26, -5),
        "RN": (20, 17),
        "RO": (0, 13),
        "RR": (0, 11),
        "RS": (0, -18),
        "SC": (24, -5),
        "SE": (24, -13),
        "TO": (0, 11)

    }

    for _, row in points.iterrows():

        x = row.geometry.x
        y = row.geometry.y

        count = int(
            row["commercial_records"]
        )

        state = row["state"]

        # Destaque para São Paulo

        if state == "SP":

            ax.annotate(
                f"{state}\n{count}",
                xy=(x, y),
                ha="center",
                va="center",
                fontsize=10,
                fontweight="bold",
                color=WHITE,
                zorder=5
            )

            continue

        dx, dy = offsets.get(
            state,
            (0, 12)
        )

        annotation = ax.annotate(

            f"{state} {count}",

            xy=(x, y),

            xytext=(dx, dy),

            textcoords="offset points",

            ha=(
                "left" if dx > 10
                else "right" if dx < -10
                else "center"
            ),

            va="center",

            fontsize=9,

            fontweight="normal",

            color=(
                SECONDARY if count == 0
                else WHITE
            ),

            arrowprops={
                "arrowstyle": "-",
                "color": "#AAAAAA",
                "linewidth": 0.6,
                "shrinkA": 2,
                "shrinkB": 4
            },

            annotation_clip=False,

            zorder=5

        )

        annotation.set_path_effects([
            patheffects.withStroke(
                linewidth=2,
                foreground=BACKGROUND
            )
        ])

    ax.set_aspect("equal")

    ax.margins(0.05)

    ax.set_axis_off()


# =====================================================
# RANKING ESTADUAL
# =====================================================

def draw_ranking(fig, states):

    ranking = (
        states
        .sort_values(
            ["commercial_records", "state"],
            ascending=[False, True]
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
        "Registros comerciais por UF",
        fontsize=10,
        color=SECONDARY
    )

    ax = fig.add_axes(
        [0.655, 0.505, 0.30, 0.185]
    )

    ax.set_facecolor(BACKGROUND)

    maximum = int(
        ranking["commercial_records"].max()
    )

    positions = list(
        range(len(ranking))
    )

    ax.barh(
        positions,
        [maximum] * len(ranking),
        color=TRACK,
        height=0.43
    )

    ax.barh(
        positions,
        ranking["commercial_records"],
        color=RED,
        height=0.43
    )

    for position, row in ranking.iterrows():

        count = int(
            row["commercial_records"]
        )

        ax.text(
            -maximum * 0.06,
            position,
            row["state"],
            ha="right",
            va="center",
            fontsize=10,
            color=WHITE,
            fontweight="bold"
        )

        ax.text(
            maximum * 1.04,
            position,
            str(count),
            va="center",
            fontsize=10,
            color=WHITE,
            fontweight="bold"
        )

    ax.set_xlim(
        -maximum * 0.15,
        maximum * 1.25
    )

    ax.set_ylim(
        -0.6,
        len(ranking) - 0.4
    )

    ax.invert_yaxis()

    ax.set_axis_off()

    draw_divider(
        fig,
        0.485,
        0.655,
        0.955
    )


# =====================================================
# INDICADORES ESTRATÉGICOS
# =====================================================

def draw_insights(fig, indicators):

    fig.text(
        0.655,
        0.455,
        "DESTAQUES COMERCIAIS",
        fontsize=11,
        fontweight="bold",
        color=WHITE
    )

    # Concentração estadual

    fig.text(
        0.655,
        0.405,
        format_percentage(
            indicators["sp_share"]
        ),
        fontsize=27,
        fontweight="bold",
        color=RED
    )

    fig.text(
        0.655,
        0.382,
        "dos registros estão em São Paulo.",
        fontsize=10,
        color=WHITE,
        va="top"
    )

    # Relevância demográfica

    fig.text(
        0.655,
        0.322,
        format_percentage(
            indicators["population_share"]
        ),
        fontsize=27,
        fontweight="bold",
        color=RED
    )

    fig.text(
        0.655,
        0.299,
        "da população reside em municípios\n"
        "com presença comercial registrada.",
        fontsize=10,
        color=WHITE,
        va="top",
        linespacing=1.4
    )

    draw_divider(
        fig,
        0.25,
        0.655,
        0.955
    )


# =====================================================
# LEGENDA PROPORCIONAL
# =====================================================

def draw_bubble_legend(fig, states):

    fig.text(
        0.655,
        0.224,
        "ESCALA DOS CÍRCULOS",
        fontsize=10,
        fontweight="bold",
        color=WHITE
    )

    maximum = int(
        states["commercial_records"].max()
    )

    values = [10, 50, 100, maximum]

    positions = [0.10, 0.34, 0.60, 0.88]

    ax = fig.add_axes(
        [0.655, 0.125, 0.30, 0.085]
    )

    ax.set_facecolor(BACKGROUND)

    ax.scatter(
        positions,
        [0.64] * len(values),
        s=[
            value * BUBBLE_SCALE
            for value in values
        ],
        color=RED,
        alpha=0.92,
        edgecolors=BACKGROUND,
        linewidths=0.7,
        clip_on=False
    )

    for position, value in zip(
        positions,
        values
    ):

        ax.text(
            position,
            0.03,
            str(value),
            color=SECONDARY,
            fontsize=9,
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
        "Fonte cartográfica: IBGE, Malha Municipal Digital 2025. "
        f"População: IBGE, estimativa {population_year}.",
        fontsize=9,
        color=SECONDARY
    )

    fig.text(
        0.045,
        0.052,
        f"Fonte comercial: localizador Chilli Beans, snapshot {snapshot}. "
        "Círculos posicionados em pontos representativos das UFs.",
        fontsize=9,
        color=SECONDARY
    )

    fig.text(
        0.045,
        0.031,
        "AP: sem registros no snapshot. "
        "Estudo independente | Elaboração própria | "
        "Versão preliminar para análise interna.",
        fontsize=9,
        color=SECONDARY
    )


# =====================================================
# COMPOSIÇÃO FINAL
# =====================================================

def build_map(states, points, municipalities):

    indicators = calculate_indicators(
        states,
        municipalities
    )

    fig = plt.figure(
        figsize=(16, 10),
        facecolor=BACKGROUND
    )

    draw_header(fig, indicators)

    draw_map(fig, states, points)

    draw_ranking(fig, states)

    draw_insights(fig, indicators)

    draw_bubble_legend(fig, states)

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
        / "executive_presence_map_v3.png"
    )

    svg_path = (
        OUTPUT_DIR
        / "executive_presence_map_v3.svg"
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

    print("MAPA EXECUTIVO V3")

    print("=" * 65)

    print("\nCarregando camadas geoespaciais...")

    states, points, municipalities = load_data()

    validate_data(
        states,
        points,
        municipalities
    )

    print("\nConstruindo mapa executivo...")

    fig = build_map(
        states,
        points,
        municipalities
    )

    export_map(fig)

    print("\n" + "=" * 65)

    print("MAPA EXECUTIVO V3 CONCLUÍDO")

    print("=" * 65)


if __name__ == "__main__":

    main()