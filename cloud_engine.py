
import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime


def load_csv(file_path):
    """Carga una base de datos CSV."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"No existe el archivo: {file_path}")

    return pd.read_csv(path)


def analyze_data(df):
    """Genera un resumen estadístico de los datos."""
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": list(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "statistics": df.describe(include="all").to_dict()
    }


def calculate_frequencies(df, column):
    """Calcula la frecuencia de los valores de una columna."""
    if column not in df.columns:
        raise ValueError(f"No existe la columna: {column}")

    return df[column].value_counts().sort_values(
        ascending=False
    )


def export_report(data, filename="report.txt"):
    """Guarda un informe de resultados."""
    with open(filename, "w", encoding="utf-8") as file:
        file.write("HERMES CLOUD LAB\n")
        file.write(f"Fecha: {datetime.now()}\n\n")
        file.write(str(data))

    return filename


def run_analysis(file_path):
    """Ejecuta un análisis general de un archivo CSV."""
    df = load_csv(file_path)
    report = analyze_data(df)

    return report
  
