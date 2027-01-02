# Step 6: Streamlit Dashboard Development

import sqlite3
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from forecast import run_forecast


# Colour Palette
COLORS = {
    "background": "#FBF9F6",
    "white": "#FFFFFF",
    "border": "#EAD0AE",
    "text": "#231F20",
    "muted": "#7A726A",
    "indigo": "#2E4057",
    "terracotta": "#C86D51",
    "teal": "#4A7C75",
    "ochre": "#D99B26",
    "positive": "#16803C",
    "negative": "#DC3545",
}

# --------------------------------------------------
# 1. Dashboard Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Superstore Sales Analytics",
    page_icon="📊",
    layout="wide",
)

st.markdown(
    """
    <style>
        .app-watermark {
            position: fixed;
            top: 56px; right: 16px;
            z-index: 9999;
            font-family: 'Plus Jakarta Sans', serif;
            font-size: 11px;
            font-weight: 400;
            letter-spacing: 0.05em;
            color: #7A726A;
            opacity: 0.45;
            pointer-events: none;
            user-select: none;
        }
    </style>
    <div class="app-watermark">Developed by Group One</div>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------
# 2. Colour Theme & Typography
# --------------------------------------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Fraunces:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    .stApp {
        background-color: #F2ECE4;
        color: #231F20;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .block-container {
        padding-top: 2.5rem !important;
        padding-bottom: 2rem !important;
    }

    header[data-testid="stHeader"] {
        background-color: #F2ECE4;
        height: 2.25rem;
    }

    .stAppDeployButton {
        display: none;
    }

    h1, h2, h3 {
        font-family: 'Fraunces', Georgia, serif;
        color: #231F20;
    }

    h1 {
        padding-top: 0 !important;
        margin-top: 0 !important;
    }

    [data-testid="stSidebar"] {
        background-color: #FAF7F2;
        border-right: 1px solid #DFD7CC;
    }

    </style>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------
# 3. Dashboard Title
# --------------------------------------------------

st.title("Superstore Sales Analytics Dashboard")
st.caption("Retail Sales Performance and Forecasting • 2015–2018 • USD | Data Last Updated: Dec 30, 2018")

# --------------------------------------------------
# 4. Retrieve Data from SQLite3
# --------------------------------------------------

@st.cache_data
def load_data():

    conn = sqlite3.connect("superstore.db")

    data = pd.read_sql_query(
        "SELECT * FROM sales",
        conn
    )

    conn.close()

    return data

# --------------------------------------------------
# 5. Upload Data & Data Source Display
# --------------------------------------------------

st.markdown(
    """
    <style>
    .sb-title {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.25rem;
        font-weight: 700;
        color: #231F20;
        margin-bottom: 1rem;
    }
    .sb-section {
        font-size: 0.9rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #7A726A;
        margin-top: 0.5rem;
        margin-bottom: 0.45rem;
    }
    .sb-group-label {
        font-size: 0.82rem;
        font-weight: 600;
        color: #231F20;
        margin-top: 0.65rem;
        margin-bottom: 0.25rem;
    }
    .sb-source-box {
        font-size: 0.9rem;
        color: #7A726A;
        margin-top: 0.4rem;
        margin-bottom: 0.85rem;
        line-height: 1.4;
    }
    .sb-source-box strong {
        color: #231F20;
    }
    [data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
        background-color: #FAF7F2;
        border: 1.5px dashed #DFD7CC;
        border-radius: 10px;
        padding: 0.65rem;
    }
    [data-testid="stSidebar"] .stSelectbox > div > div,
    [data-testid="stSidebar"] .stDateInput > div > div {
        border-radius: 8px;
        border-color: #EAE4DC;
    }
    [data-testid="stSidebar"] .stButton > button {
        background-color: #FFFFFF;
        color: #231F20;
        border: 1px solid #DFD7CC;
        border-radius: 8px;
        font-weight: 600;
        margin-top: 0.5rem;
    }
    [data-testid="stSidebar"] .stButton > button {
        background-color: #FFFFFF;
        color: #C86D51;
        border: 1px solid #DFD7CC;
        border-radius: 8px;
        font-weight: 600;
        margin-top: 0.5rem;
        transition: all 0.2s ease;
    }

    [data-testid="stSidebar"] .stButton > button:hover {
        background-color: #C86D51;
        color: #FFFFFF;
        border-color: #2E4057;
    }

    [data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"]:hover {
        border-color: #C86D51;
        background-color: #F2ECE4;
    }
    [data-testid="stSidebar"] .stMultiSelect > div > div:hover,
    [data-testid="stSidebar"] .stDateInput > div > div:hover {
        border-color: #2E4057;
    }

    </style>
    """,
    unsafe_allow_html=True,
)
with st.sidebar:
    st.markdown('<div class="sb-title">Dashboard Controls</div>', unsafe_allow_html=True)
    st.markdown('<div class="sb-section">DATA</div>', unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Upload data (.csv)",
        type=["csv"],
        label_visibility="collapsed",
        help="Drag & drop or browse",
    )

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        data_source_label = uploaded_file.name
    else:
        df = load_data()
        data_source_label = "Dataset Superstore Sales.csv"

    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    st.markdown(
        f'<div class="sb-source-box">🟢 <strong>Data Source:</strong><br>{data_source_label}</div>',
        unsafe_allow_html=True,
    )

# --------------------------------------------------
# 6. Prepare Date Columns
# --------------------------------------------------

if uploaded_file is not None:
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        format="%d/%m/%Y",
        errors="coerce"
    )
    df["ship_date"] = pd.to_datetime(
        df["ship_date"],
        format="%d/%m/%Y",
        errors="coerce"
    )
else:
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["ship_date"] = pd.to_datetime(df["ship_date"], errors="coerce")

if "year" not in df.columns:
    df["year"] = df["order_date"].dt.year

if "month" not in df.columns:
    df["month"] = df["order_date"].dt.month

if "year_month" not in df.columns:
    df["year_month"] = df["order_date"].dt.to_period("M").dt.to_timestamp()

if "shipping_days" not in df.columns:
    df["shipping_days"] = (df["ship_date"] - df["order_date"]).dt.days

# --------------------------------------------------
# 7. Sidebar Filters (Multi-Select)
# --------------------------------------------------

with st.sidebar:
    st.markdown('<div class="sb-section">FILTERS</div>', unsafe_allow_html=True)

    min_date = df["order_date"].min().date()
    max_date = df["order_date"].max().date()

    def clear_filters():
        st.session_state.date_filter = (min_date, max_date)
        st.session_state.year_filter = []
        st.session_state.region_filter = []
        st.session_state.state_filter = []
        st.session_state.city_filter = []
        st.session_state.category_filter = []
        st.session_state.subcategory_filter = []
        st.session_state.segment_filter = []

    st.markdown('<div class="sb-group-label">Date Range</div>', unsafe_allow_html=True)
    selected_dates = st.date_input(
        "Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
        format="DD/MM/YYYY",
        label_visibility="collapsed",
        key="date_filter",
    )

    st.markdown('<div class="sb-group-label">Year</div>', unsafe_allow_html=True)
    year_options = sorted(df["year"].dropna().astype(int).unique().tolist())
    selected_year = st.multiselect(
        "Year",
        options=year_options,
        default=[],
        placeholder="All Years (2015–2018)",
        label_visibility="collapsed",
        key="year_filter",
    )

    st.markdown('<div class="sb-group-label">Geography</div>', unsafe_allow_html=True)
    region_options = sorted(df["region"].dropna().unique().tolist())
    selected_region = st.multiselect(
        "Region",
        options=region_options,
        default=[],
        placeholder="Region (All)",
        label_visibility="collapsed",
        key="region_filter",
    )

    state_pool = df if not selected_region else df[df["region"].isin(selected_region)]
    state_options = sorted(state_pool["state"].dropna().unique().tolist())
    selected_state = st.multiselect(
        "State",
        options=state_options,
        default=[],
        placeholder="State (All)",
        label_visibility="collapsed",
        key="state_filter",
    )

    city_pool = state_pool if not selected_state else state_pool[state_pool["state"].isin(selected_state)]
    city_options = sorted(city_pool["city"].dropna().unique().tolist())
    selected_city = st.multiselect(
        "City",
        options=city_options,
        default=[],
        placeholder="City (All)",
        label_visibility="collapsed",
        key="city_filter",
    )

    st.markdown('<div class="sb-group-label">Product Category</div>', unsafe_allow_html=True)
    category_options = sorted(df["category"].dropna().unique().tolist())
    selected_category = st.multiselect(
        "Category",
        options=category_options,
        default=[],
        placeholder="Category (All)",
        label_visibility="collapsed",
        key="category_filter",
    )

    sub_pool = df if not selected_category else df[df["category"].isin(selected_category)]
    subcat_options = sorted(sub_pool["sub_category"].dropna().unique().tolist())
    selected_subcategory = st.multiselect(
        "Sub-Category",
        options=subcat_options,
        default=[],
        placeholder="Sub-Category (All)",
        label_visibility="collapsed",
        key="subcategory_filter",
    )

    st.markdown('<div class="sb-group-label">Customer Segment</div>', unsafe_allow_html=True)
    segment_options = sorted(df["segment"].dropna().unique().tolist())
    selected_segment = st.multiselect(
        "Segment",
        options=segment_options,
        default=[],
        placeholder="Segment (All)",
        label_visibility="collapsed",
        key="segment_filter",
    )

    st.button("Clear Filters", on_click=clear_filters, width="stretch")


# --------------------------------------------------
# 8. Apply Filters (Multi-Select)
# --------------------------------------------------

filtered_df = df.copy()

if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
    filtered_df = filtered_df[
        (filtered_df["order_date"].dt.date >= start_date)
        & (filtered_df["order_date"].dt.date <= end_date)
    ]

if selected_year:
    filtered_df = filtered_df[filtered_df["year"].isin(selected_year)]

if selected_region:
    filtered_df = filtered_df[filtered_df["region"].isin(selected_region)]

if selected_state:
    filtered_df = filtered_df[filtered_df["state"].isin(selected_state)]

if selected_city:
    filtered_df = filtered_df[filtered_df["city"].isin(selected_city)]

if selected_category:
    filtered_df = filtered_df[filtered_df["category"].isin(selected_category)]

if selected_subcategory:
    filtered_df = filtered_df[filtered_df["sub_category"].isin(selected_subcategory)]

if selected_segment:
    filtered_df = filtered_df[filtered_df["segment"].isin(selected_segment)]

if filtered_df.empty:
    st.warning("No records match the selected filters.")
    st.stop()

# --------------------------------------------------
# 9. Dashboard Tabs
# --------------------------------------------------

tab1, tab2, tab3 = st.tabs([
    ":material/monitoring: Overview",
    ":material/groups: Product & Customer",
    ":material/trending_up: Forecast",
])

# --------------------------------------------------
# 10. Tab 1: Overview — KPI Calculations & Cards
# --------------------------------------------------

st.markdown(
    """
    <style>
    .kpi-card {
        background-color: #FFFFFF;
        border: 1px solid #EAE4DC;
        border-radius: 14px;
        padding: 18px 20px;
        height: 132px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        box-sizing: border-box;
        min-width: 0;
        overflow: visible;
    }

    .kpi-label {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.07em;
        color: #7A726A;
        margin-bottom: 6px;
    }

    .kpi-value-row {
        display: flex;
        align-items: center;
        gap: 8px;
        margin-bottom: 8px;
    }

    .kpi-value {
        font-family: Georgia, 'Times New Roman', Times, serif;
        font-size: 1.95rem;
        font-weight: 600;
        letter-spacing: -0.02em;
        font-variant-numeric: tabular-nums;
        color: #231F20;
        line-height: 1.08;
    }
    
    .kpi-value-text {
        font-family: 'Fraunces', Georgia, serif;
        font-size: 1.55rem;
        font-weight: 700;
        letter-spacing: -0.01em;
        color: #231F20;
        line-height: 1.15;
    }

    .kpi-help {
        position: relative;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 20px;
        height: 20px;
        border-radius: 50%;
        background-color: #F2ECE4;
        color: #7A726A;
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 0.7rem;
        font-weight: 600;
        cursor: pointer;
        border: 1px solid #EAE4DC;
        flex-shrink: 0;
    }

    .kpi-help::after {
        content: attr(data-tooltip);
        position: absolute;
        bottom: 140%;
        right: -12px;
        left: auto;
        transform: none;
        background-color: #231F20;
        color: #FAF7F2;
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 0.78rem;
        font-weight: 500;
        padding: 6px 12px;
        border-radius: 8px;
        white-space: nowrap;
        box-shadow: 0 4px 12px rgba(35, 31, 32, 0.18);
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.15s ease;
        z-index: 9999;
    }

    .kpi-help::before {
        content: "";
        position: absolute;
        bottom: 114%;
        right: -2px;
        left: auto;
        transform: none;
        border: 5px solid transparent;
        border-top-color: #231F20;
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.15s ease;
        z-index: 9999;
    }

    .kpi-help:hover::after,
    .kpi-help:hover::before {
        opacity: 1;
    }

    .kpi-badge-pos {
        display: inline-block;
        background-color: #DDF3E8;
        color: #16803C;
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 0.6rem;
        font-weight: 500;
        padding: 3px 10px;
        border-radius: 999px;
        width: fit-content;
    }

    .kpi-badge-neg {
        display: inline-block;
        background-color: #FDE8E8;
        color: #DC3545;
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 0.6rem;
        font-weight: 500;
        padding: 3px 10px;
        border-radius: 999px;
        width: fit-content;
    }

    .kpi-sub {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 0.6rem;
        font-weight: 300;
        color: #8A8178;
        letter-spacing: 0.01em;
    }

    </style>
    """,
    unsafe_allow_html=True,
)

with tab1:

    total_sales = filtered_df["sales"].sum()
    total_orders = filtered_df["order_id"].nunique()
    avg_order_value = total_sales / total_orders if total_orders > 0 else 0
    avg_ship_time = filtered_df["shipping_days"].mean()

    yearly_sales = (
        filtered_df.groupby("year")["sales"]
        .sum()
        .sort_index()
    )

    if len(yearly_sales) >= 2:
        prev_year = yearly_sales.index[-2]
        prev_sales = yearly_sales.iloc[-2]
        curr_sales = yearly_sales.iloc[-1]
        yoy_growth = (
            (curr_sales - prev_sales) / prev_sales * 100
            if prev_sales != 0 else 0
        )
        if yoy_growth >= 0:
            yoy_html = f'<span class="kpi-badge-pos">▲ +{yoy_growth:.1f}% YoY vs {prev_year}</span>'
        else:
            yoy_html = f'<span class="kpi-badge-neg">▼ {yoy_growth:.1f}% YoY vs {prev_year}</span>'
    else:
        yoy_html = '<span class="kpi-sub">N/A (single year selected)</span>'

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Total Sales</div>
                <div class="kpi-value-row">
                    <span class="kpi-value">${total_sales / 1_000_000:.2f}M</span>
                    <span class="kpi-help" data-tooltip="Exact Total Sales: ${total_sales:,.2f}">?</span>
                </div>
                {yoy_html}
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k2:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Total Orders</div>
                <div class="kpi-value-row">
                    <span class="kpi-value">{total_orders:,}</span>
                </div>
                <div class="kpi-sub">Distinct Order IDs</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k3:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Avg. Order Value</div>
                <div class="kpi-value-row">
                    <span class="kpi-value">${avg_order_value:,.2f}</span>
                </div>
                <div class="kpi-sub">Per unique order line</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k4:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Avg. Ship Time</div>
                <div class="kpi-value-row">
                    <span class="kpi-value">{avg_ship_time:.2f} Days</span>
                </div>
                <div class="kpi-sub">Time taken to ship order</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# --------------------------------------------------
# 11. Tab 1: Overview — Monthly Sales Trend Card
# --------------------------------------------------

st.markdown(
    """
    <style>
    .st-key-monthly_card,
    .st-key-annual_card,
    .st-key-region_card,
    .st-key-state_card,
    .st-key-city_card,
    .st-key-cat_card,
    .st-key-subcat_card,
    .st-key-top_prod_card,
    .st-key-seg_card,
    .st-key-top_cust_card,
    .st-key-tx_card {
        border: 3px solid #EAE4DC !important;
        border-radius: 14px !important;
        padding: 16px 20px 12px 20px !important;
        box-sizing: border-box !important;
    }

    .st-key-annual_card [data-testid="stPlotlyChart"] .modebar-container,
    .st-key-state_card [data-testid="stPlotlyChart"] .modebar-container,
    .st-key-city_card [data-testid="stPlotlyChart"] .modebar-container {
        top: 42px !important;
        right: 4px !important;
        z-index: 20 !important;
    }

    .st-key-region_card {
        position: relative;
    }

    </style>
    """,
    unsafe_allow_html=True,
)



with tab1:

    st.write("")

    chart_col_l, chart_col_r = st.columns([1.75, 1.0], gap="small")

    with chart_col_l:
        monthly_card = st.container(border=True, key="monthly_card")
        with monthly_card:
            
            monthly_sales = (
                filtered_df.groupby("year_month", as_index=False)["sales"]
                .sum()
            )
            monthly_sales["year_month"] = pd.to_datetime(
                monthly_sales["year_month"],
                errors="coerce",
            )
            monthly_sales = (
                monthly_sales.dropna(subset=["year_month"])
                .sort_values("year_month")
            )

            jan_jul_ticks = [
                d for d in monthly_sales["year_month"]
                if d.month in (1, 7)
            ]

            fig_monthly = go.Figure()
            fig_monthly.add_trace(
                go.Scatter(
                    x=monthly_sales["year_month"],
                    y=monthly_sales["sales"],
                    mode="lines",
                    name="Monthly Sales",
                    line=dict(color=COLORS["indigo"], width=2.4),
                    fill="tozeroy",
                    fillcolor="rgba(46, 64, 87, 0.08)",
                    hovertemplate="%{x|%b %Y}<br>Sales: $%{y:,.2f}<extra></extra>",
                )
            )

            if not monthly_sales.empty:
                peak = monthly_sales.loc[monthly_sales["sales"].idxmax()]
                fig_monthly.add_trace(
                    go.Scatter(
                        x=[peak["year_month"]],
                        y=[peak["sales"]],
                        mode="markers",
                        marker=dict(color=COLORS["terracotta"], size=9),
                        hovertemplate="Peak: %{x|%b %Y}<br>$%{y:,.2f}<extra></extra>",
                    )
                )
                fig_monthly.add_annotation(
                    x=peak["year_month"],
                    y=peak["sales"],
                    text=f"Peak: ${peak['sales'] / 1_000:.1f}K<br>({peak['year_month'].strftime('%b %Y')})",
                    align="left",
                    showarrow=True,
                    arrowhead=2,
                    arrowsize=1.1,
                    arrowcolor=COLORS["teal"],
                    arrowwidth=1.4,
                    borderwidth=0,
                    font=dict(color=COLORS["indigo"], size=10, weight="bold"),
                    ax=-60,
                    ay=-24,
                )

            fig_monthly.update_layout(
                paper_bgcolor="#F2ECE4",
                plot_bgcolor="#F2ECE4",
                font=dict(color=COLORS["text"], family="Plus Jakarta Sans"),
                title=dict(
                    text=(
                        "<b>Monthly Sales Trend</b>"
                        "<br><span style='font-family:\"Plus Jakarta Sans\",sans-serif; font-size:11px; font-weight:300; color:#8A8178; letter-spacing:0.01em;'>"
                        "Total sales by month"
                        "</span>"
                    ),
                    x=0,
                    xanchor="left",
                    y=0.96,
                    yanchor="top",
                    font=dict(
                        family="Fraunces, Georgia, serif",
                        size=18,
                        color="#231F20",
                    ),
                ),
                hovermode="x unified",
                showlegend=False,
                height=380,
                margin=dict(l=8, r=0, t=75, b=8),
            )


            fig_monthly.update_xaxes(
                tickmode="array",
                tickvals=jan_jul_ticks,
                ticktext=[d.strftime("%b '%y") for d in jan_jul_ticks],
                showgrid=False,
                linecolor=COLORS["border"],
                tickfont=dict(color=COLORS["muted"], size=11),
            )
            fig_monthly.update_yaxes(
                gridcolor="#EDE8E1",
                tickprefix="$",
                tickformat="~s",
                tickfont=dict(color=COLORS["muted"], size=11),
            )
            # Add subtle vertical dotted lines marking each new year
            years_present = sorted(monthly_sales["year_month"].dt.year.dropna().unique())
            for yr in years_present[1:]:  # skip the very first year on the left edge
                fig_monthly.add_vline(
                    x=pd.Timestamp(year=yr, month=1, day=1),
                    line_width=1.2,
                    line_dash="dot",
                    line_color="#F9C181",
                    layer="below",
                )

            st.plotly_chart(fig_monthly, width="stretch")


# --------------------------------------------------
# 12. Tab 1: Overview — Annual Sales Performance Card
# --------------------------------------------------

    with chart_col_r:
        annual_card = st.container(border=True, key="annual_card")
        with annual_card:
            
            annual_sales = (
                filtered_df.groupby("year", as_index=False)["sales"]
                .sum()
                .sort_values("year")
            )
            annual_sales["year"] = annual_sales["year"].astype(int).astype(str)
            annual_sales["label"] = annual_sales["sales"].apply(
                lambda v: f"<b>${v / 1_000:.1f}K</b>"
            )

            annual_palette = [
                COLORS["indigo"],
                COLORS["terracotta"],
                COLORS["teal"],
                COLORS["ochre"],
            ]

            fig_annual = px.bar(
                annual_sales,
                x="year",
                y="sales",
                color="year",
                color_discrete_sequence=annual_palette,
                text="label"
            )
            fig_annual.update_traces(
                textposition="outside",
                cliponaxis=False,
                width=0.45,
                marker_line_width=0,
                textfont=dict(
                    family="Plus Jakarta Sans",
                    size=15,
                    color="#231F20",
                ),
            )
            fig_annual.for_each_trace(
                lambda t: t.update(
                    textfont=dict(
                        family="Plus Jakarta Sans",
                        size=15,
                        color="#231F20",
                    )
                )
            )
            fig_annual.update_layout(
                paper_bgcolor="#F2ECE4",
                plot_bgcolor="#F2ECE4",
                font=dict(color=COLORS["text"], family="Plus Jakarta Sans"),
                title=dict(
                    text=(
                        "<b>Annual Sales Performance</b>"
                        "<br><span style='font-family:\"Plus Jakarta Sans\",sans-serif; font-size:12px; font-weight:300; color:#8A8178; letter-spacing:0.01em;'>"
                        "Total sales by year"
                        "</span>"
                    ),
                    x=0,
                    xanchor="left",
                    y=0.96,
                    yanchor="top",
                    font=dict(
                        family="Fraunces, Georgia, serif",
                        size=18,
                        color="#231F20",
                    ),
                ),
                xaxis_title="",
                yaxis_title="",
                showlegend=False,
                bargap=0.45,
                height=380,
                margin=dict(l=8, r=0, t=75, b=0),
            )

            fig_annual.update_xaxes(type="category", showgrid=False, linecolor=COLORS["border"])
            fig_annual.update_yaxes(visible=False,
                                    range=[0, annual_sales["sales"].max() * 1.16],
            )

            try:
                fig_annual.update_traces(marker_cornerradius=8)
            except Exception:
                pass

            st.plotly_chart(fig_annual, width="stretch")


# --------------------------------------------------
# 13A. Tab 1: Overview — Sales by Region (Donut Chart)
# --------------------------------------------------

with tab1:

    st.write("")

    geo_col_1, geo_col_2, geo_col_3 = st.columns([1.1, 1.05, 1.05], gap="small")

    with geo_col_1:
        region_card = st.container(border=True, key="region_card")
        with region_card:
            region_sales = (
                filtered_df.groupby("region", as_index=False)["sales"]
                .sum()
                .sort_values("sales", ascending=False)
            )
            total_region_sales = region_sales["sales"].sum()
            region_count = len(region_sales)

            region_colors = {
                "West": COLORS["indigo"],
                "East": COLORS["terracotta"],
                "Central": COLORS["teal"],
                "South": COLORS["ochre"],
            }

            st.markdown(
                (
                    "<div style='margin-bottom:8px;'>"
                    "<div style='font-family:Fraunces,Georgia,serif;font-size:18px;font-weight:700;color:#231F20;line-height:1.2;'>Sales by Region</div>"
                    "<div style='font-family:\"Plus Jakarta Sans\",sans-serif;font-size:12px;font-weight:300;color:#8A8178;letter-spacing:0.01em;'>Sales distribution across US regions</div>"
                    "</div>"
                ),
                unsafe_allow_html=True,
            )

            donut_col, legend_col = st.columns([1.5, 1.0], vertical_alignment="center")

            with donut_col:
                fig_region = px.pie(
                    region_sales,
                    names="region",
                    values="sales",
                    color="region",
                    color_discrete_map=region_colors,
                    hole=0.62,
                )
                fig_region.update_traces(
                    textinfo="none",
                    marker=dict(line=dict(color="#F2ECE4", width=2.5)),
                    hovertemplate="<b>%{label}</b><br>$%{value:,.2f} (%{percent})<extra></extra>",
                )
                fig_region.add_annotation(
                    text=f"<span style='font-size:11px;color:#8A8178;'>{region_count} Regions</span>",
                    x=0.5, y=0.54, showarrow=False, font=dict(family="Plus Jakarta Sans"),
                )
                fig_region.add_annotation(
                    text=f"<b style='font-size:18px;color:#231F20;'>${total_region_sales / 1_000_000:.2f}M</b>",
                    x=0.5, y=0.46, showarrow=False, font=dict(family="Plus Jakarta Sans"),
                )

                fig_region.update_layout(
                    paper_bgcolor="#F2ECE4",
                    plot_bgcolor="#F2ECE4",
                    font=dict(color=COLORS["text"], family="Plus Jakarta Sans"),
                    showlegend=False,
                    height=290,
                    margin=dict(l=0, r=0, t=4, b=4),
                )
                st.plotly_chart(fig_region, width="stretch", config={"displaylogo": False})

            with legend_col:
                legend_items = []
                for _, row in region_sales.iterrows():
                    reg = row["region"]
                    val = row["sales"]
                    pct = (val / total_region_sales * 100) if total_region_sales > 0 else 0
                    dot_color = region_colors.get(reg, COLORS["indigo"])
                    legend_items.append(
                        f"<div style='display:flex;align-items:flex-start;gap:10px;margin-bottom:14px;'>"
                        f"<span style='width:10px;height:10px;border-radius:50%;background-color:{dot_color};margin-top:5px;flex-shrink:0;'></span>"
                        f"<div>"
                        f"<div style='font-family:\"Plus Jakarta Sans\",sans-serif;font-size:11px;font-weight:600;color:#231F20;line-height:1.2;'>{reg}</div>"
                        f"<div style='font-family:\"Plus Jakarta Sans\",sans-serif;font-size:10px;color:#8A8178;margin-top:2px;'>{pct:.1f}% • ${val / 1_000:.1f}K</div>"
                        f"</div></div>"
                    )
                st.markdown(
                    f"<div style='padding-left:6px;'>{''.join(legend_items)}</div>",
                    unsafe_allow_html=True,
                )

# --------------------------------------------------
# 13B. Tab 1: Overview — Top 10 States Card
# --------------------------------------------------

    with geo_col_2:
        state_card = st.container(border=True, key="state_card")
        with state_card:
            state_sales = (
                filtered_df.groupby("state", as_index=False)["sales"]
                .sum()
                .sort_values("sales", ascending=False)
                .head(10)
                .sort_values("sales", ascending=True)
            )
            state_sales["label"] = state_sales["sales"].apply(
                lambda v: f"<b>${v / 1_000:.1f}K</b>"
            )
            n_states = filtered_df["state"].dropna().nunique()
            state_noun = "US state" if n_states == 1 else "US states"


            fig_state = px.bar(
                state_sales,
                x="sales",
                y="state",
                orientation="h",
                text="label",
                color_discrete_sequence=[COLORS["teal"]],
            )
            fig_state.update_traces(
                textposition="outside",
                cliponaxis=False,
                marker_line_width=0,
                textfont=dict(
                    family="Plus Jakarta Sans",
                    size=11,
                    color="#231F20",
                ),
            )
            fig_state.for_each_trace(
                lambda t: t.update(
                    textfont=dict(
                        family="Plus Jakarta Sans",
                        size=11,
                        color="#231F20",
                    )
                )
            )
            fig_state.update_layout(
                paper_bgcolor="#F2ECE4",
                plot_bgcolor="#F2ECE4",
                font=dict(color=COLORS["text"], family="Plus Jakarta Sans"),
                title=dict(
                    text=(
                        "<b>Top 10 States</b>"
                        "<br><span style='font-family:\"Plus Jakarta Sans\",sans-serif; font-size:12px; font-weight:300; color:#8A8178; letter-spacing:0.01em;'>"
                        f"Highest sales across {n_states} US states"
                        "</span>"
                    ),
                    x=0,
                    xanchor="left",
                    y=0.96,
                    yanchor="top",
                    font=dict(family="Fraunces, Georgia, serif", size=18, color="#231F20"),
                ),
                xaxis_title="",
                yaxis_title="",
                showlegend=False,
                height=340,
                margin=dict(l=8, r=42, t=80, b=8),
            )
            fig_state.update_xaxes(
                visible=False,
                range=[0, state_sales["sales"].max() * 1.28],
            )
            fig_state.update_yaxes(
                showgrid=False,
                tickfont=dict(color=COLORS["text"], size=11),
            )
            try:
                fig_state.update_traces(marker_cornerradius=5)
            except Exception:
                pass

            st.plotly_chart(fig_state, width="stretch")

# --------------------------------------------------
# 13C. Tab 1: Overview — Top 10 Cities Card
# --------------------------------------------------

    with geo_col_3:
        city_card = st.container(border=True, key="city_card")
        with city_card:
            city_sales = (
                filtered_df.groupby("city", as_index=False)["sales"]
                .sum()
                .sort_values("sales", ascending=False)
                .head(10)
                .sort_values("sales", ascending=True)
            )
            city_sales["label"] = city_sales["sales"].apply(
                lambda v: f"<b>${v / 1_000:.1f}K</b>"
            )
            n_cities = filtered_df["city"].dropna().nunique()
            city_noun = "US city" if n_cities == 1 else "US cities"


            fig_city = px.bar(
                city_sales,
                x="sales",
                y="city",
                orientation="h",
                text="label",
                color_discrete_sequence=[COLORS["terracotta"]],
            )
            fig_city.update_traces(
                textposition="outside",
                cliponaxis=False,
                marker_line_width=0,
                textfont=dict(
                    family="Plus Jakarta Sans",
                    size=11,
                    color="#231F20",
                ),
            )
            fig_city.for_each_trace(
                lambda t: t.update(
                    textfont=dict(
                        family="Plus Jakarta Sans",
                        size=11,
                        color="#231F20",
                    )
                )
            )
            fig_city.update_layout(
                paper_bgcolor="#F2ECE4",
                plot_bgcolor="#F2ECE4",
                font=dict(color=COLORS["text"], family="Plus Jakarta Sans"),
                title=dict(
                    text=(
                        "<b>Top 10 Cities</b>"
                        "<br><span style='font-family:\"Plus Jakarta Sans\",sans-serif; font-size:12px; font-weight:300; color:#8A8178; letter-spacing:0.01em;'>"
                        f"Highest sales across {n_cities:,} {city_noun}"
                        "</span>"
                    ),
                    x=0,
                    xanchor="left",
                    y=0.96,
                    yanchor="top",
                    font=dict(family="Fraunces, Georgia, serif", size=18, color="#231F20"),
                ),
                xaxis_title="",
                yaxis_title="",
                showlegend=False,
                height=340,
                margin=dict(l=8, r=42, t=80, b=8),
            )
            fig_city.update_xaxes(
                visible=False,
                range=[0, city_sales["sales"].max() * 1.28],
            )
            fig_city.update_yaxes(
                showgrid=False,
                tickfont=dict(color=COLORS["text"], size=11),
            )
            try:
                fig_city.update_traces(marker_cornerradius=5)
            except Exception:
                pass

            st.plotly_chart(fig_city, width="stretch")

# --------------------------------------------------
# 14A. Tab 2: Product & Customer — KPI Cards
# --------------------------------------------------

with tab2:

    total_sales_t2 = filtered_df["sales"].sum()
    customer_col = "customer_id" if "customer_id" in filtered_df.columns else "customer_name"
    active_customers = filtered_df[customer_col].nunique()

    cat_summary = (
        filtered_df.groupby("category", as_index=False)["sales"]
        .sum()
        .sort_values("sales", ascending=False)
    )
    top_cat_name = cat_summary.iloc[0]["category"] if not cat_summary.empty else "N/A"
    top_cat_sales = cat_summary.iloc[0]["sales"] if not cat_summary.empty else 0.0
    top_cat_pct = (top_cat_sales / total_sales_t2 * 100) if total_sales_t2 > 0 else 0.0

    subcat_summary = (
        filtered_df.groupby("sub_category", as_index=False)["sales"]
        .sum()
        .sort_values("sales", ascending=False)
    )
    top_subcat_name = subcat_summary.iloc[0]["sub_category"] if not subcat_summary.empty else "N/A"
    top_subcat_sales = subcat_summary.iloc[0]["sales"] if not subcat_summary.empty else 0.0
    top_subcat_pct = (top_subcat_sales / total_sales_t2 * 100) if total_sales_t2 > 0 else 0.0

    k2_1, k2_2, k2_3 = st.columns(3)

    with k2_1:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Active Customers</div>
                <div class="kpi-value-row">
                    <span class="kpi-value">{active_customers:,}</span>
                </div>
                <div class="kpi-sub">Distinct customers with orders</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k2_2:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Top Category</div>
                <div class="kpi-value-row">
                    <span class="kpi-value-text">{top_cat_name}</span>
                    <span class="kpi-help" data-tooltip="Sales: ${top_cat_sales:,.2f}">?</span>
                </div>
                <div class="kpi-sub">{top_cat_pct:.1f}% of total sales • ${top_cat_sales / 1_000:.1f}K</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k2_3:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Top Sub-Category</div>
                <div class="kpi-value-row">
                    <span class="kpi-value-text">{top_subcat_name}</span>
                    <span class="kpi-help" data-tooltip="Sales: ${top_subcat_sales:,.2f}">?</span>
                </div>
                <div class="kpi-sub">{top_subcat_pct:.1f}% of total sales • ${top_subcat_sales / 1_000:.1f}K</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
# --------------------------------------------------
# 14B-1. Tab 2: Product Performance — Sales by Category (SVG Legend)
# --------------------------------------------------

    st.markdown(
        """
        <div style="margin-top:22px; margin-bottom:10px;">
            <div style="font-family:'Fraunces',Georgia,serif; font-size:20px; font-weight:700; color:#231F20; letter-spacing:0.02em;">PRODUCT PERFORMANCE</div>
            <div style="font-family:'Plus Jakarta Sans',sans-serif; font-size:12px; color:#8A8178;">Sales breakdown by category, sub-category, and top-performing products</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cat_color_map = {
        "Technology": COLORS["indigo"],
        "Furniture": COLORS["terracotta"],
        "Office Supplies": COLORS["teal"],
    }

    prod_col_l, prod_col_r = st.columns([1.0, 1.45], gap="small")

    with prod_col_l:
        cat_card = st.container(border=True, key="cat_card")
        with cat_card:
            fig_cat = px.pie(
                cat_summary,
                names="category",
                values="sales",
                color="category",
                color_discrete_map=cat_color_map,
            )
            fig_cat.update_traces(
                textposition="inside",
                texttemplate="<b>%{value:$,.0f}<br>(%{percent})</b>",
                textfont=dict(family="Plus Jakarta Sans", size=13, color="#FFFFFF"),
                marker=dict(line=dict(color="#F2ECE4", width=2)),
                hovertemplate="<b>%{label}</b><br>Sales: $%{value:,.2f} (%{percent})<extra></extra>",
            )
            fig_cat.update_layout(
                paper_bgcolor="#F2ECE4",
                plot_bgcolor="#F2ECE4",
                font=dict(color=COLORS["text"], family="Plus Jakarta Sans"),
                title=dict(
                    text="<b>Sales by Category</b>",
                    x=0,
                    xanchor="left",
                    y=0.96,
                    yanchor="top",
                    font=dict(family="Fraunces, Georgia, serif", size=18, color="#231F20"),
                ),
                showlegend=False,
                height=340,
                margin=dict(l=8, r=8, t=58, b=8),
            )
            st.plotly_chart(fig_cat, width="stretch", config={"displaylogo": False})

            # Minimal inline SVG icons per category
            cat_icons = {
                "Technology": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3" width="20" height="14" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/></svg>',
                "Furniture": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 9V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v3"/><path d="M2 11a2 2 0 0 1 2 2v2h16v-2a2 2 0 0 1 4 0v5a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2z"/></svg>',
                "Office Supplies": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21.44 11.05l-9.19 9.19a6 6 0 0 1-8.49-8.49l9.19-9.19a4 4 0 0 1 5.66 5.66l-9.2 9.19a2 2 0 0 1-2.83-2.83l8.49-8.48"/></svg>',
            }

            legend_items = []
            for _, row in cat_summary.iterrows():
                cat = row["category"]
                icon_color = cat_color_map.get(cat, COLORS["indigo"])
                svg_template = cat_icons.get(
                    cat,
                    '<svg width="12" height="12" viewBox="0 0 12 12"><circle cx="6" cy="6" r="5" fill="{c}"/></svg>',
                )
                svg_html = svg_template.format(c=icon_color)
                legend_items.append(
                    f"<div style='display:flex;align-items:center;gap:6px;'>"
                    f"{svg_html}"
                    f"<span style='font-family:\"Plus Jakarta Sans\",sans-serif;font-size:12px;font-weight:500;color:#231F20;'>{cat}</span>"
                    f"</div>"
                )

            st.markdown(
                f"<div style='display:flex;justify-content:center;align-items:center;flex-wrap:wrap;gap:18px;padding-top:4px;padding-bottom:6px;'>{''.join(legend_items)}</div>",
                unsafe_allow_html=True,
            )


# --------------------------------------------------
# 14B-2. Tab 2: Product Performance — Sales by Sub-Category
# --------------------------------------------------

    with prod_col_r:
        subcat_card = st.container(border=True, key="subcat_card")
        with subcat_card:
            cat_color_map = {
                "Technology": COLORS["indigo"],
                "Furniture": COLORS["terracotta"],
                "Office Supplies": COLORS["teal"],
            }

            subcat_top = (
                filtered_df.groupby(["sub_category", "category"], as_index=False)["sales"]
                .sum()
                .sort_values("sales", ascending=False)
                .head(9)
                .sort_values("sales", ascending=False)
            )
            subcat_top["label"] = subcat_top["sales"].apply(
                lambda v: f"<b>${v / 1_000:.1f}K</b>"
            )

            fig_subcat = px.bar(
                subcat_top,
                x="sales",
                y="sub_category",
                orientation="h",
                color="category",
                color_discrete_map=cat_color_map,
                text="label",
                custom_data=["category"],
                category_orders={"sub_category": subcat_top["sub_category"].tolist()},
            )
            fig_subcat.update_traces(
                textposition="outside",
                cliponaxis=False,
                marker_line_width=0,
                textfont=dict(
                    family="Plus Jakarta Sans",
                    size=11,
                    color="#231F20",
                ),
                hovertemplate="<b>%{y}</b> (%{customdata[0]})<br>Sales: $%{x:,.2f}<extra></extra>",
            )
            fig_subcat.for_each_trace(
                lambda t: t.update(
                    textfont=dict(
                        family="Plus Jakarta Sans",
                        size=11,
                        color="#231F20",
                    )
                )
            )
            fig_subcat.update_layout(
                paper_bgcolor="#F2ECE4",
                plot_bgcolor="#F2ECE4",
                font=dict(color=COLORS["text"], family="Plus Jakarta Sans"),
                title=dict(
                    text="<b>Sales by Sub-Category</b>",
                    x=0,
                    xanchor="left",
                    y=0.96,
                    yanchor="top",
                    font=dict(
                        family="Fraunces, Georgia, serif",
                        size=18,
                        color="#231F20",
                    ),
                ),
                xaxis_title="",
                yaxis_title="",
                showlegend=False,
                height=370,
                margin=dict(l=8, r=52, t=58, b=8),
            )
            fig_subcat.update_xaxes(
                visible=False,
                range=[0, subcat_top["sales"].max() * 1.22],
            )
            fig_subcat.update_yaxes(
                showgrid=False,
                tickfont=dict(color=COLORS["text"], size=11),
            )
            try:
                fig_subcat.update_traces(marker_cornerradius=5)
            except Exception:
                pass

            st.plotly_chart(
                fig_subcat,
                width="stretch",
                config={"displaylogo": False},
            )

# --------------------------------------------------
# 14C. Tab 2: Product Performance — Top 10 Products Table
# --------------------------------------------------

    st.write("")
    top_prod_card = st.container(border=True, key="top_prod_card")
    with top_prod_card:
        st.markdown(
            """
            <div style="margin-bottom:10px;">
                <div style="font-family:'Fraunces',Georgia,serif; font-size:18px; font-weight:700; color:#231F20; line-height:1.2;">Top 10 Products</div>
                <div style="font-family:'Plus Jakarta Sans',sans-serif; font-size:12px; font-weight:300; color:#8A8178; letter-spacing:0.01em;">Highest-grossing products</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        top_products = (
            filtered_df.groupby(["product_name", "category", "sub_category"], as_index=False)
            .agg(
                total_orders=("order_id", "nunique"),
                total_sales=("sales", "sum"),
            )
            .sort_values("total_sales", ascending=False)
            .head(10)
            .reset_index(drop=True)
        )
        top_products.insert(0, "No.", range(1, len(top_products) + 1))

        top_products = top_products.rename(
            columns={
                "product_name": "Product Name",
                "category": "Category",
                "sub_category": "Sub-Category",
                "total_orders": "Total Orders",
                "total_sales": "Total Sales",
            }
        )
        def highlight_top_product(row):
            if row["No."] == 1:
                return ["background-color: #97afcf; font-weight: 600; color: #231F20;"] * len(row)
            elif row["No."] == 2:
                return ["background-color: #cad8eb; font-weight: 600; color: #231F20;"] * len(row)
            elif row["No."] == 3:
                return ["background-color: #EEF1F5; font-weight: 600; color: #231F20;"] * len(row)
            return [""] * len(row)

        styled_top_product = top_products.style.apply(highlight_top_product, axis=1)

        st.dataframe(
            styled_top_product,
            width="stretch",
            hide_index=True,
            column_config={
                "No.": st.column_config.NumberColumn(format="%d", width=50),
                "Total Orders": st.column_config.NumberColumn(format="%d"),
                "Total Sales": st.column_config.NumberColumn(format="dollar"),
            },
        )

# --------------------------------------------------
# 15A. Tab 2: Customer & Transaction Insights — Sales by Customer Segment
# --------------------------------------------------

    st.markdown(
        """
        <div style="margin-top:26px; margin-bottom:10px;">
            <div style="font-family:'Fraunces',Georgia,serif; font-size:20px; font-weight:700; color:#231F20; letter-spacing:0.02em;">CUSTOMER &amp; TRANSACTION INSIGHTS</div>
            <div style="font-family:'Plus Jakarta Sans',sans-serif; font-size:12px; color:#8A8178;">Revenue distribution by customer segment and highest-value accounts</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cust_col_l, cust_col_r = st.columns([1.0, 1.45], gap="small")

    with cust_col_l:
        seg_card = st.container(border=True, key="seg_card")
        with seg_card:
            st.markdown(
                """
                <div style="font-family:'Fraunces',Georgia,serif; font-size:18px; font-weight:700; color:#231F20; margin-bottom:4px;">
                    Sales by Customer Segment
                </div>
                """,
                unsafe_allow_html=True,
            )

            seg_color_map = {
                "Consumer": COLORS["indigo"],
                "Corporate": COLORS["terracotta"],
                "Home Office": COLORS["teal"],
            }

            seg_summary = (
                filtered_df.groupby("segment", as_index=False)
                .agg(
                    sales=("sales", "sum"),
                    orders=("order_id", "nunique"),
                    customers=("customer_id", "nunique"),
                )
                .sort_values("sales", ascending=False)
            )
            total_seg_sales = seg_summary["sales"].sum()
            seg_summary["share"] = (
                (seg_summary["sales"] / total_seg_sales * 100)
                if total_seg_sales > 0
                else 0
            )
            seg_summary["label"] = seg_summary.apply(
                lambda r: f"<b>${r['sales'] / 1_000:,.1f}K</b><br>({r['share']:.1f}%)",
                axis=1,
            )

            fig_seg = px.bar(
                seg_summary,
                x="segment",
                y="sales",
                color="segment",
                color_discrete_map=seg_color_map,
                text="label",
                custom_data=["orders", "customers", "share"],
            )
            fig_seg.update_traces(
                width=0.6,
                textposition="outside",
                cliponaxis=False,
                marker_line_width=0,
                textfont=dict(
                    family="Plus Jakarta Sans",
                    size=12,
                    color="#231F20",
                ),
                hovertemplate=(
                    "<b>%{x}</b><br>"
                    "Sales: $%{y:,.2f} (%{customdata[2]:.1f}%)<br>"
                    "Orders: %{customdata[0]:,}<br>"
                    "Customers: %{customdata[1]:,}<extra></extra>"
                ),
            )
            fig_seg.update_layout(
                paper_bgcolor="#F2ECE4",
                plot_bgcolor="#F2ECE4",
                bargap=0.18,
                font=dict(color=COLORS["text"], family="Plus Jakarta Sans"),
                xaxis_title="",
                yaxis_title="",
                showlegend=False,
                height=390,
                margin=dict(l=24, r=24, t=15, b=0),
            )
            fig_seg.update_yaxes(
                visible=False,
                range=[0, seg_summary["sales"].max() * 1.24 if len(seg_summary) > 0 else 1],
            )
            fig_seg.update_xaxes(
                showgrid=False,
                showticklabels=False,
            )
            try:
                fig_seg.update_traces(marker_cornerradius=6)
            except Exception:
                pass

            st.plotly_chart(
                fig_seg,
                width="stretch",
                config={"displaylogo": False},
            )

            # Segment labels with inline SVG icons pulled closer under the bars
            seg_icons = {
                "Consumer": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>',
                "Corporate": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M9 9h2"/><path d="M13 9h2"/><path d="M9 13h2"/><path d="M13 13h2"/><path d="M9 17h6"/></svg>',
                "Home Office": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5L12 3l9 7.5"/><path d="M5 9.5V20h14V9.5"/><path d="M10 20v-6h4v6"/></svg>',
            }

            seg_label_cells = []
            for _, row in seg_summary.iterrows():
                seg = row["segment"]
                icon_color = seg_color_map.get(seg, COLORS["indigo"])
                svg_template = seg_icons.get(
                    seg,
                    '<svg width="12" height="12" viewBox="0 0 12 12"><circle cx="6" cy="6" r="5" fill="{c}"/></svg>',
                )
                svg_html = svg_template.format(c=icon_color)
                seg_label_cells.append(
                    f"<div style='flex:1;display:flex;justify-content:center;align-items:center;gap:6px;'>"
                    f"{svg_html}"
                    f"<span style='font-family:\"Plus Jakarta Sans\",sans-serif;font-size:14px;font-weight:500;color:#231F20;'>{seg}</span>"
                    f"</div>"
                )

            st.markdown(
                f"<div style='display:flex;justify-content:space-around;align-items:center;padding:0 24px 8px 24px;margin-top:-40px;'>{''.join(seg_label_cells)}</div>",
                unsafe_allow_html=True,
            )

# --------------------------------------------------
# 15B. Tab 2: Customer & Transaction Insights — Top 10 Customers Table
# --------------------------------------------------

    with cust_col_r:
        top_cust_card = st.container(border=True, key="top_cust_card")
        with top_cust_card:
            st.markdown(
                """
                <div style="margin-bottom:10px;">
                    <div style="font-family:'Fraunces',Georgia,serif; font-size:18px; font-weight:700; color:#231F20; line-height:1.2;">Top 10 Customers</div>
                    <div style="font-family:'Plus Jakarta Sans',sans-serif; font-size:12px; font-weight:300; color:#8A8178; letter-spacing:0.01em;">Highest-spending customers by total sales</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            cust_df = filtered_df.copy()
            cust_df["order_date"] = pd.to_datetime(cust_df["order_date"], errors="coerce")

            top_customers = (
                cust_df.groupby(["customer_name", "segment"], as_index=False)
                .agg(
                    last_order_date=("order_date", "max"),
                    total_orders=("order_id", "nunique"),
                    total_sales=("sales", "sum"),
                )
                .sort_values("total_sales", ascending=False)
                .head(10)
                .reset_index(drop=True)
            )
            top_customers["last_order_date"] = top_customers["last_order_date"].dt.strftime("%Y-%m-%d")
            top_customers.insert(0, "No.", range(1, len(top_customers) + 1))

            top_customers = top_customers.rename(
                columns={
                    "customer_name": "Customer Name",
                    "segment": "Segment",
                    "last_order_date": "Last Order Date",
                    "total_orders": "Total Orders",
                    "total_sales": "Total Sales",
                }
            )

            def highlight_top_customer(row):
                if row["No."] == 1:
                    return ["background-color: #97afcf; font-weight: 600; color: #231F20;"] * len(row)
                elif row["No."] == 2:
                    return ["background-color: #cad8eb; font-weight: 600; color: #231F20;"] * len(row)
                elif row["No."] == 3:
                    return ["background-color: #EEF1F5; font-weight: 600; color: #231F20;"] * len(row)
                return [""] * len(row)


            styled_top_customers = top_customers.style.apply(highlight_top_customer, axis=1)

            st.dataframe(
                styled_top_customers,
                width="stretch",
                hide_index=True,
                height=388,
                column_config={
                    "No.": st.column_config.NumberColumn(format="%d", width=50),
                    "Last Order Date": st.column_config.TextColumn(),
                    "Total Orders": st.column_config.NumberColumn(format="%d"),
                    "Total Sales": st.column_config.NumberColumn(format="$%,.2f"),
                },
            )

# --------------------------------------------------
# 16. Tab 2: Customer & Transaction Insights — Searchable Transaction List
# --------------------------------------------------

    st.markdown("<div style='margin-top:16px;'></div>", unsafe_allow_html=True)

    tx_card = st.container(border=True, key="tx_card")
    with tx_card:
        st.markdown(
            """
            <style>
                .st-key-tx_search_btn button {
                    background-color: #C86D51;
                    color: #FAF7F2;
                    border: 1px solid #C86D51;
                    font-family: 'Plus Jakarta Sans', sans-serif;
                    font-size: 13px;
                    font-weight: 500;
                    border-radius: 8px;
                    transition: background-color 0.15s ease, border-color 0.15s ease;
                }
                .st-key-tx_search_btn button:hover {
                    background-color: #4A7C75;
                    border-color: #231F20;
                    color: #FAF7F2;
                }
                
                .st-key-tx_clear_btn button {
                    min-height: 28px !important;
                    height: 28px !important;
                    width: 30px !important;
                    padding: 0 !important;
                    font-size: 12px !important;
                    line-height: 1 !important;
                    border-radius: 8px !important;
                    background-color: #EAD0AE !important;
                    color: #7A726A !important;
                }
                .st-key-tx_clear_btn button:hover:not(:disabled) {
                    background-color: #C86D51 !important;
                    color: #231F20 !important;
                }

                div[data-testid="stColumn"]:has(input[aria-label="Sort by"]) [data-rac][role="group"],
                div[data-testid="stColumn"]:has(input[aria-label="Order"]) [data-rac][role="group"] {
                    background-color: #FFFFFF !important;
                    border: 1px solid #EAD0AE !important;
                    border-radius: 8px !important;
                    min-height: 34px !important;
                    height: 34px !important;
                    padding: 0 8px !important;
                }

                div[data-testid="stColumn"]:has(input[aria-label="Sort by"]) input,
                div[data-testid="stColumn"]:has(input[aria-label="Order"]) input {
                    font-family: 'Plus Jakarta Sans', sans-serif !important;
                    font-size: 11.5px !important;
                    color: #231F20 !important;
                    line-height: 1.2 !important;
                }

                div[data-testid="stColumn"]:has(input[aria-label="Sort by"]) button[aria-label="Open"],
                div[data-testid="stColumn"]:has(input[aria-label="Order"]) button[aria-label="Open"] {
                    color: #7A726A !important;
                }

            </style>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div style="margin-bottom:12px;">
                <div style="font-family:'Fraunces',Georgia,serif; font-size:18px; font-weight:700; color:#231F20; line-height:1.2;">Transaction List</div>
                <div style="font-family:'Plus Jakarta Sans',sans-serif; font-size:12px; font-weight:300; color:#8A8178; letter-spacing:0.01em;">Search, sort, and inspect individual order details</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Controls row: Search + Clear (×) + Search Button + Sort By + Sort Order
        ctrl_search, ctrl_btn, ctrl_sort, ctrl_dir, ctrl_clear = st.columns(
            [2.2, 0.45, 0.7, 0.7, 0.22], gap="xsmall", vertical_alignment="center",
        )

        if "tx_applied_query" not in st.session_state:
            st.session_state["tx_applied_query"] = ""
        if "tx_search" not in st.session_state:
            st.session_state["tx_search"] = ""

        def _clear_tx_search():
            st.session_state["tx_search"] = ""
            st.session_state["tx_applied_query"] = ""

        with ctrl_search:
            search_query = st.text_input(
                "Search transactions",
                placeholder="Search by Order ID, Customer Name, Product, City...",
                label_visibility="collapsed",
                key="tx_search",
            )

        with ctrl_clear:
            st.button(
                "✕",
                key="tx_clear_btn",
                help="Clear search",
                use_container_width=True,
                on_click=_clear_tx_search,
                disabled=not bool(st.session_state.get("tx_search", "").strip()),
            )

        with ctrl_btn:
            search_clicked = st.button(
                "Search",
                key="tx_search_btn",
                type="primary",
                use_container_width=True,
            )

        if search_clicked:
            st.session_state["tx_applied_query"] = (search_query or "").strip()


        with ctrl_sort:
            sort_option = st.selectbox(
                "Sort by",
                options=["Order Date", "Ship Date", "Total Sales"],
                index=0,
                label_visibility="collapsed",
                key="tx_sort_by",
            )

        with ctrl_dir:
            sort_order = st.selectbox(
                "Order",
                options=["Descending", "Ascending"],
                index=0,
                label_visibility="collapsed",
                key="tx_sort_dir",
            )

        # Prepare transaction dataframe
        tx_df = filtered_df.copy()
        tx_df["order_date"] = pd.to_datetime(tx_df["order_date"], errors="coerce")

        # Apply search filter across key text columns
        q = st.session_state["tx_applied_query"]
        if q:
            search_cols = [
                c for c in [
                    "order_id",
                    "customer_name",
                    "segment",
                    "product_name",
                    "category",
                    "sub_category",
                    "city",
                    "state",
                ]
                if c in tx_df.columns
            ]
            mask = tx_df[search_cols].astype(str).apply(
                lambda col: col.str.contains(q, case=False, na=False)
            ).any(axis=1)
            tx_df = tx_df[mask]

        # Apply sorting
        sort_col_map = {
            "Order Date": "order_date",
            "Total Sales": "sales",
            "Ship Date": "ship_date"
        }
        sort_col = sort_col_map[sort_option]
        ascending = sort_order == "Ascending"
        if sort_col in tx_df.columns:
            tx_df = tx_df.sort_values(sort_col, ascending=ascending, na_position="last")

        # Prepare ship_date if present
        if "ship_date" in tx_df.columns:
            tx_df["ship_date"] = pd.to_datetime(tx_df["ship_date"], errors="coerce")

        # Select & order columns
        display_cols = [
            "order_id",
            "order_date",
            "ship_date",
            "ship_mode",
            "customer_id",
            "customer_name",
            "segment",
            "product_id",
            "product_name",
            "category",
            "sub_category",
            "sales",
        ]
        available_cols = [c for c in display_cols if c in tx_df.columns]
        tx_display = tx_df[available_cols].copy().reset_index(drop=True)

        # Insert 1-based row number column
        tx_display.insert(0, "No.", range(1, len(tx_display) + 1))

        # Format dates as YYYY-MM-DD
        if "order_date" in tx_display.columns:
            tx_display["order_date"] = tx_display["order_date"].dt.strftime("%Y-%m-%d")
        if "ship_date" in tx_display.columns:
            tx_display["ship_date"] = tx_display["ship_date"].dt.strftime("%Y-%m-%d")

        tx_display = tx_display.rename(
            columns={
                "order_id": "Order ID",
                "order_date": "Order Date",
                "ship_date": "Ship Date",
                "ship_mode": "Ship Mode",
                "customer_id": "Customer ID",
                "customer_name": "Customer Name",
                "segment": "Segment",
                "product_id": "Product ID",
                "product_name": "Product Name",
                "category": "Category",
                "sub_category": "Sub-Category",
                "sales": "Sales",
            }
        )

        # Compact result count
        st.markdown(
            f"<div style='font-family:\"Plus Jakarta Sans\",sans-serif;font-size:11px;color:#8A8178;margin:4px 0 8px 0;'>Showing <b>{len(tx_display):,}</b> matching transactions</div>",
            unsafe_allow_html=True,
        )

        st.dataframe(
            tx_display,
            width="stretch",
            hide_index=True,
            height=420,
            column_config={
                "No.": st.column_config.NumberColumn(format="%d", width=55),
                "Order ID": st.column_config.TextColumn(width=115),
                "Order Date": st.column_config.TextColumn(width=90),
                "Ship Date": st.column_config.TextColumn(width=90),
                "Ship Mode": st.column_config.TextColumn(width=115),
                "Customer ID": st.column_config.TextColumn(width=85),
                "Customer Name": st.column_config.TextColumn(width=155),
                "Segment": st.column_config.TextColumn(width=90),
                "Product ID": st.column_config.TextColumn(width=135),
                "Product Name": st.column_config.TextColumn(width=260),
                "Category": st.column_config.TextColumn(width=115),
                "Sub-Category": st.column_config.TextColumn(width=95),
                "Sales": st.column_config.NumberColumn(format="$%,.2f", width=90),
            },
        )

# --------------------------------------------------
# 17. Tab 3: Forecast — KPI Cards
# --------------------------------------------------

@st.cache_data(show_spinner=False)
def get_forecast_results(db_path: str = "superstore.db") -> dict:
    return run_forecast(db_path=db_path, save_csv=False)


with tab3:
    fc = get_forecast_results("superstore.db")

    test_series = fc["test"]
    future_forecast = fc["future_forecast"]
    best_model = fc["best_model"]

    hw_mae = float(fc["hw_mae"])
    hw_rmse = float(fc["hw_rmse"])
    base_mae = float(fc["baseline_mae"])
    base_rmse = float(fc["baseline_rmse"])

    # Dynamic year & forecast horizon labels (supports uploaded/updated datasets)
    test_year = int(test_series.index.max().year) if len(test_series) > 0 else 2018
    if len(future_forecast) > 0:
        start_lbl = future_forecast.index[0].strftime("%b")
        end_lbl = future_forecast.index[-1].strftime("%b %Y")
        horizon_lbl = f"{start_lbl}–{end_lbl}"
    else:
        horizon_lbl = "Next 3 Months"

    # Relative improvement vs. Seasonal Naive baseline
    if best_model == "Holt-Winters":
        best_mae, best_rmse = hw_mae, hw_rmse
        mae_pct = ((base_mae - hw_mae) / base_mae * 100) if base_mae else 0.0
        rmse_pct = ((base_rmse - hw_rmse) / base_rmse * 100) if base_rmse else 0.0
        mae_sub_html = (
            f'<div class="kpi-sub">vs baseline ({mae_pct:.1f}% lower, ${base_mae:,.2f})</div>'
        )
        rmse_sub_html = (
            f'<div class="kpi-sub">vs baseline ({rmse_pct:.1f}% lower, ${base_rmse:,.2f})</div>'
        )
        winner_sub = "vs baseline (seasonal naive)"
    else:
        best_mae, best_rmse = base_mae, base_rmse
        mae_sub_html = f'<div class="kpi-sub">vs Holt-Winters (${hw_mae:,.2f})</div>'
        rmse_sub_html = f'<div class="kpi-sub">vs Holt-Winters (${hw_rmse:,.2f})</div>'
        winner_sub = "vs baseline (seasonal naive)"

    next_3m_total = float(future_forecast.sum()) if len(future_forecast) > 0 else 0.0

    st.markdown(
        f"""
        <div style="margin:6px 0 14px 0;">
            <div style="font-family:'Fraunces',Georgia,serif; font-size:20px; font-weight:700; color:#231F20; letter-spacing:0.02em;">FORECASTING &amp; MODEL EVALUATION</div>
            <div style="font-family:'Plus Jakarta Sans',sans-serif; font-size:12px; color:#8A8178;">Train/Test validation ({test_year - 3}–{test_year - 1} vs. {test_year}) • Baseline: Seasonal Naive vs. Holt-Winters</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    k1, k2, k3, k4 = st.columns([1, 1, 1.05, 1], gap="small")

    with k1:
        st.markdown(
            f"""
            <div class="kpi-card" style="justify-content:space-between;">
                <div class="kpi-label">Best Model</div>
                <div class="kpi-value-row" style="margin-bottom:0;">
                    <span class="kpi-value-text">{best_model}</span>
                </div>
                <div class="kpi-sub">{winner_sub}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k2:
        st.markdown(
            f"""
            <div class="kpi-card" style="justify-content:space-between;">
                <div class="kpi-label">Mean Absolute Error (MAE)</div>
                <div class="kpi-value-row" style="margin-bottom:0;">
                    <span class="kpi-value">${best_mae:,.2f}</span>
                </div>
                {mae_sub_html}
            </div>
            """,
            unsafe_allow_html=True,
        )

    with k3:
        st.markdown(
            f"""
            <div class="kpi-card" style="justify-content:space-between;">
                <div class="kpi-label" style="white-space:nowrap;">Root Mean Squared Error (RMSE)</div>
                <div class="kpi-value-row" style="margin-bottom:0;">
                    <span class="kpi-value">${best_rmse:,.2f}</span>
                </div>
                {rmse_sub_html}
            </div>
            """,
            unsafe_allow_html=True,
        )


    with k4:
        st.markdown(
            f"""
            <div class="kpi-card" style="justify-content:space-between;">
                <div class="kpi-label">Next 3-Months Forecast</div>
                <div class="kpi-value-row" style="margin-bottom:0;">
                    <span class="kpi-value">${next_3m_total:,.2f}</span>
                </div>
                <div class="kpi-sub">{horizon_lbl} projection</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# --------------------------------------------------
# 18A. Tab 3: Forecast — Actual vs. Predicted Card
# --------------------------------------------------

with tab3:
    st.write("")

    eval_col_l, eval_col_r = st.columns([1.95, 1.0], gap="small")

    with eval_col_l:
        actual_pred_card = st.container(border=True, key="actual_pred_card")
        with actual_pred_card:
            test_series = fc["test"]
            baseline_pred = fc["baseline_pred"]
            hw_pred = fc["hw_pred"]

            test_year = int(test_series.index.max().year) if len(test_series) > 0 else 2018
            hw_label = (
                "Holt-Winters (Best)"
                if best_model == "Holt-Winters"
                else "Holt-Winters"
            )
            base_label = (
                "Seasonal Naive (Best)"
                if best_model == "Seasonal Naive"
                else "Seasonal Naive (Baseline)"
            )

            fig_eval = go.Figure()

            # Actual (solid)
            fig_eval.add_trace(
                go.Scatter(
                    x=test_series.index,
                    y=test_series.values,
                    mode="lines",
                    name=f"Actual ({test_year})",
                    line=dict(color=COLORS["indigo"], width=2.3),
                    hovertemplate="%{x|%b %Y}<br>Actual: $%{y:,.2f}<extra></extra>",
                )
            )

            # Holt-Winters (dashed)
            fig_eval.add_trace(
                go.Scatter(
                    x=hw_pred.index,
                    y=hw_pred.values,
                    mode="lines",
                    name=hw_label,
                    line=dict(color=COLORS["terracotta"], width=2.2, dash="dash"),
                    hovertemplate="%{x|%b %Y}<br>Holt-Winters: $%{y:,.2f}<extra></extra>",
                )
            )

            # Seasonal Naive baseline (dotted)
            fig_eval.add_trace(
                go.Scatter(
                    x=baseline_pred.index,
                    y=baseline_pred.values,
                    mode="lines",
                    name=base_label,
                    line=dict(color="#8A8178", width=2.0, dash="dot"),
                    hovertemplate="%{x|%b %Y}<br>Seasonal Naive: $%{y:,.2f}<extra></extra>",
                )
            )

            # Tick labels: show year under Jan and Dec; short month names in between
            tick_vals = list(test_series.index)
            tick_text = [
                d.strftime("%b '%y") if d.month in (1, 12) else d.strftime("%b")
                for d in tick_vals
            ]

            fig_eval.update_layout(
                paper_bgcolor="#F2ECE4",
                plot_bgcolor="#F2ECE4",
                font=dict(color=COLORS["text"], family="Plus Jakarta Sans"),
                title=dict(
                    text=(
                        f"<b>Actual vs. Predicted ({test_year})</b>"
                        f"<br><span style='font-family:\"Plus Jakarta Sans\",sans-serif; font-size:11px; font-weight:300; color:#8A8178; letter-spacing:0.01em;'>"
                        f"Monthly sales comparison between actual and forecast models"
                        f"</span>"
                    ),
                    x=0,
                    xanchor="left",
                    y=0.96,
                    yanchor="top",
                    font=dict(
                        family="Fraunces, Georgia, serif",
                        size=18,
                        color="#231F20",
                    ),
                ),
                legend=dict(
                    orientation="h",
                    x=1.0,
                    xanchor="right",
                    y=1.16,
                    yanchor="top",
                    bgcolor="rgba(0,0,0,0)",
                    font=dict(size=11, color=COLORS["text"]),
                ),
                hovermode="x unified",
                showlegend=True,
                height=340,
                margin=dict(l=8, r=12, t=78, b=16),
            )

            x_min = test_series.index.min() - pd.Timedelta(days=6) if len(test_series) > 0 else None
            x_max = test_series.index.max() + pd.Timedelta(days=14) if len(test_series) > 0 else None

            fig_eval.update_xaxes(
                tickmode="array",
                tickvals=tick_vals,
                ticktext=tick_text,
                range=[x_min, x_max] if (x_min is not None and x_max is not None) else None,
                showgrid=False,
                linecolor=COLORS["border"],
                tickfont=dict(color=COLORS["muted"], size=11),
            )

            fig_eval.update_yaxes(
                gridcolor="#EDE8E1",
                tickprefix="$",
                tickformat="~s",
                tickfont=dict(color=COLORS["muted"], size=11),
            )

            st.plotly_chart(fig_eval, width="stretch", config={"displaylogo": False})

# --------------------------------------------------
# 18B. Tab 3: Forecast — Model Comparison Card
# --------------------------------------------------

    with eval_col_r:
        model_comp_card = st.container(border=True, key="model_comp_card")
        with model_comp_card:
            test_year = int(test_series.index.max().year) if len(test_series) > 0 else 2018

            comp_df = fc["comparison"].copy()
            comp_df = comp_df.rename(columns={
                "Model": "Model",
                "MAE": "MAE",
                "RMSE": "RMSE",
            })

            # Order rows so the selected best model appears first
            comp_df["_is_best"] = (comp_df["Model"] == best_model).astype(int)
            comp_df = (
                comp_df.sort_values(by=["_is_best", "RMSE"], ascending=[False, True])
                .drop(columns=["_is_best"])
            )

            def _status_badge(model_name: str) -> str:
                if model_name == best_model:
                    return (
                        '<span style="display:inline-block;background-color:#DDF3E8;color:#16803C;'
                        'font-size:11px;font-weight:600;padding:3px 9px;border-radius:999px;">Selected</span>'
                    )
                return (
                    '<span style="display:inline-block;background-color:#F2ECE4;color:#7A726A;'
                    'font-size:11px;font-weight:500;padding:3px 9px;border-radius:999px;">Baseline</span>'
                )

            rows_html = []
            for _, row in comp_df.iterrows():
                m_name = str(row["Model"])
                m_mae = float(row["MAE"])
                m_rmse = float(row["RMSE"])
                row_bg = "background-color:rgba(200, 109, 81, 0.08);" if m_name == best_model else ""
                rows_html.append(
                    f"<tr style='border-bottom:1px solid #EAE4DC;{row_bg}'>"
                    f"<td style='padding:10px 8px;font-weight:600;color:#231F20;'>{m_name}</td>"
                    f"<td style='padding:10px 8px;text-align:right;font-variant-numeric:tabular-nums;color:#231F20;'>${m_mae:,.2f}</td>"
                    f"<td style='padding:10px 8px;text-align:right;font-variant-numeric:tabular-nums;color:#231F20;'>${m_rmse:,.2f}</td>"
                    f"<td style='padding:10px 8px;text-align:center;'>{_status_badge(m_name)}</td>"
                    f"</tr>"
                )

            st.markdown(
                f"""
                <div style="min-height:360px;display:flex;flex-direction:column;justify-content:flex-start;">
                    <div style="margin-bottom:10px;">
                        <div style="font-family:Fraunces,Georgia,serif;font-size:18px;font-weight:700;color:#231F20;line-height:1.2;">Model Comparison</div>
                        <div style="font-family:'Plus Jakarta Sans',sans-serif;font-size:11px;font-weight:300;color:#8A8178;letter-spacing:0.01em;">Holdout evaluation metrics ({test_year})</div>
                    </div>
                    <div style="overflow-x:auto;">
                        <table style="width:100%;border-collapse:collapse;font-family:'Plus Jakarta Sans',sans-serif;font-size:12.5px;">
                            <thead>
                                <tr style="border-bottom:1.5px solid #DFD7CC;color:#7A726A;font-size:11px;text-transform:uppercase;letter-spacing:0.06em;">
                                    <th style="padding:8px 8px;text-align:center;font-weight:700;">Model</th>
                                    <th style="padding:8px 8px;text-align:center;font-weight:700;">MAE</th>
                                    <th style="padding:8px 8px;text-align:center;font-weight:700;">RMSE</th>
                                    <th style="padding:8px 8px;text-align:center;font-weight:700;">Status</th>
                                </tr>
                            </thead>
                            <tbody>
                                {''.join(rows_html)}
                            </tbody>
                        </table>
                    </div>
                    <div style="margin-top:6px;font-family:'Plus Jakarta Sans',sans-serif;font-size:14px;color:{COLORS['indigo']};line-height:1.55;">
                        <strong>Interpretation:</strong> Lower Mean Absolute Error (MAE) and Root Mean Squared Error (RMSE) indicate closer alignment with {test_year} actual monthly sales.
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

# --------------------------------------------------
# 19A. Tab 3: Forecast — Historical & 3-Month Forecast Card
# --------------------------------------------------

with tab3:
    st.write("")

    fc_row_l, fc_row_r = st.columns([1.95, 1.0], gap="small")

    with fc_row_l:
        forecast_card = st.container(border=True, key="forecast_card")
        with forecast_card:
            hist_series = fc.get("monthly_sales")
            if hist_series is None:
                hist_series = (
                    df.groupby("year_month")["sales"]
                    .sum()
                    .sort_index()
                )
            else:
                hist_series = pd.Series(hist_series).copy()
                hist_series.index = pd.to_datetime(hist_series.index, errors="coerce")
                hist_series = hist_series.dropna().sort_index()

            future_forecast = pd.Series(fc["future_forecast"]).copy()
            future_forecast.index = pd.to_datetime(future_forecast.index, errors="coerce")
            future_forecast = future_forecast.dropna().sort_index()

            start_year = int(hist_series.index.min().year) if len(hist_series) > 0 else 2015
            end_year = int(hist_series.index.max().year) if len(hist_series) > 0 else 2018

            if len(future_forecast) > 0:
                f_start_lbl = future_forecast.index[0].strftime("%b")
                f_end_lbl = future_forecast.index[-1].strftime("%b %Y")
                horizon_lbl = f"{f_start_lbl}–{f_end_lbl}"
            else:
                horizon_lbl = "Next 3 Months"

            fig_fc = go.Figure()

            # Historical sales (indigo line + blue/indigo area fill)
            fig_fc.add_trace(
                go.Scatter(
                    x=hist_series.index,
                    y=hist_series.values,
                    mode="lines",
                    name="Historical Sales (Actual)",
                    line=dict(color=COLORS["indigo"], width=2.4),
                    fill="tozeroy",
                    fillcolor="rgba(46, 64, 87, 0.08)",
                    hovertemplate="%{x|%b %Y}<br>Actual: $%{y:,.2f}<extra></extra>",
                )
            )

            # Plain dashed connector from last actual month to first forecast month (no fill)
            if len(hist_series) > 0 and len(future_forecast) > 0:
                fig_fc.add_trace(
                    go.Scatter(
                        x=[hist_series.index[-1], future_forecast.index[0]],
                        y=[float(hist_series.iloc[-1]), float(future_forecast.iloc[0])],
                        mode="lines",
                        line=dict(color=COLORS["terracotta"], width=2.4, dash="dash"),
                        hoverinfo="skip",
                        showlegend=False,
                    )
                )

            # Forecast tail (dashed terracotta line + terracotta area fill)
            model_tag = "Holt-Winters" if best_model == "Holt-Winters" else best_model
            if len(future_forecast) > 0:
                fig_fc.add_trace(
                    go.Scatter(
                        x=future_forecast.index,
                        y=future_forecast.values,
                        mode="lines",
                        name=f"Forecast ({model_tag})",
                        line=dict(color=COLORS["terracotta"], width=2.4, dash="dash"),
                        fill="tozeroy",
                        fillcolor="rgba(200, 109, 81, 0.16)",
                        hovertemplate="%{x|%b %Y}<br>Forecast: $%{y:,.2f}<extra></extra>",
                    )
                )

            # X-axis ticks: Jan & Jul for history + single Jan–Mar '19 span label
            hist_ticks = [d for d in hist_series.index if d.month in (1, 7)]
            tick_vals = list(hist_ticks)
            tick_text = [d.strftime("%b %Y") for d in hist_ticks]

            if len(future_forecast) > 0:
                first_fc_ts = future_forecast.index[0]
                span_label = (
                    f"{future_forecast.index[0].strftime('%b')}–"
                    f"{future_forecast.index[-1].strftime('%b \'%y')}"
                )
                if not tick_vals or (first_fc_ts - tick_vals[-1]).days >= 45:
                    tick_vals.append(first_fc_ts)
                    tick_text.append(span_label)

            x_min = hist_series.index.min() - pd.Timedelta(days=10) if len(hist_series) > 0 else None
            x_max = (
                future_forecast.index.max() + pd.Timedelta(days=12)
                if len(future_forecast) > 0
                else (hist_series.index.max() + pd.Timedelta(days=10) if len(hist_series) > 0 else None)
            )

            fig_fc.update_layout(
                paper_bgcolor="#F2ECE4",
                plot_bgcolor="#F2ECE4",
                font=dict(color=COLORS["text"], family="Plus Jakarta Sans"),
                title=dict(
                    text=(
                        "<b>Monthly Sales &amp; 3-Month Forecast</b>"
                        f"<br><span style='font-family:\"Plus Jakarta Sans\",sans-serif; font-size:11px; font-weight:300; color:#8A8178; letter-spacing:0.01em;'>"
                        f"Historical actuals ({start_year}–{end_year}) and {model_tag} projection ({horizon_lbl})"
                        f"</span>"
                    ),
                    x=0,
                    xanchor="left",
                    y=0.96,
                    yanchor="top",
                    font=dict(
                        family="Fraunces, Georgia, serif",
                        size=18,
                        color="#231F20",
                    ),
                ),
                legend=dict(
                    orientation="h",
                    x=1.0,
                    xanchor="right",
                    y=1.15,
                    yanchor="top",
                    bgcolor="rgba(0,0,0,0)",
                    font=dict(size=11, color=COLORS["text"]),
                ),
                hovermode="x unified",
                showlegend=True,
                height=380,
                margin=dict(l=8, r=10, t=78, b=24),
            )

            fig_fc.update_xaxes(
                tickmode="array",
                tickvals=tick_vals,
                ticktext=tick_text,
                tickangle=0,
                ticks="outside",
                ticklen=4,
                tickwidth=1,
                tickcolor=COLORS["border"],
                range=[x_min, x_max] if (x_min is not None and x_max is not None) else None,
                showgrid=False,
                linecolor=COLORS["border"],
                tickfont=dict(color=COLORS["muted"], size=11),
            )
            fig_fc.update_yaxes(
                gridcolor="#EDE8E1",
                tickprefix="$",
                tickformat="~s",
                tickfont=dict(color=COLORS["muted"], size=11),
            )

            # Subtle vertical dotted lines marking each new year (matching Tab 1)
            all_dates = list(hist_series.index) + list(future_forecast.index)
            years_present = sorted({d.year for d in all_dates if pd.notna(d)})
            for yr in years_present[1:]:
                fig_fc.add_vline(
                    x=pd.Timestamp(year=yr, month=1, day=1),
                    line_width=1.2,
                    line_dash="dot",
                    line_color="#F9C181",
                    layer="below",
                )

            st.plotly_chart(fig_fc, width="stretch", config={"displaylogo": False})

# --------------------------------------------------
# 19B. Tab 3: Forecast — Breakdown Table & Summary Card
# --------------------------------------------------

with fc_row_r:
    breakdown_card = st.container(border=True, key="breakdown_card")
    with breakdown_card:
        st.markdown(
            """
            <div style="margin-bottom: 10px;">
                <div style="font-family: 'Fraunces', Georgia, serif; font-size: 18px; font-weight: 700; color: #231F20; line-height: 1.2;">
                    3-Month Forecast Breakdown
                </div>
                <div style="font-family: 'Plus Jakarta Sans', sans-serif; font-size: 11px; font-weight: 300; color: #8A8178; letter-spacing: 0.01em; margin-top: 2px;">
                    Projected sales by month
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        hist_series = fc.get("monthly_sales")
        if hist_series is None:
            hist_series = (
                df.groupby("year_month")["sales"]
                .sum()
                .sort_index()
            )
        else:
            hist_series = pd.Series(hist_series).copy()
            hist_series.index = pd.to_datetime(hist_series.index, errors="coerce")
            hist_series = hist_series.dropna().sort_index()

        future_forecast = pd.Series(fc["future_forecast"]).copy()
        future_forecast.index = pd.to_datetime(future_forecast.index, errors="coerce")
        future_forecast = future_forecast.dropna().sort_index()

        if len(future_forecast) > 0:
            last_actual = float(hist_series.iloc[-1]) if len(hist_series) > 0 else None
            last_actual_lbl = hist_series.index[-1].strftime("%b") if len(hist_series) > 0 else "Prev"
            last_actual_short = (
                hist_series.index[-1].strftime("%b '%y")
                if len(hist_series) > 0
                else last_actual_lbl
            )

            prev_val = last_actual

            body_rows_html = []
            for ts, val in future_forecast.items():
                val_f = float(val)
                if prev_val is not None and prev_val != 0:
                    delta_pct = (val_f - prev_val) / prev_val * 100
                    delta_str = f"{delta_pct:+.1f}%"
                    delta_color = COLORS["positive"] if delta_pct >= 0 else COLORS["negative"]
                else:
                    delta_str = "—"
                    delta_color = "#8A8178"

                body_rows_html.append(
                    f"<tr style='border-bottom: 1px solid #EAE4DC;'>"
                    f"<td style='padding: 10px 8px; text-align: left; color: #231F20; font-weight: 600;'>{ts.strftime('%b %Y')}</td>"
                    f"<td style='padding: 10px 8px; text-align: right; color: #231F20; font-variant-numeric: tabular-nums;'>${val_f:,.2f}</td>"
                    f"<td style='padding: 10px 8px; text-align: right; color: {delta_color}; font-weight: 600; font-variant-numeric: tabular-nums;'>{delta_str}</td>"
                    f"</tr>"
                )
                prev_val = val_f

            table_html = (
                "<div style='overflow-x: auto; margin-top: 4px;'>"
                "<table style='width: 100%; border-collapse: collapse; background: transparent; font-family: \"Plus Jakarta Sans\", sans-serif; font-size: 12.5px;'>"
                "<thead>"
                "<tr style='border-bottom: 1.5px solid #DFD7CC; color: #7A726A; font-size: 11px; text-transform: uppercase; letter-spacing: 0.06em;'>"
                "<th style='padding: 8px 8px; text-align: center; font-weight: 700;'>Month</th>"
                "<th style='padding: 8px 8px; text-align: center; font-weight: 700;'>Forecast</th>"
                "<th style='padding: 8px 8px; text-align: center; font-weight: 700;'>vs previous month</th>"
                "</tr>"
                "</thead>"
                f"<tbody>{''.join(body_rows_html)}</tbody>"
                "</table>"
                "</div>"
            )
            st.markdown(table_html, unsafe_allow_html=True)

            fc_total = float(future_forecast.sum())
            fc_avg = float(future_forecast.mean())
            vs_last_actual_pct = (
                ((fc_avg - last_actual) / last_actual * 100)
                if (last_actual is not None and last_actual != 0)
                else None
            )

            last_actual_short = (
                hist_series.index[-1].strftime("%b '%y")
                if len(hist_series) > 0
                else last_actual_lbl
            )

            if vs_last_actual_pct is not None:
                badge_cls = "kpi-badge-pos" if vs_last_actual_pct >= 0 else "kpi-badge-neg"
                arrow = "▲" if vs_last_actual_pct >= 0 else "▼"
                sign_fmt = f"+{vs_last_actual_pct:.1f}%" if vs_last_actual_pct >= 0 else f"{vs_last_actual_pct:.1f}%"
                delta_badge_html = (
                    f'<span class="{badge_cls}" style="white-space:nowrap; font-size:0.68rem; padding:3px 9px;">'
                    f'{arrow} {sign_fmt} vs {last_actual_short}'
                    f'</span>'
                )
            else:
                delta_badge_html = '<span class="kpi-sub">3-month average</span>'

            # KPI-card summary block (sidebar-safe spacing)
            st.markdown(
                f"""
                <style>
                .st-key-breakdown_card .kpi-value {{
                    font-size: clamp(1.35rem, 1.7vw, 1.95rem);
                }}
                </style>
                <div style="border-top: 1px solid #EAE4DC; margin: 14px 0 10px 0; padding-top: 14px; display: flex; justify-content: space-between; align-items: flex-start; gap: clamp(12px, 2vw, 36px);">
                    <div style="flex: 1 1 0; min-width: 0;">
                        <div class="kpi-label">3-Month Total</div>
                        <div class="kpi-value-row" style="margin-bottom: 6px;">
                            <span class="kpi-value">${fc_total:,.0f}</span>
                        </div>
                        <div class="kpi-sub" style="white-space: nowrap;">{horizon_lbl} projection</div>
                    </div>
                    <div style="flex: 1 1 0; min-width: 0; text-align: right;">
                        <div class="kpi-label" style="text-align: right;">Monthly Avg</div>
                        <div class="kpi-value-row" style="margin-bottom: 6px; justify-content: flex-end;">
                            <span class="kpi-value">${fc_avg:,.0f}</span>
                        </div>
                        <div style="display: flex; justify-content: flex-end;">
                            {delta_badge_html}
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            model_tag = "Holt-Winters" if best_model == "Holt-Winters" else best_model
            st.caption(f"Model: {model_tag}")
        else:
            st.info("No forecast rows available.")
