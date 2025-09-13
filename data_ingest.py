import pandas as pd

def loadData(file , filename):
    if filename.endswith('.csv'):
        df = pd.read_csv(file)
    elif filename.endswith('.xlsx'):
        df = pd.read_excel(file)
    elif filename.endswith('.json'):
        df = pd.read_json(file)
    else:
        raise ValueError('File format not supported')
    return df

    