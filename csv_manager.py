import pandas as pd
import os

DATA_FOLDER = "data"


def read_csv(filename):

    path = os.path.join(DATA_FOLDER, filename)

    return pd.read_csv(path)


def append_row(filename, row):

    path = os.path.join(DATA_FOLDER, filename)

    df = pd.read_csv(path)

    df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)

    df.to_csv(path, index=False)