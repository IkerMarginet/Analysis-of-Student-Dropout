import pandas as pd
import warnings

def load_dataset(file_path=None):
    """
    Carrega un dataset Excel. Si no es proporciona ruta, pregunta a l'usuari.
    Ignora warnings relacionats amb header/footer.
    :param file_path: Ruta al fitxer (opcional).
    :return: DataFrame carregat.
    """
    if not file_path:
        choice = input("Selecciona dataset (1: rendiment_estudiants.xlsx, 2: taxa_abandonament.xlsx): ")
        file_path = 'datasets/rendiment_estudiants.xlsx' if choice == '1' else 'datasets/taxa_abandonament.xlsx'
    
    # Ignora warnings específics de capçalera/footer
    with warnings.catch_warnings():
        warnings.filterwarnings(
            "ignore",
            message="Cannot parse header or footer so it will be ignored"
        )
        df = pd.read_excel(file_path)
    
    return df

def perform_eda(df):
    """
    Aqui, realitza l'anàlisi exploratòria bàsica.
    :param df: DataFrame a analitzar.
    """
    print("\n--- 1.1: 5 primeres files ---")
    print(df.head(5))
    print("\n--- 1.2: Columnes ---")
    print(df.columns.tolist())
    print("\n--- 1.3: Info ---")
    df.info()