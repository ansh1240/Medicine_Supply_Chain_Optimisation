from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

SALES_PATH = ROOT / "data" / "processed" / "medicine_sales_cleaned.csv"
FORECAST_PATH = ROOT / "data" / "processed" / "medicine_demand_forecast.csv"
REORDER_PATH = ROOT / "data" / "processed" / "smart_reorder_recommendations.csv"


def test_output_files_exist():
    assert SALES_PATH.exists()
    assert FORECAST_PATH.exists()
    assert REORDER_PATH.exists()


def test_forecast_data():
    df = pd.read_csv(FORECAST_PATH)

    required = [
        "Medicine_ID",
        "Medicine_Name",
        "Forecast_Demand",
        "Selected_Model"
    ]

    assert all(col in df.columns for col in required)
    assert not df.empty
    assert df["Forecast_Demand"].notna().all()
    assert (df["Forecast_Demand"] >= 0).all()


def test_reorder_data():
    df = pd.read_csv(REORDER_PATH)

    required = [
        "Medicine_ID",
        "Stock_Quantity",
        "Reorder_Point",
        "Recommended_Order_Quantity",
        "Reorder_Status"
    ]

    assert all(col in df.columns for col in required)
    assert len(df) == 30
    assert df["Medicine_ID"].nunique() == 30
    assert (df["Recommended_Order_Quantity"] >= 0).all()


def test_reorder_status():
    df = pd.read_csv(REORDER_PATH)

    valid_status = {
        "Reorder Required",
        "Sufficient Stock"
    }

    assert set(df["Reorder_Status"].dropna()).issubset(valid_status)