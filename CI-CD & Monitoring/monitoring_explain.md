CI/CD chay bang GitHub Actions trong `.github/workflows/mlops.yml`.
Pipeline gom 3 buoc: run data pipeline, train model va run test.
Monitoring nam trong `monitoring.py`, moi request duoc ghi vao `prediction_log.csv`.
Drift duoc bao khi do dai trung binh cua 20 email gan nhat lech hon 30% so voi train data.
Nen retrain khi drift xay ra lien tuc, F1 giam tren validation moi, hoac spam pattern thay doi ro.
