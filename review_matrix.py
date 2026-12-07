"""Inspect the source evidence matrix without reproducing third-party papers."""
from pathlib import Path
import json,hashlib
import pandas as pd
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/"Research Methods Assignment 2.xlsx"
def audit(path=SOURCE):
    report={"source_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"sheets":[]}
    with pd.ExcelFile(path) as book:
        for name in book.sheet_names:
            data=pd.read_excel(book,sheet_name=name,header=None)
            nonempty=data.dropna(how="all").dropna(axis=1,how="all")
            report["sheets"].append({"name":name,"rows":len(nonempty),"columns":nonempty.shape[1]})
            if name=="Full Literature Table":
                for idx,row in nonempty.iterrows():
                    print("HEADER_CANDIDATE",idx,"nonempty",int(row.notna().sum()),json.dumps([str(v)[:80] for v in row.dropna()] if int(row.notna().sum())>=12 and idx<13 else [str(v)[:80] for v in row.dropna().iloc[:2]]))
    return report
if __name__=="__main__":
    report=audit();out=ROOT/"results";out.mkdir(exist_ok=True)
    (out/"workbook_schema.json").write_text(json.dumps(report,indent=2)+"\n");print(json.dumps(report,indent=2))
