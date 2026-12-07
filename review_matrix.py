"""Summarise the original study matrix without pooling incomparable scores."""
from pathlib import Path
import json,hashlib
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/"Research Methods Assignment 2.xlsx"
FIELDS=["Index","Document Name","Year Published","Method Used","Regression Analysis","Evaluation Metrics","Convincing - Yes / No / Somewhat"]

def extract(path=SOURCE):
    raw=pd.read_excel(path,sheet_name="Full Literature Table",header=None)
    candidates=raw.index[raw.apply(lambda r:set(FIELDS).issubset({str(v).strip() for v in r}),axis=1)]
    if len(candidates)!=1:raise ValueError("Expected one evidence header")
    i=candidates[0]
    frame=raw.iloc[i+1:].copy();frame.columns=[str(v).strip() for v in raw.iloc[i]]
    frame=frame[FIELDS].copy()
    ids=pd.to_numeric(frame["Index"],errors="coerce")
    frame=frame.loc[ids.notna()].copy();frame["Index"]=ids.loc[ids.notna()].astype(int)
    if not frame["Index"].is_unique:raise ValueError("Repeated study ID")
    if frame["Document Name"].isna().any():raise ValueError("Missing study title")
    return frame

def summarise(frame):
    def counts(column):
        return {str(k):int(v) for k,v in frame[column].fillna("Unrecorded").astype(str).str.strip().str.lower().value_counts().sort_index().items()}
    years=pd.to_numeric(frame["Year Published"],errors="coerce")
    return {"studies":len(frame),"publication_years":{str(int(k)):int(v) for k,v in years.dropna().value_counts().sort_index().items()},"year_missing":int(years.isna().sum()),"regression_recorded":counts("Regression Analysis"),"reviewer_judgement":counts("Convincing - Yes / No / Somewhat"),"method_missing":int(frame["Method Used"].isna().sum()),"metric_missing":int(frame["Evaluation Metrics"].isna().sum())}

def run():
    frame=extract();report=summarise(frame)
    assert len(frame)==10
    assert sum(report["reviewer_judgement"].values())==len(frame)
    assert sum(report["regression_recorded"].values())==len(frame)
    report["source_sha256"]=hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    out=ROOT/"results";out.mkdir(exist_ok=True)
    (out/"study_summary.json").write_text(json.dumps(report,indent=2)+"\n")
    fig,axes=plt.subplots(1,2,figsize=(10,4),constrained_layout=True)
    for ax,key,title in zip(axes,["publication_years","reviewer_judgement"],["Publication years","Recorded reviewer judgements"]):
        values=report[key];ax.bar(list(values),list(values.values()),color="#28756a");ax.set(title=title,ylabel="Studies");ax.tick_params(axis="x",rotation=25)
    fig.savefig(out/"study_summary.png",dpi=160);plt.close(fig)
    print(json.dumps(report,indent=2))
if __name__=="__main__":run()
