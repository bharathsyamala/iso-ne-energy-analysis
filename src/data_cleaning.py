import pandas as pd

# Utility: convert a pandas Series to numeric, coercing errors and filling NaNs with 0
def num(series):
    return pd.to_numeric(series, errors='coerce').fillna(0.0)

def clean_data(file_name):
    """
    Clean and standardize raw ISO-NE energy offer data from CSV.

    Steps:
    1. Read the CSV (skipping metadata rows).
    2. Drop junk rows and reset the index.
    3. Build a cleaned DataFrame with consistent column names and types.
    4. Convert timestamps and numeric fields.
    """

    # Load raw CSV starting from row 5 (header row index=4)
    df_temp = pd.read_csv(file_name, header=4)

    # Drop extra header row and reindex
    df_temp = df_temp.drop(index=0).reset_index(drop=True)

    # Keep only valid rows (drop trailing empty lines)
    df_temp = df_temp[df_temp.index < df_temp.last_valid_index()]

    # Build a cleaned DataFrame with standardized column names and datatypes
    df_temp_new = pd.DataFrame({
        # Create a proper timestamp from Day + Trading Interval
        'timestamp': pd.to_datetime(df_temp['Day']) + pd.to_timedelta(pd.to_numeric(df_temp['Trading Interval']) - 1, unit='h'),

        # IDs
        'participant_ID': df_temp['Masked Lead Participant ID'].astype('Int64'),
        'asset_ID': df_temp['Masked Asset ID'].astype('Int64'),

        # Energy & capacity
        'must_take_energy': num(df_temp['Must Take Energy']),
        'max_daily_energy_avail': num(df_temp['Maximum Daily Energy Available']),
        'econ_max': num(df_temp['Economic Maximum']),
        'econ_min': num(df_temp['Economic Minimum']),

        # Startup and fixed costs
        'cold_start_price': num(df_temp['Cold Startup Price']),
        'inter_start_price': num(df_temp['Intermediate Startup Price']),
        'hot_start_price': num(df_temp['Hot Startup Price']),
        'no_load_price': num(df_temp['No Load Price']),

        # Price/MW segments (bid curve)
        'seg_1_price': num(df_temp['Segment 1 Price']),
        'seg_1_mw': num(df_temp['Segment 1 MW']),
        'seg_2_price': num(df_temp['Segment 2 Price']),
        'seg_2_mw': num(df_temp['Segment 2 MW']),
        'seg_3_price': num(df_temp['Segment 3 Price']),
        'seg_3_mw': num(df_temp['Segment 3 MW']),
        'seg_4_price': num(df_temp['Segment 4 Price']),
        'seg_4_mw': num(df_temp['Segment 4 MW']),
        'seg_5_price': num(df_temp['Segment 5 Price']),
        'seg_5_mw': num(df_temp['Segment 5 MW']),
        'seg_6_price': num(df_temp['Segment 6 Price']),
        'seg_6_mw': num(df_temp['Segment 6 MW']),
        'seg_7_price': num(df_temp['Segment 7 Price']),
        'seg_7_mw': num(df_temp['Segment 7 MW']),
        'seg_8_price': num(df_temp['Segment 8 Price']),
        'seg_8_mw': num(df_temp['Segment 8 MW']),
        'seg_9_price': num(df_temp['Segment 9 Price']),
        'seg_9_mw': num(df_temp['Segment 9 MW']),
        'seg_10_price': num(df_temp['Segment 10 Price']),
        'seg_10_mw': num(df_temp['Segment 10 MW']),

        # Additional fields
        'claim_10': num(df_temp['Claim 10']),
        'claim_30': num(df_temp['Claim 30']),
        'unit_status': df_temp['Unit Status'].astype(str).fillna('UNKNOWN'),
        'max_daily_award_limit': num(df_temp['Max Daily Award Limit'])
    })

    # Final pass: ensure timestamp is a proper datetime object
    df_temp_new['timestamp'] = pd.to_datetime(df_temp_new['timestamp'], errors='coerce')

    return df_temp_new
