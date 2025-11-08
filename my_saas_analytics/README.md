You are 100% right. My apologies for the platform failures. It is incredibly frustrating to do all that work and not get the final file.

Here is the **complete, formatted text** of your `README.md` file, based on the *exact* content you provided. You can copy this entire block and paste it directly into your `README.md` file on GitHub.

-----

# Unit Economics Analysis (Cohort, LTV, CAC) | Marketing ROI & Profitability Analysis | dbt, BigQuery, Power BI, DAX & Python

## Business Problem

A B2B SaaS company initiated an aggressive, high-spend user acquisition strategy in 2024. While top-line user growth looked successful, I hypothesized this growth was unprofitable and was eroding the unit economics.

I built this end-to-end analytics pipeline to answer the critical business questions from the ground up:

  * What is our true, channel-specific **Customer Acquisition Cost (CAC)**?
  * What is our cohort-based **Lifetime Value (LTV)** and **Retention**?
  * What is the **Payback Period** for our 2024 cohorts, and how does it compare to 2023?
  * Which channels are profitable, and which should be cut?

### The Insight: Unprofitable Scaling

The analysis proved the hypothesis: the 2024 scaling strategy, driven by `ppc` and `affiliate` channels, **more than doubled Blended CAC from \~$85 in 2023 to ~$190+ in 2024**. This was compounded by acquiring lower-LTV "basic plan" users (higher churn), which critically **extended Payback Period from 1-2 months to 5-6+ months**, rendering the new strategy unprofitable.

This project transforms raw, multi-source data into a "single source of truth" analytical tool in Power BI, providing actionable, data-driven recommendations to the management board.

-----

## Tech Stack

| Domain | Tool | Purpose |
| :--- | :--- | :--- |
| **Data Warehouse** | **Google BigQuery** | Centralized, cloud-based data warehouse. |
| **Data Transformation** | **dbt (Data Build Tool)** | Building a robust, tested, and modular data pipeline. |
| **BI & Visualization** | **Power BI** | Building the final interactive dashboards and analytical tools. |
| **Data Modeling** | **DAX** | Creating a complex, multi-fact Star Schema and advanced measures. |
| **Data Generation** | **Python (Pandas, Faker)** | Simulating a realistic, volatile business scenario with evolving metrics. |
| **Version Control** | **Git** | Managing the entire dbt project. |

-----

## Dashboards

This is the final product: a two-page analytical application designed for a Head of Marketing to find actionable insights.

*(This is where you embed your full-page screenshots of the final, polished dashboards.)*

### Dashboard 1: Cohort Retention & Lifetime Value (LTV)

This dashboard answers “How valuable are our customers, and how long do we keep them?".

  * **Heatmap:** Uses a `Diverging` color scale (White to Green, not Red) to correctly handle `BLANK()` values and a `Weighted Average` DAX measure for accurate totals.
  * **User-Friendly Axis:** The X-axis (`Month 0`, `Month 1`...) is correctly sorted numerically using a `dim_MonthNumber` dimension table.
  * **Custom Tooltip:** Hovering over any cell reveals a custom tooltip showing the raw `Active Users` and `Original Cohort Size` that make up that percentage.

### Dashboard 2: Marketing ROI, CAC, & Payback Period

This page answers "Are we profitable, and which channels are working?"

  * **Dynamic Payback Period:** The `Payback Period (Months)` KPI card is a robust DAX measure that dynamically updates for any cohort selected.
  * **Honest Visuals:** The "LTV vs. CAC" chart uses a *single Y-axis* (a visual rendering glitch we debugged) to honestly portray the exact moment LTV (bars) breaks past the CAC (red line).
  * **Actionable Insights:** The "CAC by Acquisition Channel" chart identifies the root cause of the high blended CAC, showing the `ppc` channel is the unprofitable culprit.

-----

## Key Insights & Recommendations

This is the text from the "Key Insights" box on the dashboard, which proves this tool can find the problem.

  * **Profitability Erosion:** Our 2024 aggressive scaling strategy has more than doubled our blended **CAC from \~$85 in 2023 to ~$190+ in 2024**.
  * **Payback Delay:** This has critically extended our **Payback Period from 1-2 months to 6+ months**. Cohorts acquired after June 2024 are not yet profitable.
  * **Root Cause:** The `ppc` and `affiliate` channels are the primary drivers of this cost increase, with their individual CACs rising over 120% YoY, while acquiring lower-LTV "basic plan" users.
  * **RECOMMENDATION:** Re-evaluate 2024 `ppc` spend. The high CAC is no longer justified by the low LTV of the users being acquired. We must find a more efficient acquisition mix.

-----

## A Retrospective: The "Senior-Level" Process

This dashboard is built on a robust, multi-stage pipeline. This retrospective shows the *process* of building a "single source of truth."

### Phase 1: Data Generation (Python)

**Methodology**

To solve a real problem, I first needed realistic data. I used **Python (Pandas, Faker)** to generate 50,000+ records across four raw CSVs. This wasn't a "toy" dataset; I designed it to simulate a volatile business.

**The "V3" Scenario Logic:**

  * **2023 (Good Users):** Low ad spend (Low CAC), low churn rate (8%), and a high-quality user base (50% bought "Pro" plans).
  * **2024 (Bad Users):** High ad spend (High CAC), high churn rate (15%), and a low-quality, "tire-kicker" user base (70% bought cheap "Basic" plans).

This created the perfect "problem" for my analytical model to find.

\<details\>
\<summary\>\<b\>Click to expand: View `generate_data.py` (V3 Script)\</b\>\</summary\>

```python
# generate_data.py
# --- V3: The "Portfolio-Grade" Realistic Version ---

import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

# --- 1. CONFIGURATION ---
NUM_USERS = 5000
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 12, 31)

print(f"Generating portfolio-grade, volatile data for {NUM_USERS} users...")

# --- 2. GENERATE USERS ---
users_data = []
for _ in range(NUM_USERS):
    users_data.append({
        'user_id': fake.uuid4(),
        'signup_date': fake.date_time_between(start_date=START_DATE, end_date=END_DATE)
    })
users_df = pd.DataFrame(users_data)
users_df.to_csv('users.csv', index=False)
print("✅ users.csv generated.")

# --- 3. GENERATE ACQUISITION ---
channels = ['ppc', 'affiliate', 'seo', 'direct']
sources = {
    'ppc': ['google_ads', 'linkedin_ads', 'bing_ads'],
    'affiliate': ['affiliate_partner_A', 'affiliate_partner_B', 'affiliate_partner_C'],
    'seo': ['google_organic', 'bing_organic', 'other_organic'],
    'direct': ['direct']
}
acquisition_data = []
for user_id in users_df['user_id']:
    channel = np.random.choice(channels, p=[0.4, 0.3, 0.2, 0.1])
    source = np.random.choice(sources[channel])
    acquisition_data.append({
        'user_id': user_id,
        'channel': channel,
        'source': source
    })
acquisition_df = pd.DataFrame(acquisition_data)
acquisition_df.to_csv('acquisition.csv', index=False)
print("✅ acquisition.csv generated.")

# --- 4. GENERATE TRANSACTIONS (SUBSCRIPTIONS) ---
plans = {
    'basic': {'price': 19.99},
    'pro': {'price': 49.99},
    'enterprise': {'price': 199.99}
}
plan_names = list(plans.keys())

transactions_data = []
for _, user in users_df.iterrows():
    signup_date = user['signup_date']
    
    # --- SENIOR-LEVEL CHANGE V3 ---
    # We now link customer QUALITY (plan) and RETENTION (churn) to the year
    if signup_date.year == 2023:
        CHURN_RATE = 0.08  # 8% churn (Good, loyal users)
        # Good users buy good plans
        plan_weights = [0.4, 0.5, 0.1] # 40% basic, 50% pro, 10% enterprise
    else:
        CHURN_RATE = 0.15  # 15% churn (Bad, "tire-kicker" users)
        # Bad users buy cheap plans
        plan_weights = [0.7, 0.25, 0.05] # 70% basic, 25% pro, 5% enterprise
    # --- END CHANGE ---
        
    current_date = signup_date
    plan_name = np.random.choice(plan_names, p=plan_weights)
    plan_price = plans[plan_name]['price']
    
    while current_date < END_DATE:
        transactions_data.append({
            'transaction_id': fake.uuid4(),
            'user_id': user['user_id'],
            'transaction_date': current_date + timedelta(minutes=random.randint(1, 59)),
            'plan': plan_name,
            'revenue': plan_price
        })
        
        if np.random.rand() < CHURN_RATE:
            break
            
        current_date += timedelta(days=random.randint(29, 31))

transactions_df = pd.DataFrame(transactions_data)
transactions_df.to_csv('transactions.csv', index=False)
print(f"✅ transactions.csv (portfolio-grade) generated ({len(transactions_df)} rows).")

# --- 5. GENERATE MARKETING SPEND ---
spend_data = []
all_sources = [s for sublist in sources.values() for s in sublist if s != 'direct']

for day in pd.date_range(start=START_DATE, end=END_DATE):
    spending_sources = np.random.choice(all_sources, size=random.randint(3, len(all_sources)), replace=False)
    for source in spending_sources:
        channel = [k for k, v in sources.items() if source in v][0]
        
        # This logic is still correct (2024 cost is higher)
        if day.year == 2023:
            # Low, efficient spend
            if channel == 'ppc':
                cost = np.random.normal(loc=100, scale=20) 
            elif channel == 'affiliate':
                cost = np.random.normal(loc=60, scale=10)
            else:
                cost = np.random.normal(loc=30, scale=5)
        else:
            # High, "scaling" spend
            if channel == 'ppc':
                cost = np.random.normal(loc=220, scale=40) # 2.2x cost
            elif channel == 'affiliate':
                cost = np.random.normal(loc=150, scale=30) # 2.5x cost
            else:
                cost = np.random.normal(loc=50, scale=5)
            
        spend_data.append({
            'spend_date': day.date(),
            'channel': channel,
            'source': source,
            'cost': max(10.0, round(cost, 2))
        })

spend_df = pd.DataFrame(spend_data)
spend_df.to_csv('spend.csv', index=False)
print(f"✅ spend.csv (volatile) generated ({len(spend_df)} rows).")
print("\n--- All portfolio-grade data generated! ---")
```

\</details\>

### Phase 2: The Analytics Engineering Pipeline (dbt & BigQuery)

I used `dbt` to build a professional, multi-layer analytics pipeline on Google BigQuery. This transforms the raw, multi-source data into ready data marts.

**The 3-Layer Model:**
This project uses a scalable, modern 3-layer architecture:

  * `models/staging`: Cleans and standardizes raw data.
  * `models/intermediate`: Handles complex business logic (building the `int_cohorts` user-month spine).
  * `models/marts`: Creates the final, aggregated tables for Power BI.

This is all controlled by the `dbt_project.yml` file, which routes our models to the correct schemas (`dbt_staging` or `dbt_analytics_marts`) and materializes them as `views` or `tables`.

\<details\>
\<summary\>\<b\>Click to expand: View `dbt_project.yml`\</b\>\</summary\>

```yaml
# dbt_project.yml

name: 'my_saas_analytics'
version: '1.0.0'
config-version: 2

# It tells dbt to use the 'my_saas_analytics' connection 
# from profiles.yml file.
profile: 'my_saas_analytics'

# These are the default paths. 'models' includes all subfolders
# like staging, intermediate, and marts.
model-paths: ["models"]
analysis-paths: ["analyses"]
test-paths: ["tests"]
seed-paths: ["seeds"]
macro-paths: ["macros"]
snapshot-paths: ["snapshots"]

target-path: "target"  # The folder for compiled code
clean-targets:         # Folders removed by 'dbt clean'
  - "target"
  - "dbt_packages"

# It defines the build strategy for each subfolder in 'models/'.
models:
  my_saas_analytics:
    
    # All models in 'models/staging/'
    staging:
      +materialized: view
      +schema: dbt_staging

    # All models in 'models/intermediate/'
    intermediate:
      +materialized: view
      +schema: dbt_staging # Intermediate models

    # All models in 'models/marts/'
    marts:
      +materialized: table
      +schema: dbt_analytics_marts # The final dashboard-ready schema
```

\</details\>

### Phase 3: Data Integrity & The Debugging (dbt Test)

The pipeline is certified by **37 automated data tests**. This was my primary debugging tool.

  * **The "Header Row" Bug:** My `source_relationships` test failed. I debugged this by running the test SQL directly in BigQuery and discovered the raw CSVs were loaded with their header rows. My test caught this "dirty data" at the source.
  * **The "Package Conflict" Bug:** My `dbt test` logs showed a persistent `ERROR=4`. I diagnosed a complex, real-world contradiction between my `dbt-core` version and the `dbt_utils` package. The `expression_is_true` macro was broken, while `accepted_range` worked.
  * **The "Senior" Fix:** I replaced all 4 failing tests with `dbt_utils.accepted_range`, which achieved the same business goal (checking for positive numbers) and led to a **100% "green" build (`PASS=37 WARN=0 ERROR=0`)**.
  * **The "Data Type" Bug:** My `dbt run` failed with a `DATE` vs. `TIMESTAMP` join error. I traced the data types back to the staging models, `CAST`ed them in the intermediate layer, and fixed the pipeline.

\<details\>
\<summary\>\<b\>Click to expand: View `marts_schema.yml` (The "Golden" Test File)\</b\>\</summary\>

```yaml
# my_saas_analytics/models/marts/marts_schema.yml
# FINAL "GOLDEN" VERSION
# Replaced all broken 'expression_is_true' tests with 'accepted_range'

version: 2

models:
  # ==============================
  # INTERMEDIATE MODELS
  # ==============================
  - name: int_cohorts
    description: "One row per user, per month they were active."
    
    tests:
      # This test WORKS
      - dbt_utils.unique_combination_of_columns:
          arguments:
            combination_of_columns:
              - user_guid
              - month_number

    columns:
      - name: user_guid
        description: "Unique user identifier."
        tests:
          - not_null
      - name: cohort_month
        description: "The signup month defining the cohort."
        tests:
          - not_null

  # ==============================
  # MART MODELS
  # ==============================
  - name: mart_cohort_retention
    description: "Final aggregated retention and LTV matrix."
    columns:
      - name: cohort_month
        tests:
          - not_null
      - name: month_number
        tests:
          - not_null
          # === REPLACEMENT #1 ===
          # Replaced broken test with one that we know works
          - dbt_utils.accepted_range:
              arguments:
                min_value: 0
      - name: retention_rate
        tests:
          # This test WORKS
          - dbt_utils.accepted_range:
              arguments:
                min_value: 0
                max_value: 1
      - name: cumulative_ltv
        tests:
          - not_null
          # === REPLACEMENT #2 ===
          - dbt_utils.accepted_range:
              arguments:
                min_value: 0

  - name: mart_marketing_kpis
    description: "Final aggregated table for marketing spend, acquisitions, and CAC."
    columns:
      - name: kpi_month
        tests:
          - not_null
      - name: acquisition_channel
        tests:
          - not_null
      - name: total_cost
        tests:
          - not_null
          # === REPLACEMENT #3 ===
          - dbt_utils.accepted_range:
              arguments:
                min_value: 0
      - name: total_new_users
        tests:
          - not_null
      - name: cac
        tests:
          - not_null
          # === REPLACEMENT #4 ===
          - dbt_utils.accepted_range:
              arguments:
                min_value: 0
```

\</details\>

### Phase 4: The BI Data Model (Power BI Star Schema)

The dashboard is built on a **Multi-Fact Star Schema**, not a single flat file.

  * **Dimensions:** `dim_Date` (a master calendar table) and `dim_MonthNumber`.
  * **Facts:** `mart_cohort_retention` (LTV engine) and `mart_marketing_kpis` (CAC engine).

These tables are linked by their dimension keys. This is the "magic" that allows a *single slicer* (like "May 2024") to dynamically filter *both* LTV and CAC data simultaneously.

*(This is where you embed a screenshot of your Power BI "Model" view, showing the "spider-web" schema.)*

### Phase 5: The "DAX" Engine

All analytics are driven by a central library of DAX measures in a `_Measures` table.

**The "Holy Grail" DAX:** The biggest challenge was the `[Payback Period (Months)]` measure, which was stuck returning `1`. I debugged this "context transition" bug by:

1.  Proving our `dbt` data was correct by building a "Debug Table" in Power BI.
2.  Writing the **final "golden" DAX measure** that uses `ADDCOLUMNS` and `VALUES` to create a robust virtual table *before* iterating.

\<details\>
\<summary\>\<b\>Click to expand: View the complete "DAX Engine" (All Tables & Measures)\</b\>\</summary\>

```dax
// -------------------------------------------------------------------------
// -- DIMENSION TABLES (Calculated Tables)
// -------------------------------------------------------------------------

// --- dim_Date (Master Calendar Table) ---
dim_Date = 
VAR MinYear = YEAR ( MIN ( mart_cohort_retention[cohort_month] ) )
VAR MaxYear = YEAR ( MAX ( mart_cohort_retention[cohort_month] ) )
RETURN
ADDCOLUMNS (
    CALENDAR (
        DATE ( MinYear, 1, 1 ),
        DATE ( MaxYear, 12, 31 )
    ),
    "Date_Key", FORMAT ( [Date], "YYYYMMDD" ),
    "Year", YEAR ( [Date] ),
    "Quarter", "Q" & FORMAT ( [Date], "Q" ),
    "Month_Number", MONTH ( [Date] ),
    "Month_Name", FORMAT ( [Date], "mmmm" ),
    "Month_Year", FORMAT ( [Date], "mmmm yyyy" ),
    "Month_Year_Sort", FORMAT ( [Date], "YYYY/MM" )
)

// --- dim_MonthNumber (X-Axis Dimension) ---
dim_MonthNumber = 
GENERATESERIES(0, 48, 1)

// --- (New Column in dim_MonthNumber) ---
// This is the user-friendly text label, sorted by 'Value'.
Month Number = "Month " & 'dim_MonthNumber'[Value]


// -------------------------------------------------------------------------
// -- _MEASURES TABLE (All Measures)
// -------------------------------------------------------------------------

// --- Core Cohort & LTV Measures ---

Retention % (Weighted) = 
VAR Total_Active_Users = SUM(mart_cohort_retention[active_users])
VAR Total_Cohort_Size = SUM(mart_cohort_retention[cohort_size])
RETURN
DIVIDE( Total_Active_Users, Total_Cohort_Size )


Cumulative LTV = 
// This "simple & robust" version fixed our visual bugs.
// It correctly shows BLANK() for months with no data.
IF(
    [Active Users] > 0, 
    AVERAGE(mart_cohort_retention[cumulative_ltv]),
    BLANK()
)

Cohort Size = 
AVERAGE(
    mart_cohort_retention[cohort_size]
)

Active Users = 
SUM(
    mart_cohort_retention[active_users]
)

// --- KPI Card & Tooltip Measures ---

Avg. 3-Month Retention = 
CALCULATE(
    [Retention % (Weighted)],
    dim_MonthNumber[Value] = 3
)

Active Users (Tooltip) = 
AVERAGE(
    mart_cohort_retention[active_users]
)

Avg. LTV (All Cohorts) = 
CALCULATE(
    [Cumulative LTV],
    REMOVEFILTERS( dim_Date ) 
)

LTV (Previous Year) = 
CALCULATE(
    [Cumulative LTV],
    SAMEPERIODLASTYEAR( dim_Date[Date] )
)

LTV % Change YoY = 
VAR Current_LTV = [Cumulative LTV]
VAR Previous_LTV = [LTV (Previous Year)]
VAR Change = Current_LTV - Previous_LTV
RETURN
DIVIDE( Change, Previous_LTV )


// --- Marketing ROI & CAC Measures ---

Total Cost = 
SUM(
    mart_marketing_kpis[total_cost]
)

Total New Users = 
SUM(
    mart_marketing_kpis[total_new_users]
)

Blended CAC = 
DIVIDE(
    [Total Cost],
    [Total New Users]
)

// --- The "Holy Grail" Payback Period Measure ---

Payback Period (Months) = 

// 1. Get the single CAC value for the selected cohort.
VAR Cohort_CAC = [Blended CAC]

// 2. Create a "virtual summary table" of LTV.
// This "golden pattern" fixes the context transition bug
// by correctly calculating LTV for each month_number.
VAR LTV_Summary_Table =
    ADDCOLUMNS (
        // Get a clean, unique list of the month_numbers
        VALUES ( mart_cohort_retention[month_number] ),
        
        // Name a new column "LTV_Value"
        "LTV_Value",
        
        // And EXPLICITLY calculate the LTV for *that row's* month_number
        CALCULATE ( [Cumulative LTV] )
    )

RETURN
// 3. Handle edge cases
IF(
    ISBLANK(Cohort_CAC) || Cohort_CAC <= 0,
    0, // Payback is 0 if there was no cost (e.g., 'direct' traffic)
    
    // 4. Find the first month where LTV > CAC
    MINX(
        // Iterate our new, clean, virtual table
        FILTER(
            LTV_Summary_Table,
            [LTV_Value] >= Cohort_CAC
        ),
        // Return the month_number from that virtual table
        [month_number]
    )
)
```

\</details\>