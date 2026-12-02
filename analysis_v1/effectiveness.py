# Effectiveness - How an institution has evolved over time
from effectiveness2 import create_data_effectiveness
from dealib import dea
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data_effectiveness = create_data_effectiveness()
data_effectiveness = data_effectiveness.drop(columns = ['Institution_YearCode'], axis = 1)


def run_dea_effectiveness(year_inputs:int, year_outputs:int, institution_type:list[int]):
    '''  
    Run DEA for effectiveness scores based on input and output years and institution types.
    '''

    global data_effectiveness

    data1 = data_effectiveness[data_effectiveness['Year'] == year_inputs]
    data2 = data_effectiveness[data_effectiveness['Year'] == year_outputs]

    data1 = data1[data1['Institution_TypeID'].isin(institution_type)]
    data2 = data2[data2['Institution_TypeID'].isin(institution_type)]

    methods = 'crs' if len(institution_type) == 1 else 'vrs'
    dmu = list(data1['Institution_Name'].unique())

    # Running DEA 
    inputs = data1[['Students', 'Publications Count']].reset_index(drop = True)
    outputs = data2[['Students', 'Publications Count']].reset_index(drop = True)

    dea_model = dea(inputs.values, outputs.values, rts = methods, orientation = 'input')
    eff_scores = dea_model.eff
    lambda_scores = dea_model.lambdas
    lambdas = np.array([l / np.sum(l) if np.sum(l) > 1 else l for l in lambda_scores])

    data_score = pd.DataFrame({'Institution': dmu, 'Effectiveness Score': eff_scores})

    return data_score, lambdas


def plot_effectiveness(data, institution_type:list[int], year1, year2, exp:str):
    ''' 
    Plot DEA Effectiveness Scores for Universities or Colleges
    '''
    data['Category'] = data['Effectiveness Score'].apply(lambda x: 'Reference' if x == 1.0 else 'Benchmarked')
    institute = 'Universities' if (institution_type[0] == 1 and len(institution_type) == 1) else ('Colleges' if (institution_type[0] == 2 and len(institution_type) == 1) else 'Universities and Colleges')
    colors = {'Reference': 'royalblue', 'Benchmarked': 'skyblue'}

    fig, ax = plt.subplots(figsize = (20, 7))
    ax = sns.barplot(data = data, y = 'Institution', x = 'Effectiveness Score', hue = 'Category', dodge = False, palette = colors)
    ax.set_xlim(0, 1.1)
    ax.set_title(f'DEA Effectiveness Scores – Experiment based on {exp} - {institute} ({str(year1)} - {str(year2)})', fontsize = 18, 
                 fontweight = 'bold', color = 'darkblue', y = 1.04)
    ax.bar_label(ax.containers[0], fmt = "%.2f", label_type = "edge", fontsize = 10)
    plt.legend(title = 'Institution Type', loc = 'lower right')
    plt.gca().spines['top'].set_visible(False)
    plt.gca().spines['right'].set_visible(False)
    plt.legend(fontsize = 14)
    plt.tight_layout()
    plt.show()