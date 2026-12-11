
from pathlib import Path

import matplotlib.pyplot as plt

from build_executive_map import (
    load_data,
    validate_data,
    draw_map,
    BACKGROUND,
    MAP_FILL,
    MAP_BORDER,
    RED,
    WHITE,
    SECONDARY,
    BUBBLE_SCALE
)


# =====================================================
# CONFIGURAÇÕES
# =====================================================

OUTPUT_DIR = Path(
    "data/processed/geospatial/visuals"
)

FIGURE_SIZE = (10, 8)
DPI = 300

MUNICIPAL_BUBBLE_SCALE = 12


# =====================================================
# LEGENDA PROPORCIONAL
# =====================================================

def draw_scale(
    fig,
    values,
    bubble_scale,
    alpha
):

    ax = fig.add_axes(
        [0.20, 0.095, 0.60, 0.12]
    )

    ax.set_facecolor(BACKGROUND)

    positions = [0.10, 0.36, 0.62, 0.88]

    ax.scatter(
        positions,
        [0.60] * len(values),
        s=[
            value * bubble_scale
            for value in values
        ],
        color=RED,
        alpha=alpha,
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
            0.05,
            str(value),
            color=SECONDARY,
            fontsize=10,
            ha="center",
            va="center"
        )

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_axis_off()

    fig.text(
        0.50,
        0.235,
        "REGISTROS COMERCIAIS",
        fontsize=10,
        fontweight="bold",
        color=WHITE,
        ha="center"
    )


# =====================================================
# FONTES E NOTAS METODOLÓGICAS
# =====================================================

def draw_sources(fig, territorial_level):

    fig.text(
        0.50,
        0.065,
        "Cartografia: IBGE | Malha Municipal Digital 2025",
        fontsize=9,
        color=SECONDARY,
        ha="center"
    )

    fig.text(
        0.50,
        0.040,
        "Localizador Chilli Beans | Captura: 09/12/2026",
        fontsize=9,
        color=SECONDARY,
        ha="center"
    )

    fig.text(
        0.50,
        0.015,
        f"Pontos representativos {territorial_level}. "
        "Estudo independente.",
        fontsize=8,
        color=SECONDARY,
        ha="center"
    )


# =====================================================
# MAPA EXECUTIVO
# =====================================================

def build_executive_map(states, points):

    fig = plt.figure(
        figsize=FIGURE_SIZE,
        facecolor=BACKGROUND
    )

    # Reutiliza a cartografia original V3.
    draw_map(fig, states, points)

    # Amplia a área destinada ao mapa.
    ax = fig.axes[0]

    ax.set_position(
        [0.025, 0.27, 0.95, 0.70]
    )

    maximum = int(
        points["commercial_records"].max()
    )

    draw_scale(
        fig,
        values=[10, 50, 100, maximum],
        bubble_scale=BUBBLE_SCALE,
        alpha=0.92
    )

    draw_sources(
        fig,
        territorial_level="das UFs"
    )

    return fig


# =====================================================
# MAPA ESTRATÉGICO MUNICIPAL
# =====================================================

def build_strategic_map(
    states,
    state_points,
    municipalities
):

    fig = plt.figure(
        figsize=FIGURE_SIZE,
        facecolor=BACKGROUND
    )

    ax = fig.add_axes(
        [0.025, 0.27, 0.95, 0.70]
    )

    ax.set_facecolor(BACKGROUND)

    # Apenas limites estaduais.
    states.plot(
        ax=ax,
        color=MAP_FILL,
        edgecolor=MAP_BORDER,
        linewidth=1.0,
        zorder=1
    )

    # Municípios com registros no snapshot.
    active = municipalities.loc[
        municipalities["commercial_records"] > 0
    ].sort_values(
        "commercial_records",
        ascending=False
    )

    # Identificação discreta das UFs.
    for _, row in state_points.iterrows():

        ax.text(
            row.geometry.x,
            row.geometry.y,
            row["state"],
            fontsize=8,
            color=SECONDARY,
            ha="center",
            va="center",
            alpha=0.65,
            zorder=2
        )

    # Área dos círculos proporcional aos registros.
    ax.scatter(
        active.geometry.x,
        active.geometry.y,
        s=(
            active["commercial_records"]
            * MUNICIPAL_BUBBLE_SCALE
        ),
        color=RED,
        alpha=0.80,
        edgecolors=BACKGROUND,
        linewidths=0.7,
        zorder=3
    )

    ax.set_aspect("equal")
    ax.margins(0.05)
    ax.set_axis_off()

    maximum = int(
        active["commercial_records"].max()
    )

    draw_scale(
        fig,
        values=[1, 10, 30, maximum],
        bubble_scale=MUNICIPAL_BUBBLE_SCALE,
        alpha=0.80
    )

    draw_sources(
        fig,
        territorial_level="dos municípios"
    )

    return fig


# =====================================================
# EXPORTAÇÃO
# =====================================================

def export_map(fig, filename):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = OUTPUT_DIR / filename

    fig.savefig(
        output_path,
        dpi=DPI,
        facecolor=BACKGROUND
    )

    plt.close(fig)

    return output_path


# =====================================================
# PROCESSAMENTO PRINCIPAL
# =====================================================

def main():

    print("CHILLI | EXPANSAO INTELIGENTE")
    print("MAPAS PARA POWER BI")
    print("-" * 48)

    states, points, municipalities = load_data()

    # Reutiliza as 10 validações originais.
    validate_data(
        states,
        points,
        municipalities
    )

    executive = build_executive_map(
        states,
        points
    )

    executive_path = export_map(
        executive,
        "executive_map_clean.png"
    )

    strategic = build_strategic_map(
        states,
        points,
        municipalities
    )

    strategic_path = export_map(
        strategic,
        "strategic_map_clean.png"
    )

    print("\nARQUIVOS GERADOS")
    print(executive_path)
    print(strategic_path)

    print("\nMapas exportados: 2")
    print("Validacoes aprovadas: 10/10")
    print("Mapas originais preservados.")
    print("-" * 48)
    print("PROCESSAMENTO CONCLUIDO")


if __name__ == "__main__":

    main()
