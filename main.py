from extract import *
from transform import *
from load import *

if __name__ == "__main__":

    def run_etl():
        data = extract_data()
        data = transform_data(data)
        load_data(data)

    run_etl()