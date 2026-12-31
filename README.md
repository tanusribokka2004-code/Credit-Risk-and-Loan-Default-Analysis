# Credit Risk & Loan Default Analysis using Python

## Project Overview

This project focuses on analyzing borrower and loan characteristics to identify patterns associated with loan defaults and understand potential credit risk across different borrower segments.

Using Python, I performed data cleaning, exploratory data analysis (EDA), risk segmentation, and visualization. I also developed an interactive **Streamlit dashboard** that allows users to explore loan portfolio characteristics and default patterns through dynamic filters and visualizations.

The analysis uses a publicly available **Credit Risk Dataset from Kaggle** and is intended for exploratory and educational purposes.

## Objectives

- Analyze borrower demographics and loan characteristics.
- Examine loan default patterns across different loan grades and purposes.
- Identify relationships between income, loan amount, interest rate, and default status.
- Explore the impact of credit history and previous defaults.
- Segment borrowers using selected risk indicators.
- Build an interactive dashboard for exploring credit risk patterns.

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data analysis and processing |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive visualizations |
| Streamlit | Interactive dashboard |
| Excel | Analytical summaries and reporting |
| Jupyter Notebook | Exploratory data analysis |

## Dataset

**Source:** [Credit Risk Dataset – Kaggle](https://www.kaggle.com/datasets/laotse/credit-risk-dataset)

The dataset contains borrower information, loan details, and loan repayment status.

Key columns include:

- `person_age` – Borrower's age
- `person_income` – Annual income
- `person_home_ownership` – Home ownership category
- `person_emp_length` – Employment length
- `loan_intent` – Purpose of the loan
- `loan_grade` – Loan grade
- `loan_amnt` – Loan amount
- `loan_int_rate` – Loan interest rate
- `loan_status` – Loan default indicator
- `loan_percent_income` – Loan amount as a proportion of annual income
- `cb_person_default_on_file` – Previous default history
- `cb_person_cred_hist_length` – Credit history length

**Target variable:**
- `loan_status = 1`: Default
- `loan_status = 0`: Non-default

## Project Workflow

### 1. Data Exploration
- Inspected dataset dimensions, column names, and data types.
- Analyzed missing values and duplicate records.
- Examined descriptive statistics and categorical distributions.

### 2. Data Cleaning and Preprocessing
- Handled missing values using median imputation for selected numerical columns.
- Removed duplicate records.
- Standardized categorical values.
- Converted appropriate columns to suitable data types.
- Investigated outliers using the IQR method.
- Performed basic business-rule validation.

### 3. Exploratory Data Analysis
Analyzed loan default patterns across:

- Loan grades
- Loan purposes
- Home ownership categories
- Borrower age groups
- Employment length
- Loan-to-income burden
- Previous credit default history

### 4. Risk Analysis
- Examined the relationship between loan amount and borrower income.
- Compared interest rates across borrower and loan categories.
- Analyzed correlations between numerical variables.
- Created exploratory borrower risk segments using loan burden and previous default history.

### 5. Interactive Streamlit Dashboard

Developed a multi-page dashboard with the following sections:

| Dashboard Page | Features |
|---|---|
| Executive Overview | Key performance indicators and overall loan portfolio summary |
| Loan Risk Analysis | Default patterns by loan grade, purpose, and loan burden |
| Borrower Analysis | Borrower demographics, income, and employment analysis |
| Credit Risk Insights | Risk segmentation and credit history analysis |
| Data Explorer | Filtered records, data preview, and CSV export |

### 6. Reporting
- Exported analytical summaries into an Excel workbook.
- Included category-wise and risk-segment analysis.
- Enabled filtered data exploration and CSV downloads through the dashboard.

## Dashboard Preview

Add screenshots of your Streamlit dashboard here after uploading them to your repository.

For example:

```markdown
![Executive Overview](screenshots/executive_overview.png)

![Loan Risk Analysis](screenshots/loan_risk_analysis.png)

![Borrower Analysis](screenshots/borrower_analysis.png)
```

## Project Structure

```text
Credit_Risk_Analysis/
│
├── data/
│   └── credit_risk_cleaned.csv
│
├── notebooks/
│   └── Credit_Risk_Analysis.ipynb
│
├── reports/
│   └── Credit_Risk_Analysis_Report.xlsx
│
├── screenshots/
│   ├── executive_overview.png
│   ├── loan_risk_analysis.png
│   └── borrower_analysis.png
│
├── app.py
├── requirements.txt
└── README.md
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/tanusri-bokka2004-code/Credit-Risk-Analysis.git
```

Replace the repository URL above if your actual GitHub username or repository name differs.

### 2. Navigate to the Project Folder

```bash
cd Credit-Risk-Analysis
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Dashboard

```bash
python -m streamlit run app.py
```

The dashboard should open in your browser at:

```text
http://localhost:8501
```

## Key Deliverables

- Cleaned credit risk dataset
- Python exploratory data analysis notebook
- Interactive Streamlit dashboard
- Excel analytical report
- Borrower risk segmentation

## Limitations

- This project uses a publicly available Kaggle dataset, not real customer data from a financial institution.
- Risk segments are based on exploratory business rules and are not outputs of a trained or validated credit-scoring model.
- The analysis identifies patterns in the available dataset and should not be treated as a production credit approval or lending decision system.

## Author

**Tanusri Bokka**

Aspiring Data Analyst | Python | SQL | Excel | Power BI

[GitHub](https://github.com/tanus ribokka2004-code)  
