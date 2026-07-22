## 📊 Sales ETL Pipeline

A Python-based ETL (Extract, Transform, Load) pipeline that automates the process of generating, cleaning, transforming, loading, and analyzing sales data. This project demonstrates fundamental data engineering and analytics concepts using Python, Pandas, SQLite, and SQL.

## 📌 Project Overview

Organizations rely on ETL pipelines to prepare raw data for reporting and analytics. This project simulates a real-world sales data pipeline by generating synthetic sales records, cleaning and transforming the data, loading it into a SQLite database, and performing SQL-based business analysis.

## 🎯 Project Objectives

- Generate realistic sales data for analysis.
- Clean and transform raw sales data.
- Load processed data into a SQLite database.
- Perform SQL queries to extract business insights.
- Build a reusable ETL workflow for analytical reporting.

## 🛠️ Technologies Used

- Python
- Pandas
- SQLite
- SQL
- Faker



## ⚙️ ETL Workflow

### 1️⃣ Extract

- Generate 10,000 synthetic sales records using Faker.
- Store the generated data in `raw_sales.csv`.

### 2️⃣ Transform

- Remove duplicate records.
- Handle missing values.
- Convert `order_date` to datetime format.
- Create a new `total_sales` column using:

total_sales = quantity × unit_price

### 3️⃣ Load

- Connect to a SQLite database.
- Create the `sales` table.
- Load the cleaned dataset into the database for querying.

### 4️⃣ Analyze

Run SQL queries to generate business insights such as:

- Total revenue by region
- Total orders by region

---

## 📈 Sample SQL Analysis

```sql
SELECT
    region,
    SUM(total_sales) AS total_revenue,
    COUNT(order_id) AS total_orders
FROM sales
GROUP BY region
ORDER BY total_revenue DESC;

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/Sales-ETL-Pipeline.git
cd Sales-ETL-Pipeline
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Generate sales data

```bash
python scripts/generate_sales_data.py
```

### 4. Run the ETL pipeline

```bash
python scripts/etl_pipeline.py
```

### 5. Load data into SQLite

```bash
python scripts/load_to_sqlite.py
```

### 6. Execute SQL analysis

```bash
python scripts/sales_analysis.py
```

---

## 📊 Key Features

- Automated synthetic sales data generation
- Data cleaning and preprocessing
- Feature engineering
- SQLite database integration
- SQL-based business reporting
- Modular ETL workflow

---

## 📌 Future Enhancements

- Load data into SQL Server or PostgreSQL
- Automate the pipeline using Apache Airflow
- Build an interactive Power BI dashboard
- Add data validation and logging
- Schedule automated ETL jobs

---

## 👤 Author

**Anjeetha Suresh**
