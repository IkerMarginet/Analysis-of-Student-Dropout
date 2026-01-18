import unittest
import pandas as pd
from datetime import datetime
from src.data_loader import load_dataset
from src.data_cleaner import homogenize_datasets, group_by_branch, merge_datasets
from src.analyzer import analyze_dataset

class TestAnalyzer(unittest.TestCase):
    """
    Tests d’integració per validar la funció d’anàlisi estadística.
    Es comprova que l’estructura del resultat, els valors estadístics principals i els supòsits de domini siguin coherents.
    """
    def setUp(self):
        """
        Prepara un dataset completament processat, replicant el flux real del projecte, per garantir que els tests s’executen sobre dades realistes.
        """
        # Prepara DF fusionat (usa homogenize_datasets complet)
        df_rend = load_dataset('datasets/rendiment_estudiants.xlsx')
        df_aband = load_dataset('datasets/taxa_abandonament.xlsx')
        df_rend, df_aband = homogenize_datasets(df_rend, df_aband)
        df_rend_grouped = group_by_branch(df_rend, 'Taxa rendiment')
        df_aband_grouped = group_by_branch(df_aband, '% Abandonament a primer curs')
        self.df_merged = merge_datasets(df_rend_grouped, df_aband_grouped)

    def test_analyze_dataset(self):
        results = analyze_dataset(self.df_merged)
        
        # Metadades
        self.assertIn('metadades', results)
        self.assertEqual(results['metadades']['fecha_analisis'], datetime.now().strftime("%Y-%m-%d"))
        self.assertGreater(results['metadades']['num_registros'], 0)
        self.assertIsInstance(results['metadades']['periodo_temporal'], list)
        self.assertGreater(len(results['metadades']['periodo_temporal']), 0)
        
        # Estadístiques globals
        self.assertIn('estadistiques_globals', results)
        self.assertGreater(results['estadistiques_globals']['abandono_medio'], 0)
        self.assertLess(results['estadistiques_globals']['rendimiento_medio'], 1)
        corr = results['estadistiques_globals']['correlacion_abandono_rendimiento']
        self.assertLess(corr, 0)  
        # Es comprova que la correlació entre abandonament i rendiment sigui negativa.

        # Anàlisi per branca
        self.assertIn('analisi_per_branca', results)
        self.assertGreater(len(results['analisi_per_branca']), 0)
        for branch, data in results['analisi_per_branca'].items():
            self.assertGreater(data['abandono_mean'], 0)
            self.assertGreater(data['rendimiento_mean'], 0)
            self.assertIn(data['tendencia_abandono'], ['creixent', 'decreixent', 'estable', 'insuficient dades'])
            # La tendència temporal ha de pertànyer a un conjunt finit de valors predefinits.

        
        # Rankings
        self.assertIn('rankings', results)
        self.assertIsInstance(results['rankings']['branca_millor_rendiment'], str)
        self.assertNotEqual(results['rankings']['branca_millor_rendiment'], results['rankings']['branca_pitjor_rendiment'])
        # Es valida que les branques amb millor i pitjor rendiment no coincideixin, assegurant consistència del rànquing.

if __name__ == '__main__':
    unittest.main()