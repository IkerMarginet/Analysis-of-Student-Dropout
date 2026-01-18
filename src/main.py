import argparse
import pandas as pd
from data_loader import load_dataset, perform_eda
from data_cleaner import homogenize_datasets, group_by_branch, merge_datasets
from visualizer import plot_temporal_trends
from analyzer import analyze_dataset

def main(args):
    """
    Aquesta es la funció principal que controla el flux d’execució dels exercicis segons l’argument proporcionat.
    Permet reutilitzar resultats intermedis (dataset fusionat) per evitar recomputacions innecessàries.
    """
    df_merged = None  # Variable per guardar el DF fusionat per reutilitzar
    
    if args.ex in [1, None]:
        print("Executant Exercici 1: Càrrega i EDA")
        df = load_dataset()
        perform_eda(df)
    
    if args.ex in [2, 3, 4, None]:
        print("Executant Exercici 2: Neteja i fusió")
        df_rend = load_dataset('datasets/rendiment_estudiants.xlsx')
        df_aband = load_dataset('datasets/taxa_abandonament.xlsx')
        df_rend, df_aband = homogenize_datasets(df_rend, df_aband)
        df_rend_grouped = group_by_branch(df_rend, 'Taxa rendiment')
        df_aband_grouped = group_by_branch(df_aband, '% Abandonament a primer curs')
        df_merged = merge_datasets(df_rend_grouped, df_aband_grouped)
        print("Dataset fusionat creat amb èxit.")
    
    if args.ex in [3, 4, None] and df_merged is not None:
        print("Executant Exercici 3: Visualització")
        plot_temporal_trends(df_merged)
    
    if args.ex in [4, None] and df_merged is not None:
        print("Executant Exercici 4: Anàlisi estadística")
        results = analyze_dataset(df_merged)
        print(results)  # O desa en un fitxer JSON si vols: import json; json.dump(results, open('results.json', 'w'))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PEC4: Anàlisi Rendiment i Abandonament Estudiants")
    parser.add_argument('-ex', type=int, choices=range(1,5), help='Executa fins a l’exercici específic (1-4)')
    args = parser.parse_args()
    main(args)