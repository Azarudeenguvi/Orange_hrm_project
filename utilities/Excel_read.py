import openpyxl
from openpyxl.workbook import Workbook

file_path='C:/Users/azaru/PycharmProjects/Orange_hrm/Test_login_data.xlsx'
Workbook=openpyxl.load_workbook(file_path)
sheet=Workbook.active

def get_user_data():
        max_row=sheet.max_row
        users_list = []

        for i in range(2,max_row+1):
            username=sheet.cell(row=i,column=1).value
            password=sheet.cell(row=i,column=2).value
            users_list.append((username,password))

        return users_list

def valid_data():
        valid=get_user_data()
        return [valid[0]]

def invalid_data():
        invalid=get_user_data()
        return invalid[1:]



