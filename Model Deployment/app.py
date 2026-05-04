from pathlib import Path
import importlib.util
import sys

import joblib
import mlflow
import mlflow.sklearn
from fastapi import FastAPI
from pydantic import BaseModel


def root():
    p = Path(__file__).resolve()
    for x in [p, *p.parents]:
        if (x / "spamDataset.csv").exists():
            return x
    return p.parent


rt = root()
fp = rt / "CI-CD & Monitoring" / "monitoring.py"
sp = importlib.util.spec_from_file_location("monitoring", fp)
mo = importlib.util.module_from_spec(sp)
sys.modules["monitoring"] = mo
sp.loader.exec_module(mo)


def load_md():
    mlflow.set_tracking_uri((rt / "Model Training & Tracking" / "mlruns").as_uri())
    try:
        return mlflow.sklearn.load_model("models:/spam_email_model/Production")
    except Exception:
        return joblib.load(rt / "Model Training & Tracking" / "best_model.joblib")


md = load_md()
mn = mo.Monitor(rt)
app = FastAPI(title="Spam API")


class Req(BaseModel):
    text: str


@app.post("/predict")
def predict(rq: Req):
    yp = int(md.predict([rq.text])[0])
    lb = "spam" if yp == 1 else "ham"
    mn.log(rq.text, lb)
    return {"label": lb}
