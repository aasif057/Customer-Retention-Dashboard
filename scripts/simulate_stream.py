import pandas as pd
import time
import json
from predict_consumer import predict

df = pd.read_csv("../data/test.csv")

for _, row in df.iterrows():
    event = row.to_dict()
    print("New Event:", json.dumps(event))
    predict(event)
    time.sleep(1)  # simulate 1 row/sec

