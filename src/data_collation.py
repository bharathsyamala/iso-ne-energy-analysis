import pandas as pd
import numpy as np

def convert_to_long_format(df_wide):
    """
    Wide → long: one row per (timestamp, participant, asset, segment).
    Keeps price/mw, market_type, and derives date/hour/source_file.
    """
    parts = []
    base = ["timestamp", "participant_ID", "asset_ID", "market_type"]

    for k in range(1, 10 + 1):
        tmp = df_wide[base + [f"seg_{k}_price", f"seg_{k}_mw"]].copy()
        tmp["segment"] = k
        tmp = tmp.rename(columns={f"seg_{k}_price": "price", f"seg_{k}_mw": "mw"})
        parts.append(tmp)

    df_long = pd.concat(parts, ignore_index=True)

    # add date/hour and source_file
    df_long["date"] = df_long["timestamp"].dt.date
    df_long["hour"] = df_long["timestamp"].dt.hour
    date_str = pd.to_datetime(df_long["date"]).dt.strftime("%Y%m%d")
    df_long["source_file"] = np.where(
        df_long["market_type"].eq("DA"),
        "hbdayaheadenergyoffer_" + date_str,
        "hbrealtimeenergyoffer_" + date_str,
    )

    # tidy column order
    return df_long[["date","hour","asset_ID","segment","price","mw","market_type","source_file"]]