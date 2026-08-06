from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA_FILE = BASE / "data" / "Online Retail.xlsx"
OUTPUT_DIR = BASE / "output"


def ensure_output():
    OUTPUT_DIR.mkdir(exist_ok=True)
    return OUTPUT_DIR
