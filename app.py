
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Credit Risk Analytics Dashboard",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. CUSTOM CSS
# =====================================================

st.markdown("""
<style>
    .main {
        background-color: #f5f7fb;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    [data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #e3e8ef;
        padding: 18px;
        border-radius: 12px;
    }

    h1, h2, h3 {
        color: #17365D;
    }

    div[data-testid="stSidebar"] {
        background-color: #eaf0f8;
    }
</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. DATA LOADING
# =====================================================

@st.cache_data
def load_data():

    file_path = Path(r"C:\Users\Ramprakash\Desktop\Python_Project\credit_risk_cleaned.csv")

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path.resolve()}"
        )

    data = pd.read_csv(file_path)

    # Standardize column names
    data.columns = data.columns.str.strip()

    # Ensure numeric columns are numeric
    numeric_columns = [
        "person_age",
        "person_income",
        "person_emp_length",
        "loan_amnt",
        "loan_int_rate",
        "loan_percent_income",
        "cb_person_cred_hist_length",
        "loan_status"
    ]

    for col in numeric_columns:
        if col in data.columns:
            data[col] = pd.to_numeric(
                data[col], errors="coerce"
            )

    # Standardize categorical columns
    categorical_columns = [
        "loan_grade",
        "loan_intent",
        "person_home_ownership",
        "cb_person_default_on_file"
    ]

    for col in categorical_columns:
        if col in data.columns:
            data[col] = (
                data[col].astype("string").str.strip().str.upper()
            )

    # Create age groups
    data["age_group"] = pd.cut(
        data["person_age"],
        bins=[17, 25, 35, 45, 55, float("inf")],
        labels=["18-25", "26-35", "36-45", "46-55", "56+"]
    )

    # Create employment groups
    data["employment_group"] = pd.cut(
        data["person_emp_length"],
        bins=[-1, 2, 5, 10, float("inf")],
        labels=["0-2 Years", "3-5 Years", "6-10 Years", "10+ Years"]
    )

    # Create loan burden groups
    data["loan_burden"] = pd.cut(
        data["loan_percent_income"],
        bins=[-0.001, 0.10, 0.20, 0.30, float("inf")],
        labels=["Low", "Moderate", "High", "Very High"]
    )

    # Create analytical risk segments
    previous_default = (
        data["cb_person_default_on_file"]
        .fillna("N")
        .eq("Y")
    )

    high_burden = data["loan_percent_income"] > 0.30

    data["risk_segment"] = np.select(
        [
            high_burden & previous_default,
            high_burden | previous_default
        ],
        [
            "High Risk",
            "Moderate Risk"
        ],
        default="Lower Risk"
    )

    return data


try:
    df = load_data()
except Exception as error:
    st.error(f"Unable to load dataset: {error}")
    st.stop()


# =====================================================
# 4. HELPER FUNCTIONS
# =====================================================

def default_rate(data, group_column):

    result = (
        data.groupby(group_column, observed=True)["loan_status"]
        .mean()
        .mul(100)
        .reset_index()
    )

    result.columns = [group_column, "Default Rate (%)"]

    return result


def status_labels(data):

    result = data.copy()

    result["Loan Status"] = result["loan_status"].map({
        0: "Non-Defaulted",
        1: "Defaulted"
    })

    return result


def show_chart(fig):

    fig.update_layout(
        template="plotly_white",
        font=dict(family="Arial", size=12),
        title_font=dict(size=17),
        margin=dict(l=30, r=30, t=65, b=35),
        legend_title_text=""
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =====================================================
# 5. SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("💳 Credit Risk Analytics")
st.sidebar.caption("FinTech Loan Portfolio Intelligence")

page = st.sidebar.radio(
    "Dashboard Navigation",
    [
        "Executive Overview",
        "Loan Risk Analysis",
        "Borrower Analysis",
        "Credit Risk Insights",
        "Data Explorer"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("Portfolio Filters")

grade_options = sorted(
    df["loan_grade"].dropna().unique().tolist()
)

purpose_options = sorted(
    df["loan_intent"].dropna().unique().tolist()
)

ownership_options = sorted(
    df["person_home_ownership"].dropna().unique().tolist()
)

selected_grades = st.sidebar.multiselect(
    "Loan Grade",
    grade_options,
    default=grade_options
)

selected_purposes = st.sidebar.multiselect(
    "Loan Purpose",
    purpose_options,
    default=purpose_options
)

selected_ownership = st.sidebar.multiselect(
    "Home Ownership",
    ownership_options,
    default=ownership_options
)

selected_status = st.sidebar.multiselect(
    "Loan Status",
    options=[0, 1],
    default=[0, 1],
    format_func=lambda x: (
        "Non-Defaulted" if x == 0 else "Defaulted"
    )
)

# Apply filters
filtered_df = df[
    df["loan_grade"].isin(selected_grades)
    & df["loan_intent"].isin(selected_purposes)
    & df["person_home_ownership"].isin(selected_ownership)
    & df["loan_status"].isin(selected_status)
].copy()

st.sidebar.divider()

st.sidebar.caption(
    f"Records available: {len(filtered_df):,}"
)

# =====================================================
# 6. MAIN DASHBOARD HEADER
# =====================================================

st.title("💳 Credit Risk Analytics Dashboard")

st.caption(
    "Interactive analysis of borrower profiles, "
    "loan characteristics and default risk."
)

st.divider()


# =====================================================
# PAGE 1: EXECUTIVE OVERVIEW
# =====================================================

if page == "Executive Overview":

    st.header("Executive Overview")

    if filtered_df.empty:
        st.warning("No records match the selected filters.")
        st.stop()

    total_loans = len(filtered_df)

    total_defaults = int(
        filtered_df["loan_status"].eq(1).sum()
    )

    total_non_defaults = int(
        filtered_df["loan_status"].eq(0).sum()
    )

    overall_default_rate = (
        filtered_df["loan_status"].mean() * 100
    )

    average_loan = filtered_df["loan_amnt"].mean()

    average_interest = filtered_df["loan_int_rate"].mean()

    average_income = filtered_df["person_income"].mean()

    # KPI CARDS
    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Loan Records",
        f"{total_loans:,}"
    )

    c2.metric(
        "Defaulted Loans",
        f"{total_defaults:,}"
    )

    c3.metric(
        "Default Rate",
        f"{overall_default_rate:.2f}%"
    )

    c4.metric(
        "Average Loan Amount",
        f"{average_loan:,.0f}"
        if pd.notna(average_loan) else "N/A"
    )

    c5, c6 = st.columns(2)

    c5.metric(
        "Average Interest Rate",
        f"{average_interest:.2f}%"
        if pd.notna(average_interest) else "N/A"
    )

    c6.metric(
        "Average Annual Income",
        f"{average_income:,.0f}"
        if pd.notna(average_income) else "N/A"
    )

    st.divider()

    # ROW 1
    left, right = st.columns(2)

    with left:

        status_data = pd.DataFrame({
            "Loan Status": ["Non-Defaulted", "Defaulted"],
            "Count": [total_non_defaults, total_defaults]
        })

        fig = px.pie(
            status_data,
            names="Loan Status",
            values="Count",
            hole=0.55,
            title="Loan Status Distribution"
        )

        show_chart(fig)

    with right:

        grade_data = (
            filtered_df["loan_grade"]
            .value_counts()
            .sort_index()
            .reset_index()
        )

        grade_data.columns = ["Loan Grade", "Loan Count"]

        fig = px.bar(
            grade_data,
            x="Loan Grade",
            y="Loan Count",
            color="Loan Count",
            title="Loan Portfolio by Grade",
            text_auto=True
        )

        show_chart(fig)

    # ROW 2
    left, right = st.columns(2)

    with left:

        purpose_data = (
            filtered_df["loan_intent"]
            .value_counts()
            .reset_index()
        )

        purpose_data.columns = ["Loan Purpose", "Count"]

        fig = px.bar(
            purpose_data,
            x="Loan Purpose",
            y="Count",
            title="Loans by Purpose",
            text_auto=True
        )

        fig.update_xaxes(tickangle=30)

        show_chart(fig)

    with right:

        fig = px.histogram(
            filtered_df,
            x="loan_amnt",
            nbins=30,
            title="Loan Amount Distribution",
            marginal="box"
        )

        show_chart(fig)

    st.subheader("Executive Portfolio Summary")

    st.dataframe(
        filtered_df[
            [
                "loan_grade",
                "loan_intent",
                "person_income",
                "loan_amnt",
                "loan_int_rate",
                "loan_status"
            ]
        ].head(20),
        use_container_width=True
    )


# =====================================================
# PAGE 2: LOAN RISK ANALYSIS
# =====================================================

elif page == "Loan Risk Analysis":

    st.header("Loan Risk Analysis")

    if filtered_df.empty:
        st.warning("No records match the selected filters.")
        st.stop()

    # 1. Default rate by grade
    grade_risk = default_rate(
        filtered_df,
        "loan_grade"
    ).sort_values("Default Rate (%)", ascending=False)

    fig = px.bar(
        grade_risk,
        x="loan_grade",
        y="Default Rate (%)",
        color="Default Rate (%)",
        text_auto=".2f",
        title="Default Rate by Loan Grade"
    )

    show_chart(fig)

    # 2. Horizontal bar
    fig = px.bar(
        grade_risk.sort_values("Default Rate (%)"),
        x="Default Rate (%)",
        y="loan_grade",
        orientation="h",
        text_auto=".2f",
        title="Loan Grade Risk Ranking"
    )

    show_chart(fig)

    # 3. Default rate by purpose
    purpose_risk = default_rate(
        filtered_df,
        "loan_intent"
    ).sort_values("Default Rate (%)", ascending=False)

    fig = px.bar(
        purpose_risk,
        x="loan_intent",
        y="Default Rate (%)",
        color="loan_intent",
        text_auto=".2f",
        title="Default Rate by Loan Purpose"
    )

    fig.update_xaxes(title="Loan Purpose")

    show_chart(fig)

    # 4. Default rate by home ownership
    ownership_risk = default_rate(
        filtered_df,
        "person_home_ownership"
    ).sort_values("Default Rate (%)", ascending=False)

    fig = px.bar(
        ownership_risk,
        x="person_home_ownership",
        y="Default Rate (%)",
        color="person_home_ownership",
        text_auto=".2f",
        title="Default Rate by Home Ownership"
    )

    show_chart(fig)

    st.divider()

    # 5. Stacked column chart
    status_df = status_labels(filtered_df)

    fig = px.histogram(
        status_df,
        x="loan_grade",
        color="Loan Status",
        barmode="stack",
        title="Defaulted vs Non-Defaulted Loans by Grade"
    )

    show_chart(fig)

    # 6. Interest rate by grade
    fig = px.box(
        filtered_df,
        x="loan_grade",
        y="loan_int_rate",
        color="loan_grade",
        title="Interest Rate Distribution by Loan Grade"
    )

    show_chart(fig)

    # 7. Loan amount by grade
    fig = px.violin(
        filtered_df,
        x="loan_grade",
        y="loan_amnt",
        color="loan_grade",
        box=True,
        points=False,
        title="Loan Amount Distribution by Grade"
    )

    show_chart(fig)

    st.subheader("Loan Risk Summary")

    st.write("Default rates are expressed as percentages.")

    st.dataframe(
        grade_risk,
        use_container_width=True
    )


# =====================================================
# PAGE 3: BORROWER ANALYSIS
# =====================================================

elif page == "Borrower Analysis":

    st.header("Borrower Analysis")

    if filtered_df.empty:
        st.warning("No records match the selected filters.")
        st.stop()

    status_df = status_labels(filtered_df)

    # 1. Age distribution
    fig = px.histogram(
        status_df,
        x="person_age",
        color="Loan Status",
        nbins=25,
        barmode="overlay",
        opacity=0.7,
        title="Borrower Age Distribution by Loan Status"
    )

    show_chart(fig)

    # 2. Income distribution
    fig = px.histogram(
        status_df,
        x="person_income",
        color="Loan Status",
        nbins=30,
        marginal="box",
        title="Annual Income Distribution by Loan Status"
    )

    show_chart(fig)

    # 3. Loan amount vs income
    fig = px.scatter(
        status_df,
        x="person_income",
        y="loan_amnt",
        color="Loan Status",
        opacity=0.55,
        hover_data=[
            "person_age",
            "loan_grade",
            "loan_intent"
        ],
        title="Annual Income vs Loan Amount"
    )

    show_chart(fig)

    # 4. Interest rate by status
    fig = px.box(
        status_df,
        x="Loan Status",
        y="loan_int_rate",
        color="Loan Status",
        title="Interest Rate by Loan Default Status"
    )

    show_chart(fig)

    # 5. Loan-to-income ratio
    fig = px.violin(
        status_df,
        x="Loan Status",
        y="loan_percent_income",
        color="Loan Status",
        box=True,
        points=False,
        title="Loan-to-Income Ratio by Default Status"
    )

    show_chart(fig)

    # 6. Default rate by age group
    age_risk = default_rate(
        filtered_df.dropna(subset=["age_group"]),
        "age_group"
    )

    fig = px.bar(
        age_risk,
        x="age_group",
        y="Default Rate (%)",
        color="Default Rate (%)",
        text_auto=".2f",
        title="Default Rate by Age Group"
    )

    show_chart(fig)

    # 7. Employment group
    employment_risk = default_rate(
        filtered_df.dropna(subset=["employment_group"]),
        "employment_group"
    )

    fig = px.bar(
        employment_risk,
        x="employment_group",
        y="Default Rate (%)",
        color="Default Rate (%)",
        text_auto=".2f",
        title="Default Rate by Employment Length"
    )

    show_chart(fig)

    # 8. Previous credit history
    history_risk = default_rate(
        filtered_df.dropna(
            subset=["cb_person_default_on_file"]
        ),
        "cb_person_default_on_file"
    )

    fig = px.bar(
        history_risk,
        x="cb_person_default_on_file",
        y="Default Rate (%)",
        color="cb_person_default_on_file",
        text_auto=".2f",
        title="Default Rate by Previous Credit History"
    )

    show_chart(fig)


# =====================================================
# PAGE 4: CREDIT RISK INSIGHTS
# =====================================================

elif page == "Credit Risk Insights":

    st.header("Credit Risk Insights")

    if filtered_df.empty:
        st.warning("No records match the selected filters.")
        st.stop()

    # 1. Correlation heatmap
    numeric_columns = [
        "person_age",
        "person_income",
        "person_emp_length",
        "loan_amnt",
        "loan_int_rate",
        "loan_percent_income",
        "cb_person_cred_hist_length",
        "loan_status"
    ]

    correlation = filtered_df[numeric_columns].corr()

    fig = px.imshow(
        correlation,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        title="Correlation Between Credit Risk Variables"
    )

    show_chart(fig)

    st.divider()

    # 2. Risk segmentation
    st.subheader("Borrower Risk Segmentation")

    segment_summary = (
        filtered_df.groupby("risk_segment", observed=True)
        .agg(
            Total_Borrowers=("loan_status", "count"),
            Defaulted_Borrowers=("loan_status", "sum"),
            Default_Rate=("loan_status", "mean")
        )
        .reset_index()
    )

    segment_summary["Default_Rate"] *= 100

    fig = px.bar(
        segment_summary,
        x="risk_segment",
        y="Default_Rate",
        color="risk_segment",
        text_auto=".2f",
        title="Default Rate by Risk Segment",
        labels={
            "risk_segment": "Risk Segment",
            "Default_Rate": "Default Rate (%)"
        }
    )

    show_chart(fig)

    # 3. Borrower distribution by segment
    fig = px.treemap(
        segment_summary,
        path=["risk_segment"],
        values="Total_Borrowers",
        title="Borrower Distribution by Risk Segment"
    )

    show_chart(fig)

    # 4. Loan burden analysis
    burden_risk = default_rate(
        filtered_df.dropna(subset=["loan_burden"]),
        "loan_burden"
    )

    fig = px.bar(
        burden_risk,
        x="loan_burden",
        y="Default Rate (%)",
        color="Default Rate (%)",
        text_auto=".2f",
        title="Default Rate by Loan-to-Income Category"
    )

    show_chart(fig)

    # 5. Portfolio composition by purpose
    purpose_count = (
        filtered_df["loan_intent"]
        .value_counts()
        .reset_index()
    )

    purpose_count.columns = ["Loan Purpose", "Loan Count"]

    fig = px.treemap(
        purpose_count,
        path=["Loan Purpose"],
        values="Loan Count",
        title="Loan Portfolio Composition by Purpose"
    )

    show_chart(fig)

    st.subheader("Risk Segment Details")

    st.dataframe(
        segment_summary,
        use_container_width=True
    )

    st.caption(
        "Risk segments are rule-based analytical categories, "
        "not validated credit approval or lending decisions."
    )


# =====================================================
# PAGE 5: DATA EXPLORER
# =====================================================

elif page == "Data Explorer":

    st.header("Data Explorer")

    if filtered_df.empty:
        st.warning("No records match the selected filters.")
        st.stop()

    st.write(
        f"Showing {len(filtered_df):,} records "
        f"out of {len(df):,} total records."
    )

    # Search filter
    search_term = st.text_input(
        "Search loan grade, purpose or ownership"
    )

    explorer_df = filtered_df.copy()

    if search_term:

        mask = (
            explorer_df["loan_grade"].astype(str).str.contains(
                search_term, case=False, na=False
            )
            |
            explorer_df["loan_intent"].astype(str).str.contains(
                search_term, case=False, na=False
            )
            |
            explorer_df["person_home_ownership"].astype(str).str.contains(
                search_term, case=False, na=False
            )
        )

        explorer_df = explorer_df[mask]

    st.dataframe(
        explorer_df,
        use_container_width=True,
        height=450
    )

    st.divider()

    # Download filtered dataset
    csv_data = explorer_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Filtered Dataset",
        data=csv_data,
        file_name="credit_risk_filtered.csv",
        mime="text/csv"
    )

    # Download summary report
    st.subheader("Quick Data Summary")

    st.dataframe(
        explorer_df.describe(),
        use_container_width=True
    )


# =====================================================
# FOOTER
# =====================================================

st.divider()




