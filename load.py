from sqlalchemy import create_engine

def load_data(df):
    engine = create_engine("sqlite:///database/space_launches.db")

    df.to_sql("launches", engine, if_exists="replace", index=False)

    print("Data loaded!")