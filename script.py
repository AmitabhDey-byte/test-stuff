import os
import pandas as pd
from PyPDF2 import PdfReader

def read_pdf_text(file_path):
    try:
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
        return text.strip()
    except Exception:
        return None

def load_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    try:
        if ext == ".csv":
            return pd.read_csv(file_path, encoding="latin1")
        elif ext == ".json":
            return pd.read_json(file_path)
        elif ext in [".xlsx", ".xls"]:
            return pd.read_excel(file_path)
        elif ext == ".txt":
            return pd.read_csv(file_path)
        elif ext == ".pdf":
            return read_pdf_text(file_path)
        else:
            return None
    except Exception:
        return None

def load_data_folder(folder_path="data"):
    data_dict = {}
    if not os.path.isdir(folder_path):
        return data_dict
    for file in os.listdir(folder_path):
        full_path = os.path.join(folder_path, file)
        if os.path.isfile(full_path):
            data_dict[file] = load_file(full_path)
    return data_dict


if __name__ == "__main__":
    data = load_data_folder("data")
    for k, v in data.items():
        print(f"\n{k}")
        if isinstance(v, pd.DataFrame):
            print(v.head())
        elif isinstance(v, str):
            print(v[:500])
        else:
            print(v)