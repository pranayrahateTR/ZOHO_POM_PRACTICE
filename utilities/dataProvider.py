import os

import openpyxl

def get_data(sheetName):
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # Directory where configReader.py is located
    EXCEL_PATH = os.path.join(BASE_DIR, "..", "exceldata", "testdata.xlsx")  # Navigate to conf.ini

    #workbook = openpyxl.load_workbook("excel//testdata.xlsx")
    workbook = openpyxl.load_workbook(EXCEL_PATH)
    sheet = workbook[sheetName]
    totalrows = sheet.max_row
    totalcols = sheet.max_column
    mainList = []

    for i in range(2, totalrows + 1):
        dataList = []
        for j in range(1, totalcols + 1):
            data = sheet.cell(row=i, column=j).value
            dataList.insert(j, data)
        # Skip rows where any cell is None or empty
        if None not in dataList and all(str(cell).strip() for cell in dataList if cell is not None):
            mainList.append(dataList)
    return mainList
