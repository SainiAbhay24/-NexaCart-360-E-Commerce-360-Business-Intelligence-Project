# 🛒 NexaCart 360 | E-Commerce 360° Business Intelligence

<p align="center">
  <strong>Turning E-Commerce Data into Actionable Business Insights</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-Pandas-blue?logo=python" />
  <img src="https://img.shields.io/badge/Database-PostgreSQL-316192?logo=postgresql" />
  <img src="https://img.shields.io/badge/Query%20Language-SQL-orange" />
  <img src="https://img.shields.io/badge/BI-Power%20BI-yellow?logo=powerbi" />
  <img src="https://img.shields.io/badge/Analytics-DAX-purple" />
</p>

---

## 📌 Project Overview

**NexaCart 360** is an end-to-end E-Commerce Business Intelligence project focused on analyzing business performance across revenue, products, sellers, customers, payment methods, customer reviews, and delivery operations.

The project transforms raw marketplace data into structured analytical datasets and interactive Power BI dashboards, enabling data-driven decision-making through meaningful business insights.

Using a Brazilian e-commerce marketplace dataset, this project analyzes **99,441 orders** and **112,650 order items** to uncover trends, evaluate business performance, and identify operational opportunities.

## 🎯 Business Objectives

- Analyze overall sales performance and revenue trends.
- Identify top-performing products and product categories.
- Evaluate seller performance and revenue contribution.
- Understand customer purchasing behavior and payment preferences.
- Measure delivery performance and customer satisfaction.
- Investigate the relationship between delivery delays and customer reviews.

## 📊 Key Business Highlights

| Business Metric | Result |
| :--- | :---: |
| **Total Orders** | 99,441 |
| **Order Items** | 112,650 |
| **Products** | 32,951 |
| **Customers** | 99,441 |
| **Sellers** | 3,095 |
| **Product Revenue** | R$13.59M |
| **Delivered Orders** | 96,478 |
| **Delivery Rate** | 97.02% |

> **Metric Definitions:** Product revenue represents the sum of order-item prices, excluding freight. Delivery rate is based on the KPI calculation used in the Power BI report.

## 💡 Key Business Insights

### 1. Revenue & Payment Analysis
- Generated approximately **R$13.59 million** in product revenue.
- Credit cards contributed **78.34% of total payment value**.
- Monthly and yearly revenue analysis revealed business performance trends over time.

### 2. Delivery & Customer Satisfaction
- Recorded a **97.02% delivery rate** based on the Power BI report's KPI calculation.
- Late-delivered orders had noticeably lower average review scores than on-time orders.
- Analyzed delivery performance across Brazilian states to identify geographical differences.

### 3. Product & Seller Performance
- **Health & Beauty** and **Watches & Gifts** were among the leading product categories by revenue.
- Evaluated seller performance using revenue and order-item metrics.
- Identified a concentration of seller revenue in **São Paulo (SP)**.

## ⚙️ Data Architecture & Workflow

The project follows a structured end-to-end analytics workflow:

```text
Raw E-Commerce Data
        ↓
Python Data Inspection & Cleaning
        ↓
PostgreSQL Staging Tables
        ↓
SQL Business Analysis
        ↓
Power BI Data Modeling & DAX
        ↓
Interactive Business Dashboards
```

### 1. Data Processing — Python & Pandas
- Inspected raw datasets and assessed data quality.
- Cleaned and transformed datasets using Pandas.
- Handled date conversions and duplicate records.
- Exported processed datasets for database loading.

### 2. Database Management — PostgreSQL
- Created a structured staging schema.
- Loaded cleaned datasets into relational tables.
- Organized data for efficient analytical querying.

### 3. Business Analysis — SQL
- Revenue and order performance analysis.
- Monthly and yearly sales trends.
- Product category and seller performance.
- Payment method analysis.
- Delivery performance and customer review analysis.

### 4. Business Intelligence — Power BI
- Developed DAX measures and business KPIs.
- Designed three interactive dashboard pages.
- Added filters and slicers for business exploration.
- Used Figma to support dashboard design and visual presentation.

## 📈 Power BI Dashboard

The project features three interactive dashboard pages designed to provide a comprehensive view of e-commerce business performance.

### 1. Executive Overview
Provides a high-level view of business performance through KPIs, revenue trends, payment distribution, and geographical analysis.

### 2. Products & Sellers
Explores product category revenue, top-performing products, seller performance, and seller-level comparisons.

### 3. Customer & Delivery
Analyzes customer review distribution, satisfaction patterns, delivery performance, and state-level delivery comparisons.

### Dashboard Preview

*Add the actual screenshots of your three Power BI dashboard pages below.*

| Executive Overview | Products & Sellers | Customer & Delivery |
| :---: | :---: | :---: |
| Add Screenshot 1 | Add Screenshot 2 | Add Screenshot 3 |

## 🛠️ Technology Stack

| Technology | Purpose |
| :--- | :--- |
| **Python** | Data processing and transformation |
| **Pandas & NumPy** | Data cleaning and manipulation |
| **PostgreSQL** | Relational database management |
| **SQL** | Business analysis and data querying |
| **SQLAlchemy & Psycopg2** | Database connectivity |
| **Power BI** | Interactive dashboard development |
| **DAX** | Measures and KPI calculations |
| **Figma** | Dashboard design support |

## 📂 Project Structure

```text
NexaCart-360/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── clean_data.py
│   ├── inspect_data.py
│   ├── load_data.py
│   └── test_connection.py
│
├── sql/
│   ├── 01_create_database.sql
│   └── 03_sales_analysis.sql
│
├── Power Bi/
│   └── NexaCart360.pbix
│
├── design/
│   ├── bg_customer_delivery.png
│   ├── bg_executive_overview.png
│   └── bg_products_sellers.png
│
├── requirements.txt
└── .gitignore
```

## 🚀 Getting Started

### Prerequisites
- Python 3.x
- PostgreSQL
- pgAdmin
- Power BI Desktop

### 1. Clone the Repository

```bash
git clone https://github.com/SainiAbhay24/-NexaCart-360-E-Commerce-360-Business-Intelligence-Project.git
```

### 2. Navigate to the Project Folder

```powershell
cd ".\ -NexaCart-360-E-Commerce-360-Business-Intelligence-Project"
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure PostgreSQL

- Create a PostgreSQL database for the project.
- Configure your local database credentials.
- Store credentials in a local `.env` file.
- Never upload passwords or sensitive credentials to GitHub.

### 6. Run the Python Workflow

Run the scripts from the project root:

```bash
python src/inspect_data.py
python src/clean_data.py
python src/test_connection.py
python src/load_data.py
```

### 7. Execute SQL Analysis

Open the SQL scripts in pgAdmin and execute them against your configured PostgreSQL database.

### 8. Open the Power BI Dashboard

Open `Power Bi/NexaCart360.pbix` in Power BI Desktop. Configure the data source if required and refresh the report.

## 📚 Key Learning Outcomes

- Applied an end-to-end data analytics workflow to a real-world-style marketplace dataset.
- Developed practical data cleaning and transformation skills using Python and Pandas.
- Worked with relational databases and PostgreSQL.
- Used SQL to investigate business performance and uncover insights.
- Created interactive dashboards and DAX measures in Power BI.
- Translated analytical findings into meaningful business insights.

## 👨‍💻 About the Project

**NexaCart 360** was developed as a portfolio project to demonstrate practical capabilities in data processing, SQL-based business analysis, database management, and business intelligence reporting.

**Author:** Abhay Saini

**Role Focus:** Aspiring Data Analyst

**Core Technologies:** Python | Pandas | SQL | PostgreSQL | Power BI | DAX

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback.
