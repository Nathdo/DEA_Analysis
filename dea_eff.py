import pandas as pd 
import numpy as np
from dealib import dea
import warnings
warnings.filterwarnings('ignore')

def exp_dea(data, Institution_ID:list, inputs_columns:list, outputs_columns:list, method:str) -> list:
    ''' 
    Experiment Efficiency - DEA efficiency results

    args: 
        data: Experiment data year
        Institution_ID: List of the type of institutions (list of both if vrs method)
        method: 'crs' or 'vrs' method

    return: efficiency results, Institutions Names  
    '''
    data = data[data.Institution_TypeID.isin(Institution_ID)]
    inputs = data[inputs_columns]
    outputs = data[outputs_columns]
    dmu = list(data['Institution_Name'])
    dea_model = dea(inputs, outputs, rts = method, orientation = "input")

    lambdas = dea_model.lambdas
    lambdas = np.array([l / np.sum(l) if np.sum(l) > 1 else l for l in lambdas])
    return dea_model.eff, dmu, lambdas      



#------------------------------------------------------------------------------------------------------------------------------------------
# Experiment 1
from build_experiments import (exp1_2014, exp1_2015, exp1_2016, exp1_2017, exp1_2018,
                               exp1_2019, exp1_2020, exp1_2021, exp1_2022, exp1_2023, exp1_2024)

# Experiment 1 - Universities
exp1_2014_uni = exp_dea(data = exp1_2014, Institution_ID = [1], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2015_uni = exp_dea(data = exp1_2015, Institution_ID = [1], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2016_uni = exp_dea(data = exp1_2016, Institution_ID = [1], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2017_uni = exp_dea(data = exp1_2017, Institution_ID = [1], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2018_uni = exp_dea(data = exp1_2018, Institution_ID = [1], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2019_uni = exp_dea(data = exp1_2019, Institution_ID = [1], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2020_uni = exp_dea(data = exp1_2020, Institution_ID = [1], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2021_uni = exp_dea(data = exp1_2021, Institution_ID = [1], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2022_uni = exp_dea(data = exp1_2022, Institution_ID = [1], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2023_uni = exp_dea(data = exp1_2023, Institution_ID = [1], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')

exp1_2024_uni = exp_dea(data = exp1_2024, Institution_ID = [1], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')


# Experiment 1 - Colleges 
exp1_2014_col = exp_dea(data = exp1_2014, Institution_ID = [2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2015_col = exp_dea(data = exp1_2015, Institution_ID = [2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2016_col = exp_dea(data = exp1_2016, Institution_ID = [2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2017_col = exp_dea(data = exp1_2017, Institution_ID = [2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2018_col = exp_dea(data = exp1_2018, Institution_ID = [2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2019_col = exp_dea(data = exp1_2019, Institution_ID = [2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2020_col = exp_dea(data = exp1_2020, Institution_ID = [2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2021_col = exp_dea(data = exp1_2021, Institution_ID = [2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2022_col = exp_dea(data = exp1_2022, Institution_ID = [2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2023_col = exp_dea(data = exp1_2023, Institution_ID = [2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')
exp1_2024_col = exp_dea(data = exp1_2024, Institution_ID = [2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'crs')


# Experiment 1 - Colleges & Universities
exp1_2014_col_uni = exp_dea(data = exp1_2014, Institution_ID = [1, 2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'vrs')
exp1_2015_col_uni = exp_dea(data = exp1_2015, Institution_ID = [1, 2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'vrs')
exp1_2016_col_uni = exp_dea(data = exp1_2016, Institution_ID = [1, 2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'vrs')
exp1_2017_col_uni = exp_dea(data = exp1_2017, Institution_ID = [1, 2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'vrs')
exp1_2018_col_uni = exp_dea(data = exp1_2018, Institution_ID = [1, 2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'vrs')
exp1_2019_col_uni = exp_dea(data = exp1_2019, Institution_ID = [1, 2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'vrs')
exp1_2020_col_uni = exp_dea(data = exp1_2020, Institution_ID = [1, 2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'vrs')
exp1_2021_col_uni = exp_dea(data = exp1_2021, Institution_ID = [1, 2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'vrs')
exp1_2022_col_uni = exp_dea(data = exp1_2022, Institution_ID = [1, 2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'vrs')
exp1_2023_col_uni = exp_dea(data = exp1_2023, Institution_ID = [1, 2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'vrs')
exp1_2024_col_uni = exp_dea(data = exp1_2024, Institution_ID = [1, 2], inputs_columns = ['Marketing_Expenses', 'Administratif_Staff'], outputs_columns = ['First_Year_Students'], method = 'vrs')

#------------------------------------------------------------------------------------------------------------------------------------------
# Experiment 2
from build_experiments import (exp2_2014, exp2_2015, exp2_2016, exp2_2017, exp2_2018,
                               exp2_2019, exp2_2020, exp2_2021, exp2_2022, exp2_2023, exp2_2024)

# Experiment 2 - Universities
exp2_2014_uni = exp_dea(data = exp2_2014, Institution_ID = [1], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2015_uni = exp_dea(data = exp2_2015, Institution_ID = [1], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2016_uni = exp_dea(data = exp2_2016, Institution_ID = [1], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2017_uni = exp_dea(data = exp2_2017, Institution_ID = [1], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2018_uni = exp_dea(data = exp2_2018, Institution_ID = [1], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2019_uni = exp_dea(data = exp2_2019, Institution_ID = [1], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2020_uni = exp_dea(data = exp2_2020, Institution_ID = [1], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2021_uni = exp_dea(data = exp2_2021, Institution_ID = [1], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2022_uni = exp_dea(data = exp2_2022, Institution_ID = [1], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2023_uni = exp_dea(data = exp2_2023, Institution_ID = [1], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2024_uni = exp_dea(data = exp2_2024, Institution_ID = [1], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')

# Experiment 2 - Colleges
exp2_2014_col = exp_dea(data = exp2_2014, Institution_ID = [2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2015_col = exp_dea(data = exp2_2015, Institution_ID = [2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2016_col = exp_dea(data = exp2_2016, Institution_ID = [2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2017_col = exp_dea(data = exp2_2017, Institution_ID = [2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2018_col = exp_dea(data = exp2_2018, Institution_ID = [2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2019_col = exp_dea(data = exp2_2019, Institution_ID = [2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2020_col = exp_dea(data = exp2_2020, Institution_ID = [2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2021_col = exp_dea(data = exp2_2021, Institution_ID = [2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2022_col = exp_dea(data = exp2_2022, Institution_ID = [2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2023_col = exp_dea(data = exp2_2023, Institution_ID = [2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')
exp2_2024_col = exp_dea(data = exp2_2024, Institution_ID = [2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'crs')

# Experiment 2 - Colleges & Universities
exp2_2014_col_uni = exp_dea(data = exp2_2014, Institution_ID = [1, 2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'vrs')
exp2_2015_col_uni = exp_dea(data = exp2_2015, Institution_ID = [1, 2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'vrs')
exp2_2016_col_uni = exp_dea(data = exp2_2016, Institution_ID = [1, 2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'vrs')
exp2_2017_col_uni = exp_dea(data = exp2_2017, Institution_ID = [1, 2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'vrs')
exp2_2018_col_uni = exp_dea(data = exp2_2018, Institution_ID = [1, 2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'vrs')
exp2_2019_col_uni = exp_dea(data = exp2_2019, Institution_ID = [1, 2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'vrs')
exp2_2020_col_uni = exp_dea(data = exp2_2020, Institution_ID = [1, 2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'vrs')
exp2_2021_col_uni = exp_dea(data = exp2_2021, Institution_ID = [1, 2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'vrs')
exp2_2022_col_uni = exp_dea(data = exp2_2022, Institution_ID = [1, 2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'vrs')
exp2_2023_col_uni = exp_dea(data = exp2_2023, Institution_ID = [1, 2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'vrs')
exp2_2024_col_uni = exp_dea(data = exp2_2024, Institution_ID = [1, 2], inputs_columns = ['Teaching&Research_Expenses', 'Senior_Staff'], outputs_columns = ['Citations Count'], method = 'vrs')

#------------------------------------------------------------------------------------------------------------------------------------------
# Experiment 3
from build_experiments import (exp3_2014, exp3_2015, exp3_2016, exp3_2017, exp3_2018,
                               exp3_2019, exp3_2020, exp3_2021, exp3_2022, exp3_2023, exp3_2024)

# Experiment 3 - Universities
exp3_2014_uni = exp_dea(data = exp3_2014, Institution_ID = [1], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2015_uni = exp_dea(data = exp3_2015, Institution_ID = [1], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2016_uni = exp_dea(data = exp3_2016, Institution_ID = [1], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2017_uni = exp_dea(data = exp3_2017, Institution_ID = [1], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2018_uni = exp_dea(data = exp3_2018, Institution_ID = [1], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2019_uni = exp_dea(data = exp3_2019, Institution_ID = [1], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2020_uni = exp_dea(data = exp3_2020, Institution_ID = [1], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2021_uni = exp_dea(data = exp3_2021, Institution_ID = [1], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2022_uni = exp_dea(data = exp3_2022, Institution_ID = [1], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2023_uni = exp_dea(data = exp3_2023, Institution_ID = [1], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2024_uni = exp_dea(data = exp3_2024, Institution_ID = [1], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')

# Experiment 3 - Universities
exp3_2014_col = exp_dea(data = exp3_2014, Institution_ID = [2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2015_col = exp_dea(data = exp3_2015, Institution_ID = [2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2016_col = exp_dea(data = exp3_2016, Institution_ID = [2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2017_col = exp_dea(data = exp3_2017, Institution_ID = [2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2018_col = exp_dea(data = exp3_2018, Institution_ID = [2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2019_col = exp_dea(data = exp3_2019, Institution_ID = [2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2020_col = exp_dea(data = exp3_2020, Institution_ID = [2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2021_col = exp_dea(data = exp3_2021, Institution_ID = [2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2022_col = exp_dea(data = exp3_2022, Institution_ID = [2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2023_col = exp_dea(data = exp3_2023, Institution_ID = [2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')
exp3_2024_col = exp_dea(data = exp3_2024, Institution_ID = [2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'crs')

# Experiment 3 - Universities & Colleges
exp3_2014_col_uni = exp_dea(data = exp3_2014, Institution_ID = [1, 2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'vrs')
exp3_2015_col_uni = exp_dea(data = exp3_2015, Institution_ID = [1, 2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'vrs')
exp3_2016_col_uni = exp_dea(data = exp3_2016, Institution_ID = [1, 2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'vrs')
exp3_2017_col_uni = exp_dea(data = exp3_2017, Institution_ID = [1, 2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'vrs')
exp3_2018_col_uni = exp_dea(data = exp3_2018, Institution_ID = [1, 2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'vrs')
exp3_2019_col_uni = exp_dea(data = exp3_2019, Institution_ID = [1, 2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'vrs')
exp3_2020_col_uni = exp_dea(data = exp3_2020, Institution_ID = [1, 2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'vrs')
exp3_2021_col_uni = exp_dea(data = exp3_2021, Institution_ID = [1, 2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'vrs')
exp3_2022_col_uni = exp_dea(data = exp3_2022, Institution_ID = [1, 2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'vrs')
exp3_2023_col_uni = exp_dea(data = exp3_2023, Institution_ID = [1, 2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'vrs')
exp3_2024_col_uni = exp_dea(data = exp3_2024, Institution_ID = [1, 2], inputs_columns = ['Salary Expenses', 'Administratif_Staff'], outputs_columns = ['Incomes', 'Students'], method = 'vrs')

#------------------------------------------------------------------------------------------------------------------------------------------
# Experiment 4
from build_experiments import (exp4_2014, exp4_2015, exp4_2016, exp4_2017, exp4_2018,
                               exp4_2019, exp4_2020, exp4_2021, exp4_2022, exp4_2023, exp4_2024)

# Experiment 4 - Universities
exp4_2014_uni = exp_dea(data = exp4_2014, Institution_ID = [1], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2015_uni = exp_dea(data = exp4_2015, Institution_ID = [1], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2016_uni = exp_dea(data = exp4_2016, Institution_ID = [1], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2017_uni = exp_dea(data = exp4_2017, Institution_ID = [1], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2018_uni = exp_dea(data = exp4_2018, Institution_ID = [1], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2019_uni = exp_dea(data = exp4_2019, Institution_ID = [1], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2020_uni = exp_dea(data = exp4_2020, Institution_ID = [1], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2021_uni = exp_dea(data = exp4_2021, Institution_ID = [1], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2022_uni = exp_dea(data = exp4_2022, Institution_ID = [1], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2023_uni = exp_dea(data = exp4_2023, Institution_ID = [1], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2024_uni = exp_dea(data = exp4_2024, Institution_ID = [1], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')

# Experiment 4 - Colleges
exp4_2014_col = exp_dea(data = exp4_2014, Institution_ID = [2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2015_col = exp_dea(data = exp4_2015, Institution_ID = [2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2016_col = exp_dea(data = exp4_2016, Institution_ID = [2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2017_col = exp_dea(data = exp4_2017, Institution_ID = [2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2018_col = exp_dea(data = exp4_2018, Institution_ID = [2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2019_col = exp_dea(data = exp4_2019, Institution_ID = [2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2020_col = exp_dea(data = exp4_2020, Institution_ID = [2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2021_col = exp_dea(data = exp4_2021, Institution_ID = [2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2022_col = exp_dea(data = exp4_2022, Institution_ID = [2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2023_col = exp_dea(data = exp4_2023, Institution_ID = [2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')
exp4_2024_col = exp_dea(data = exp4_2024, Institution_ID = [2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'crs')

# Experiment 4 - Colleges & Universities
exp4_2014_col_uni = exp_dea(data = exp4_2014, Institution_ID = [1, 2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'vrs')
exp4_2015_col_uni = exp_dea(data = exp4_2015, Institution_ID = [1, 2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'vrs')
exp4_2016_col_uni = exp_dea(data = exp4_2016, Institution_ID = [1, 2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'vrs')
exp4_2017_col_uni = exp_dea(data = exp4_2017, Institution_ID = [1, 2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'vrs')
exp4_2018_col_uni = exp_dea(data = exp4_2018, Institution_ID = [1, 2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'vrs')
exp4_2019_col_uni = exp_dea(data = exp4_2019, Institution_ID = [1, 2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'vrs')
exp4_2020_col_uni = exp_dea(data = exp4_2020, Institution_ID = [1, 2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'vrs')
exp4_2021_col_uni = exp_dea(data = exp4_2021, Institution_ID = [1, 2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'vrs')
exp4_2022_col_uni = exp_dea(data = exp4_2022, Institution_ID = [1, 2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'vrs')
exp4_2023_col_uni = exp_dea(data = exp4_2023, Institution_ID = [1, 2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'vrs')
exp4_2024_col_uni = exp_dea(data = exp4_2024, Institution_ID = [1, 2], inputs_columns = ['Administratif_Staff', 'Gross Area_2023'], outputs_columns = ['Publications Count'], method = 'vrs')
#------------------------------------------------------------------------------------------------------------------------------------------