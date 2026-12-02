import pandas as pd 
import numpy as np

import warnings
warnings.filterwarnings('ignore')

from build import data_expense_income


def create_data_effectiveness():
    ''' 
    Features: Students Number; Income, Publication Count
    '''
    data = pd.read_excel('../data/AcaDataSnowSet2025.xlsx', sheet_name = 'Fact_Academy')

    #### Institute Data
    # Institution Type
    dim_institute = pd.read_excel('../data/AcaDataSnowSet2025.xlsx', sheet_name = 'Dim_Institutions_YearCode')
    # Institution Names 
    institute_name = pd.read_excel('../data/AcaDataSnowSet2025.xlsx', sheet_name = 'Dim_Institutions')
    institute_name = institute_name.drop(['InstitutionOpenAlex_ID'], axis = 1)
    final_institute = pd.merge(dim_institute, institute_name, on = ['Institution_Code'], how = 'inner')


    data = data[['Institution_YearCode', 'Year', 'Students']]

    income_data = data_expense_income(column_name = 'Income', expanse_code = 5)
    final_data = pd.merge(data, income_data, on = ['Institution_YearCode', 'Year'], how = 'inner')

    # Publications & Citations
    mention = pd.read_excel('../data/AcaDataSnowSet2025.xlsx', sheet_name = 'OpenAlex_Data').drop(['InstitutionOpenAlex_ID', 'Site_code'], axis = 1)
    mention = mention.drop('Citations Count', axis = 1)

    final_data = pd.merge(final_data, mention, on = ['Institution_YearCode'], how = 'inner')
    final_data = pd.merge(final_data, final_institute, on = ['Institution_YearCode'], how = 'inner').drop('Institution_Code', axis = 1)

    return final_data
