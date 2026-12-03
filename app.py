"""Première maquette du dashboard BUSINESS-INSIGHT."""

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="Business Insight | Dashboard",
    page_icon=":material/analytics:",
    layout="wide",
    initial_sidebar_state="expanded",
)


@st.cache_data
def load_demo_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Retourne les jeux de données fictives utilisés par la maquette."""
    monthly_revenue = pd.DataFrame(
        {
            "Mois": pd.date_range("2025-01-01", periods=12, freq="MS"),
            "Chiffre d'affaires": [
                18200,
                19500,
                21100,
                20400,
                22800,
                24100,
                25200,
                24700,
                26900,
                28100,
                29400,
                31800,
            ],
        }
    )

    category_sales = pd.DataFrame(
        {
            "Catégorie": ["Boissons", "Épicerie", "Frais", "Snacking", "Hygiène"],
            "Ventes": [320, 280, 245, 190, 135],
        }
    )
    return monthly_revenue, category_sales


def format_euros(value: float) -> str:
    """Formate un montant dans un format lisible pour l'interface."""
    return f"{value:,.0f} €".replace(",", " ")


def render_sidebar() -> str:
    """Affiche la navigation principale et retourne la rubrique choisie."""
    with st.sidebar:
        st.markdown("## :material/insights: Business Insight")
        st.caption("Analysez vos performances commerciales en un coup d'œil.")
        st.divider()
        return st.radio(
            "Navigation",
            [
                ":material/dashboard: Dashboard",
                ":material/receipt_long: Ventes",
                ":material/inventory_2: Produits",
                ":material/upload_file: Importation",
            ],
            label_visibility="collapsed",
        )


def render_kpis(monthly_revenue: pd.DataFrame, category_sales: pd.DataFrame) -> None:
    """Affiche les indicateurs clés de la maquette."""
    revenue = float(monthly_revenue["Chiffre d'affaires"].sum())
    sales_count = 1_248
    average_basket = revenue / sales_count
    quantities = int(category_sales["Ventes"].sum())

    kpi_cards = [
        ("Chiffre d'affaires", format_euros(revenue), "+8,4 %", "vs. période précédente"),
        ("Nombre de ventes", f"{sales_count:,}".replace(",", " "), "+5,1 %", "vs. période précédente"),
        ("Panier moyen", format_euros(average_basket), "+3,2 %", "vs. période précédente"),
        ("Quantités vendues", f"{quantities:,}".replace(",", " "), "+6,7 %", "vs. période précédente"),
    ]

    columns = st.columns(4, border=True, gap="medium")
    for column, (label, value, delta, description) in zip(columns, kpi_cards):
        with column:
            st.metric(label, value, delta, delta_description=description)


def build_revenue_chart(monthly_revenue: pd.DataFrame):
    """Construit le graphique d'évolution du chiffre d'affaires."""
    figure = px.line(
        monthly_revenue,
        x="Mois",
        y="Chiffre d'affaires",
        markers=True,
        color_discrete_sequence=["#5B5BD6"],
    )
    figure.update_traces(line={"width": 3}, marker={"size": 8})
    figure.update_layout(
        height=330,
        margin={"l": 10, "r": 10, "t": 10, "b": 10},
        hovermode="x unified",
        xaxis_title=None,
        yaxis_title="Montant (€)",
        yaxis_tickformat="~s",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return figure


def build_category_chart(category_sales: pd.DataFrame):
    """Construit le graphique de répartition des ventes par catégorie."""
    figure = px.bar(
        category_sales.sort_values("Ventes"),
        x="Ventes",
        y="Catégorie",
        orientation="h",
        text="Ventes",
        color="Ventes",
        color_continuous_scale=["#D9D9FF", "#5B5BD6"],
    )
    figure.update_traces(textposition="outside", cliponaxis=False)
    figure.update_layout(
        height=330,
        margin={"l": 10, "r": 35, "t": 10, "b": 10},
        xaxis_title="Nombre de ventes",
        yaxis_title=None,
        coloraxis_showscale=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return figure


def render_dashboard() -> None:
    """Affiche la vue d'ensemble avec les données fictives."""
    monthly_revenue, category_sales = load_demo_data()

    st.title("Vue d'ensemble", icon=":material/dashboard:")
    st.caption("Une lecture rapide des performances commerciales — données fictives de démonstration.")
    st.space("small")

    render_kpis(monthly_revenue, category_sales)
    st.space("medium")

    revenue_column, category_column = st.columns(2, gap="medium")
    with revenue_column:
        with st.container(border=True):
            st.subheader("Évolution du chiffre d'affaires", icon=":material/trending_up:")
            st.caption("Tendance mensuelle sur les douze derniers mois")
            st.plotly_chart(
                build_revenue_chart(monthly_revenue),
                width="stretch",
                config={"displayModeBar": False},
                alt="Le chiffre d'affaires progresse régulièrement sur les douze derniers mois.",
            )

    with category_column:
        with st.container(border=True):
            st.subheader("Ventes par catégorie de produits", icon=":material/category:")
            st.caption("Répartition des ventes par grande famille")
            st.plotly_chart(
                build_category_chart(category_sales),
                width="stretch",
                config={"displayModeBar": False},
                alt="Les boissons constituent la catégorie qui génère le plus de ventes.",
            )


def render_placeholder(section: str) -> None:
    """Affiche une indication pour les rubriques prévues mais non développées."""
    st.title(section, icon=":material/construction:")
    st.info(
        "Cette rubrique fait partie de la structure prévue pour BUSINESS-INSIGHT. "
        "Elle sera développée progressivement dans les prochaines étapes."
    )


selected_section = render_sidebar()
if selected_section.endswith("Dashboard"):
    render_dashboard()
else:
    render_placeholder(selected_section.split()[-1])
