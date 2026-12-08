import os
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd


def make_fixture(path: Path, n: int = 240) -> None:
    rng = np.random.default_rng(42)
    first = pd.Timestamp("2020-01-01")
    last = pd.Timestamp("2021-12-01")
    df = pd.DataFrame({
        "master_id": [f"C{i:05d}" for i in range(n)],
        "first_order_date": first + pd.to_timedelta(rng.integers(0, 500, n), unit="D"),
        "last_order_date": last - pd.to_timedelta(rng.integers(0, 500, n), unit="D"),
        "last_order_date_online": last - pd.to_timedelta(rng.integers(0, 500, n), unit="D"),
        "last_order_date_offline": last - pd.to_timedelta(rng.integers(0, 500, n), unit="D"),
        "order_num_total_ever_online": rng.integers(0, 15, n),
        "order_num_total_ever_offline": rng.integers(0, 15, n),
        "customer_value_total_ever_online": rng.uniform(0, 10000, n).round(2),
        "customer_value_total_ever_offline": rng.uniform(0, 10000, n).round(2),
    })
    df.to_csv(path, index=False)


def main() -> None:
    root = Path(__file__).resolve().parent
    fixture = root / "flo_smoke_data.csv"
    make_fixture(fixture)
    env = os.environ.copy()
    env["FLO_DATA_PATH"] = str(fixture)
    try:
        subprocess.run(
            [sys.executable, str(root / "flo_segmentation.py")],
            cwd=root, env=env, check=True, timeout=180,
        )
        output = root / "outputs" / "flo_customer_segments.csv"
        result = pd.read_csv(output)
        assert len(result) == 240
        assert {"master_id", "kmeans_label", "hc_label"}.issubset(result.columns)
        assert result["kmeans_label"].notna().all()
        assert result["hc_label"].notna().sum() == 240
        print("FLO smoke test passed: synthetic dataset processed and outputs verified.")
    finally:
        fixture.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
