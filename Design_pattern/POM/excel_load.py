from openpyxl import load_workbook
import os

def excel_file():
    file_loc = r"C:/Users/MukundVelraj/Desktop/EPAM_Practice_Program/Design_pattern/POM/test_data_DDT.xlsx"
    print("The File is present in the folder : ", os.path.exists(file_loc))
    wb = load_workbook(file_loc)
    sheet = wb.active
    data = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        username, password = row
        if username and password:
            data.append((username, password))
    return data



