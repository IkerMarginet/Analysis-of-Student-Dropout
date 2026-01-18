from datetime import datetime
import pandas as pd
from scipy.stats import pearsonr, linregress

def analyze_dataset(df_merged):
    """
    Amb això, he realitzat una anàlisi estadística descriptiva i inferencial sobre les dades acadèmiques. 
    La funció inclou correlacions, tendències temporals i comparatives per branca de coneixement.
    """

    result = {}
    
    # 4.1 Metadades
    result['metadades'] = {
        'fecha_analisis': datetime.now().strftime("%Y-%m-%d"),
        'num_registros': len(df_merged),
        'periodo_temporal': sorted(df_merged['Curs Acadèmic'].unique())
    }
    
    # 4.2 Estadístiques globals

    # Aqui, intento calcular la correlació de Pearson per avaluar la relació lineal entre l’abandonament i el rendiment acadèmic.
    # De fet, cal assumir que tenim variables quantitatives contínues i relació lineal.


    result['estadistiques_globals'] = {
        'abandono_medio': df_merged['% Abandonament a primer curs'].mean(),
        'rendimiento_medio': df_merged['Taxa rendiment'].mean(),
        'correlacion_abandono_rendimiento': pearsonr(
            df_merged['% Abandonament a primer curs'].dropna(),
            df_merged['Taxa rendiment'].dropna()
        )[0]
    }
    
    # 4.3 Anàlisi per branca

    # En aquest apartat s'utilitza una regressió lineal simple per estimar la tendència temporal de l'abandonament.
    # El pendent permet classificar l’evolució com a creixent, decreixent o estable.


    result['analisi_per_branca'] = {}
    branches = df_merged['Branca'].unique()
    for branch in branches:
        branch_data = df_merged[df_merged['Branca'] == branch]
        branch_by_year = branch_data.groupby('Curs Acadèmic').agg({
            '% Abandonament a primer curs': 'mean'
        }).reset_index()
        years = branch_by_year['Curs Acadèmic'].tolist()
        valores_abandono = branch_by_year['% Abandonament a primer curs'].tolist()

        # El llindar de ±0.01 s’utilitza per evitar classificar com a tendència canvis molt petits atribuïbles al soroll.

        
        tendencia = 'insuficient dades'
        if len(years) > 1:
            slope, _, _, _, _ = linregress(range(len(years)), valores_abandono)
            if slope > 0.01:
                tendencia = 'creixent'
            elif slope < -0.01:
                tendencia = 'decreixent'
            else:
                tendencia = 'estable'
        
        result['analisi_per_branca'][branch] = {
            'abandono_mean': branch_data['% Abandonament a primer curs'].mean(),
            'abandono_std': branch_data['% Abandonament a primer curs'].std(),
            'rendimiento_mean': branch_data['Taxa rendiment'].mean(),
            'rendimiento_std': branch_data['Taxa rendiment'].std(),
            'tendencia_abandono': tendencia
        }
    
    # 4.4 Rankings
    mean_aband = df_merged.groupby('Branca')['% Abandonament a primer curs'].mean()
    mean_rend = df_merged.groupby('Branca')['Taxa rendiment'].mean()
    result['rankings'] = {
        'branca_millor_rendiment': mean_rend.idxmax(),
        'branca_pitjor_rendiment': mean_rend.idxmin(),
        'branca_major_abandonament': mean_aband.idxmax(),
        'branca_menor_abandonament': mean_aband.idxmin()
    }
    
    return result