import argparse
import os
import sys
from pathlib import Path

from IPython.core.interactiveshell import InteractiveShell


sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")

PROJECT_ROOT = Path(__file__).resolve().parent
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"
WINDOWS_PROJECT_ROOT = (
    "C:\\Users\\gupta\\OneDrive\\Desktop\\Medicine Supply Chain Optimisation"
)
WINDOWS_PROJECT_ROOT_FORWARD = (
    "C:/Users/gupta/OneDrive/Desktop/Medicine Supply Chain Optimisation"
)
WINDOWS_PROJECT_ROOT_ESCAPED = (
    "C:\\\\Users\\\\gupta\\\\OneDrive\\\\Desktop\\\\"
    "Medicine Supply Chain Optimisation"
)

NOTEBOOK_CELL_ORDER = {
    "01_data_cleaning.ipynb": [10, 6, 7, 8, 4, 5, 1, 0, 2, 3],
    "03_eda_analysis.ipynb": [13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
    "04_demand_forecasting.ipynb": list(range(28, -1, -1)),
    "05_smart_reorder_recommendations.ipynb": list(range(17, -1, -1)),
}


def adapt_source(source: str) -> str:
    project_root = PROJECT_ROOT.as_posix()
    source = source.replace(WINDOWS_PROJECT_ROOT, project_root)
    source = source.replace(WINDOWS_PROJECT_ROOT_FORWARD, project_root)
    source = source.replace(WINDOWS_PROJECT_ROOT_ESCAPED, project_root)
    path_segments = [
        "data",
        "reports",
        "processed",
        "figures",
        "medicine",
        "final",
        "forecasting",
        "complete",
        "missing",
        "monthly",
        "smart",
        "daily",
        "demand",
        "medicine_sales",
    ]
    for segment in path_segments:
        source = source.replace(f"\\\\{segment}", f"/{segment}")
        source = source.replace(f"\\{segment}", f"/{segment}")
    return source


def run_notebook(notebook_name: str, shell: InteractiveShell) -> None:
    import json

    notebook_path = NOTEBOOKS_DIR / notebook_name
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    code_cells = {
        index: cell
        for index, cell in enumerate(notebook["cells"])
        if cell["cell_type"] == "code"
    }

    print(f"\n=== Running {notebook_name} ===")
    for index in NOTEBOOK_CELL_ORDER[notebook_name]:
        source = "".join(code_cells[index]["source"])
        source = adapt_source(source)
        result = shell.run_cell(source, store_history=False)
        if not result.success:
            if result.error_before_exec:
                print(result.error_before_exec)
            if result.error_in_exec:
                print(result.error_in_exec)
            raise RuntimeError(
                f"{notebook_name} code cell {index} failed"
            )


def run_mysql_import(shell: InteractiveShell) -> None:
    import json

    notebook_path = NOTEBOOKS_DIR / "02_mysql_import.ipynb"
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    code_cells = [
        cell for cell in notebook["cells"] if cell["cell_type"] == "code"
    ]

    print("\n=== Running 02_mysql_import.ipynb ===")
    setup = (
        "import os\n"
        "import pandas as pd\n"
        "from sqlalchemy import create_engine\n"
        "from sqlalchemy.engine import URL\n"
        "mysql_user = 'root'\n"
        "mysql_password = os.getenv('MYSQL_ROOT_PASSWORD', '')\n"
    )
    setup_result = shell.run_cell(setup, store_history=False)
    if not setup_result.success:
        raise RuntimeError("MySQL import setup failed")

    for index, cell in enumerate(code_cells):
        source = "".join(cell["source"])
        source = adapt_source(source)
        source = source.replace(
            'host="localhost"',
            'host=os.getenv("MYSQL_HOST", "db")',
        )
        source = source.replace(
            "port=3307",
            'port=int(os.getenv("MYSQL_PORT", "3306"))',
        )
        result = shell.run_cell(source, store_history=False)
        if not result.success:
            raise RuntimeError(
                f"02_mysql_import.ipynb code cell {index} failed"
            )


def mysql_table_has_rows() -> bool:
    from sqlalchemy import create_engine, text
    from sqlalchemy.engine import URL

    host = os.getenv("MYSQL_HOST", "db")
    port = int(os.getenv("MYSQL_PORT", "3306"))
    password = os.getenv("MYSQL_ROOT_PASSWORD", "")
    database = os.getenv("MYSQL_DATABASE", "medicine_supply_chain")
    url = URL.create(
        drivername="mysql+pymysql",
        username="root",
        password=password,
        host=host,
        port=port,
        database=database,
    )
    engine = create_engine(url)
    with engine.connect() as connection:
        table_exists = connection.execute(
            text(
                "SELECT COUNT(*) FROM information_schema.tables "
                "WHERE table_schema = :database "
                "AND table_name = 'pharmacy_sales'"
            ),
            {"database": database},
        ).scalar()
        if not table_exists:
            return False
        return bool(
            connection.execute(
                text("SELECT COUNT(*) FROM pharmacy_sales")
            ).scalar()
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run the medicine supply chain project workflow."
    )
    parser.add_argument(
        "--mysql-import",
        action="store_true",
        help="Import cleaned sales data into MySQL when the table is empty.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    shell = InteractiveShell.instance()
    os.chdir(NOTEBOOKS_DIR)

    run_notebook("01_data_cleaning.ipynb", shell)

    if args.mysql_import:
        if mysql_table_has_rows():
            print(
                "MySQL pharmacy_sales already contains rows; "
                "skipping import to prevent duplicates."
            )
        else:
            run_mysql_import(shell)

    run_notebook("03_eda_analysis.ipynb", shell)
    run_notebook("04_demand_forecasting.ipynb", shell)
    run_notebook("05_smart_reorder_recommendations.ipynb", shell)
    print("\nProject workflow completed successfully.")


if __name__ == "__main__":
    main()
