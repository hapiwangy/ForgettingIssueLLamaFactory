"""
Convert CSVs (train/test/val) under preparing_dataset/<dataset_name>/
to Alpaca-format JSON/JSONL and write to files_to_server/dataset/<dataset_name>/
"""

import os
import pandas as pd

SRC_ROOT = "preparing_dataset"
OUT_ROOT = "files_to_server/dataset"

# 採用相對路徑取資料集名稱，跨平台安全
dataset_names = []
for root, dirs, files in os.walk(SRC_ROOT):
    if root == SRC_ROOT:
        # 第一層子資料夾視為一個 dataset
        dataset_names.extend(dirs)
        break

os.makedirs(OUT_ROOT, exist_ok=True)

for dn in dataset_names:
    in_dir  = os.path.join(SRC_ROOT, dn)
    out_dir = os.path.join(OUT_ROOT, dn)
    os.makedirs(out_dir, exist_ok=True)

    for split in ("train", "test", "val"):
        csv_path  = os.path.join(in_dir, f"{split}.csv")
        if not os.path.isfile(csv_path):
            # 沒有該 split 就跳過
            continue

        # 讀入 CSV，確保有 Prompt 與 GT 欄位
        df = pd.read_csv(csv_path)

        # 建立符合 Alpaca 的三欄
        out_df = pd.DataFrame({
            "instruction": df["Prompt"],
            "input": "",                     # 沒有額外輸入就給空字串
            "output": df["GT"]
        })

        # -------- 方案 A：寫成 JSONL（每行一個物件，建議） --------
        jsonl_path = os.path.join(out_dir, f"{split}.jsonl")
        out_df.to_json(
            jsonl_path,
            orient="records",
            lines=True,
            force_ascii=False
        )

        # -------- 方案 B：寫成單一 JSON 陣列（若你真的需要） --------
        # json_array_path = os.path.join(out_dir, f"{split}.json")
        # out_df.to_json(
        #     json_array_path,
        #     orient="records",
        #     force_ascii=False,
        #     indent=2
        # )

print("Done.")
