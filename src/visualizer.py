import matplotlib.pyplot as plt
import os

def plot_temporal_trends(df_merged):
    """
    Genera gràfics de tendències temporals i desa les imatges juntes.
    :param df_merged: DF fusionat.
    """
    branches = df_merged['Branca'].unique()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
    
    for i, branch in enumerate(branches):
        data_branch = df_merged[df_merged['Branca'] == branch].groupby('Curs Acadèmic').mean(numeric_only=True) 
        # Cada branca es representa amb un color diferent per millorar la llegibilitat del gràfic.

        ax1.plot(data_branch.index, data_branch['% Abandonament a primer curs'], label=branch, color=plt.cm.tab10(i))
        ax2.plot(data_branch.index, data_branch['Taxa rendiment'], label=branch, color=plt.cm.tab10(i))
    
    ax1.set_title('Evolució % Abandonament per Branca')
    ax1.set_ylabel('% Abandonament')
    ax1.set_xlabel('Curs Acadèmic')
    ax1.legend()
    ax1.grid(True)
    plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45)
    # Es roten les etiquetes de l’eix X per evitar solapaments en cursos acadèmics llargs.
     
    ax2.set_title('Evolució Taxa Rendiment per Branca')
    ax2.set_ylabel('Taxa Rendiment')
    ax2.set_xlabel('Curs Acadèmic')
    ax2.legend()
    ax2.grid(True)
    plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45)
    
    plt.tight_layout()
    os.makedirs('img', exist_ok=True)
    plt.savefig('img/evolucio_iker_marginet.png', dpi=300)
    # Es crea el directori d’imatges si no existeix i es desa el gràfic amb alta resolució (300 dpi).
    plt.close()  # Tanca figura per evitar memòria
    print("Gràfic desat a img/evolucio_iker_marginet.png")