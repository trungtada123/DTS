from datetime import datetime
from pathlib import Path
import csv
import json


class Monitor:
    def __init__(self, rt):
        self.rt = Path(rt)
        self.od = self.rt / "CI-CD & Monitoring"
        self.lp = self.od / "prediction_log.csv"
        self.rp = self.od / "drift_report.json"
        st = json.loads((self.rt / "Data Pipeline" / "data_stats.json").read_text())
        self.base = float(st["avg_len"])

    def log(self, tx, lb):
        new = not self.lp.exists()
        with self.lp.open("a", newline="", encoding="utf-8") as f:
            wr = csv.writer(f)
            if new:
                wr.writerow(["time", "text", "len", "label"])
            wr.writerow([datetime.utcnow().isoformat(), tx, len(tx), lb])
        return self.drift()

    def drift(self, n=20, th=0.3):
        if not self.lp.exists():
            return {"drift": False, "avg_len": 0, "base_len": self.base}
        with self.lp.open(encoding="utf-8") as f:
            rs = list(csv.DictReader(f))[-n:]
        avg = sum(float(r["len"]) for r in rs) / max(len(rs), 1)
        df = abs(avg - self.base) / max(self.base, 1)
        out = {"drift": df > th, "avg_len": avg, "base_len": self.base, "diff": df}
        self.rp.write_text(json.dumps(out, indent=2), encoding="utf-8")
        return out
