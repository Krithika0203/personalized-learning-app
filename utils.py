import pandas as pd
import os

def save_progress(name, subject, topic, level, percentage):

    file_path = "data/progress.csv"

    new_data = pd.DataFrame({
        "Name": [name],
        "Subject": [subject],
        "Topic": [topic],
        "Level": [level],
        "Score (%)": [percentage]
    })

    if os.path.exists(file_path):
        existing = pd.read_csv(file_path)
        updated = pd.concat([existing, new_data], ignore_index=True)
    else:
        updated = new_data

    updated.to_csv(file_path, index=False)


def load_progress():

    file_path = "data/progress.csv"

    if os.path.exists(file_path):
        return pd.read_csv(file_path)
    else:
        return pd.DataFrame()