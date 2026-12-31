# 💊 Medicine Supply Chain Optimisation & Predictive Inventory Analytics

An end-to-end Data Analytics project focused on improving medicine inventory management through demand forecasting, stock monitoring, and intelligent reorder recommendations.

## 📌 Project Overview

Medicine inventory management requires balancing product availability with efficient stock levels. Poor demand planning can lead to medicine shortages, excess inventory, and inefficient purchasing decisions.

This project uses Python, MySQL, and Power BI to analyse medicine sales, understand demand patterns, forecast future medicine demand, and generate smart reorder recommendations.

## 🎯 Project Objectives

- Analyse historical medicine sales and inventory data.
- Identify medicine demand and sales trends.
- Forecast medicine demand for the next 30 days.
- Identify medicines that require restocking.
- Calculate recommended order quantities.
- Present actionable insights through an interactive Power BI dashboard.

## ⭐ Key Features

### 1. Medicine Demand Forecasting
- Analyses historical monthly medicine demand.
- Compares a historical-average baseline with linear regression.
- Selects a suitable forecasting method based on evaluation results.
- Generates approximately 30-day demand predictions.
- Uses a historical-average fallback for medicines without sufficient forecasting coverage.

### 2. Smart Reorder Recommendations
- Calculates average daily demand.
- Estimates safety stock.
- Calculates reorder points.
- Determines target stock levels.
- Identifies medicines requiring reorder.
- Calculates recommended order quantities.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analytics |
| Pandas & NumPy | Data cleaning and calculations |
| Matplotlib & Seaborn | Data visualisation |
| Jupyter Notebook | Analysis and model development |
| MySQL | Database management and SQL analysis |
| Power BI | Interactive dashboards |
| Docker | Containerisation |
| Pytest | Automated testing |
| Git & GitHub | Version control |

## 🔄 Project Workflow

1. Dataset collection
2. Data cleaning and preprocessing
3. MySQL database creation and data import
4. Exploratory Data Analysis
5. Medicine demand forecasting
6. Smart reorder recommendations
7. Power BI dashboard development
8. Docker configuration
9. Automated testing and documentation

## 🧠 Forecasting Methodology

The forecasting workflow compares:

- Historical Average Baseline
- NumPy-based Linear Regression

The available monthly history covers January 2025 to October 2026.

The first 18 months are used for training and the final 4 months for testing.

The evaluation compares Mean Absolute Error (MAE). The selected model is used for the medicines with sufficient forecasting coverage.

The current dataset has limited forecasting coverage, so historical-average fallback is used for the remaining medicines in reorder calculations.

## 📦 Smart Reorder Methodology

The reorder recommendation logic uses the following assumptions:

- Lead time: 7 days
- Safety buffer: 7 days
- Target stock coverage: 30 days

### Main calculations

**Daily Forecast Demand**

Forecast Demand / 30

**Safety Stock**

Daily Forecast Demand × 7

**Reorder Point**

Daily Forecast Demand × (7 + 7)

**Target Stock**

Daily Forecast Demand × 30

**Recommended Order Quantity**

Maximum of zero and (Target Stock − Current Stock), rounded up.

A medicine is marked as requiring reorder when its recorded stock is less than or equal to its reorder point.

## 📊 Power BI Dashboard

The project contains three interactive dashboard pages.

### Page 1 — Executive Overview
- Total Revenue
- Total Quantity Sold
- Total Medicines
- Average Selling Price
- Monthly Revenue Trend
- Top 10 Medicines by Revenue
- Category-wise Revenue
- Medicine Performance Summary

### Page 2 — Demand Forecasting
- Total Forecast Demand
- Forecasted Medicines
- Average Forecast Demand
- 30-Day Medicine Demand Forecast
- Forecast Model Distribution
- Medicine-wise Forecast Details

### Page 3 — Inventory & Reorder Analysis
- Total Stock Available
- Medicines Requiring Reorder
- Total Recommended Order
- Average Reorder Point
- Stock Level vs Reorder Point
- Medicine Reorder Status
- Recommended Order Quantity by Medicine
- Detailed Reorder Recommendations

## 🗂️ Project Structure

```text
Medicine-Supply-Chain-Optimisation/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_mysql_import.ipynb
│   ├── 03_eda_analysis.ipynb
│   ├── 04_demand_forecasting.ipynb
│   └── 05_smart_reorder_recommendations.ipynb
│
├── sql/
│   ├── schema.sql
│   └── analysis_queries.sql
│
├── src/
├── powerbi/
├── docker/
├── reports/
├── tests/
│
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── requirements-docker.txt
├── .env.example
└── README.md
```

## 🧪 Automated Testing

Automated tests are implemented using Pytest.

Run the tests:

```bash
python -m pytest tests/ -v
```

**Latest recorded test result:** 4 tests passed.

The tests validate:
- Output file availability
- Forecast data structure and values
- Reorder data structure and values
- Reorder status validity

## 🐳 Docker

Docker is used to configure the application and MySQL database environment.

Start the services:

```bash
docker compose up -d --build
```

Check container status:

```bash
docker compose ps -a
```

Stop the services:

```bash
docker compose down
```

Refer to the Docker configuration files for the actual application and database setup.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Medicine-Supply-Chain-Optimisation
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment on Windows

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create your local `.env` file using `.env.example` and enter your own database credentials.

Never upload the real `.env` file to GitHub.

## ⚠️ Project Limitations

- Forecasting history is limited to 22 monthly periods.
- Only four medicines have sufficient monthly coverage for the evaluated forecasting models.
- Historical-average fallback is used for other medicines.
- The 30-day forecast is an approximate total-demand estimate, not a daily forecast.
- Latest recorded stock is used as a proxy, not live inventory.
- Supplier lead time and safety buffer are assumptions rather than verified supplier-specific values.
- The forecasting and reorder workflow is a portfolio project and has not been validated for real pharmacy operations.

## 🚀 Future Improvements

- Improve forecasting using longer historical datasets.
- Incorporate actual supplier lead times.
- Connect to live inventory data.
- Add automated inventory alerts.
- Evaluate additional forecasting models with more historical data.

## 👨‍💻 Author

**Ansh Gupta**

Aspiring Data Analyst | Python | SQL | Power BI | Data Analytics

## 📄 License

This project is intended for educational and portfolio demonstration purposes.