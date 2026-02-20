import pandas as pd


def load_event_log(csv_path: str) -> pd.DataFrame:
    """
    Load workflow event logs from CSV and prepare them for analysis.
    """
    df = pd.read_csv(csv_path)

    # Convert timestamp to datetime
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    # Sort events by case and time
    df = df.sort_values(by=["case_id", "timestamp"])

    return df


def build_process_traces(df: pd.DataFrame) -> dict:
    """
    Group events by case_id to reconstruct full process traces.
    """
    traces = {}

    for case_id, group in df.groupby("case_id"):
        traces[case_id] = group.to_dict(orient="records")

    return traces
