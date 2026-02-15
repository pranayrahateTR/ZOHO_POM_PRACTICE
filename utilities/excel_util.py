import os
import openpyxl

def get_row_count(path,sheetName):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook[sheetName]
    return sheet.max_row


def get_col_count(path,sheetName):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook[sheetName]
    return sheet.max_column


def get_cell_data(path,sheetName,rowNum,colNum):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook[sheetName]
    return sheet.cell(row=rowNum,column=colNum).value


def set_cell_data(path,sheetName,rowNum,colNum,data):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook[sheetName]
    sheet.cell(row=rowNum,column=colNum).value=data
    workbook.save(path)
#
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # Directory where configReader.py is located
#
# print(BASE_DIR)
path = os.path.join(BASE_DIR, "..", "exceldata", "testdata.xlsx")  # Navigate to conf.ini
# print(path)
#
# path="..\\exceldata\\testdata.xlsx"
sheetName="Sheet1"

rowcount=get_row_count(path,sheetName)

print(rowcount)

colcount=get_col_count(path,sheetName)

print(colcount)
#
print(get_cell_data(path,sheetName,2,3))

set_cell_data(path,sheetName,1,4,"Password")