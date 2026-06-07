import pandas as pd

url = "https://www.jpx.co.jp/english/markets/indices/realvalues/index.html"

tables = pd.read_html(url)

print(f"取得したテーブル数: {len(tables)}")

for i, table in enumerate(tables):
    print(f"\n===== Table {i} =====")
    print(table.head())