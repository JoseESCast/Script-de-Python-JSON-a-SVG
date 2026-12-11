import pandas as pd

def print_hi(name):
    print(f'Hi, {name}')

def convertToExcel(dataframe):
    dataframe.to_csv('Archivo JSON convetido en EXCEL.csv', index=False)

if __name__ == '__main__':
    convertToExcel(pd.read_json('datos.json'))