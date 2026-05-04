# DaoTienSang

Project MLOps phan loai email spam.

## Cai moi truong

```bash
py -3.11 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

File CI/CD: `CI-CD & Monitoring/.github/workflows/mlops.yml`.

## Chay pipeline

```bash
jupyter nbconvert --to notebook --execute "Data Pipeline/data pipeline.ipynb" --output data_pipeline.out.ipynb
jupyter nbconvert --to notebook --execute "Model Training & Tracking/train.ipynb" --output train.out.ipynb
jupyter nbconvert --to notebook --execute "Model Versioning & Registry/registry.ipynb" --output registry.out.ipynb
jupyter nbconvert --to notebook --execute "Model Deployment/app.ipynb" --output app.out.ipynb
```

## Chay API

```bash
mlflow ui --backend-store-uri "Model Training & Tracking/mlruns"
cd "Model Deployment"
uvicorn app:app --host 127.0.0.1 --port 8000
```

Test:

```bash
curl -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" -d "{\"text\":\"free win cash now\"}"
```
