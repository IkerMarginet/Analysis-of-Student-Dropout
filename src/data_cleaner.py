import pandas as pd

def homogenize_datasets(df_rend, df_aband):
    """
    Aqui, busco homogeneïtzar columnes i eliminar les que són innecessàries.
    :param df_rend: DF rendiment.
    :param df_aband: DF abandonament.
    :return: DFs modificats.
    """
    # 2.1: Reanomenar columnes d'abandonament
    df_aband.rename(columns={
        'Naturalesa universitat responsable': 'Tipus universitat',
        'Universitat Responsable': 'Universitat',
        'Sexe Alumne': 'Sexe',
        'Tipus de centre': 'Integrat S/N',
        '% Abandonament a primer curs': '% Abandonament a primer curs'
    }, inplace=True)
    
    # 2.2: Eliminar columnes comunes i específiques

    # S’eliminen columnes redundants o no comparables entre datasets per evitar duplicació d’informació i biaixos en l’anàlisi.

    cols_to_drop = ['Universitat', 'Unitat']
    df_rend.drop(columns=cols_to_drop + ['Crèdits ordinaris superats', 'Crèdits ordinaris matriculats'], errors='ignore', inplace=True)
    df_aband.drop(columns=cols_to_drop, errors='ignore', inplace=True)
    
    return df_rend, df_aband

def group_by_branch(df, value_col):
    
    # Es descarten observacions amb valors nuls a la variable d’interès, ja que impedirien el càlcul correcte de la mitjana.


    """
    Agrupa per combinació única i calcula mitjana (2.3). Maneja NaNs.
    :param df: DataFrame.
    :param value_col: Columna a mitjanar.
    :return: DF agrupat.
    """
    df = df.dropna(subset=[value_col])  # Elimina files amb NaN a value_col
    group_cols = ['Curs Acadèmic', 'Tipus universitat', 'Sigles', 'Tipus Estudi', 'Branca', 'Sexe', 'Integrat S/N']
    return df.groupby(group_cols, as_index=False)[value_col].mean()

def merge_datasets(df_rend_grouped, df_aband_grouped):

# Les observacions presents en ambdós datasets, assegurant comparabilitat directa.

    """
    Fusiona datasets amb inner join (2.4).
    :param df_rend_grouped: DF rendiment agrupat.
    :param df_aband_grouped: DF abandonament agrupat.
    :return: DF fusionat.
    """
    return pd.merge(df_rend_grouped, df_aband_grouped, how='inner', on=['Curs Acadèmic', 'Tipus universitat', 'Sigles', 'Tipus Estudi', 'Branca', 'Sexe', 'Integrat S/N'])