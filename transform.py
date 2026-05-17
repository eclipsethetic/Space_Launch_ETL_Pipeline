def transform_data(df):
    selected_columns = ["name", "net", "status.name", "rocket.configuration.name", "pad.location.name"]

    df = df[selected_columns]

    df.columns = ["mission_name", "launch_date", "status", "rocket", "location"]

    return df