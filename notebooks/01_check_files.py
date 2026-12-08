import pandas as pd

for name in ["chargeoffs", "macro_hist", "macro_base", "macro_severe"]:
    df = pd.read_csv(f"data/{name}.csv")
    print(f"\n=== {name}: {len(df)} rows ===")
    print("Columns:", list(df.columns))
    print("First:", df.iloc[0].tolist()[:4])
    print("Last: ", df.iloc[-1].tolist()[:4])