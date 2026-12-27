import shutil
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src import database
from src.negocios import registrar_negocio
from src.servicio_analisis import analizar_y_guardar
from src.reportes import generar_reporte
from src.exportaciones import exportar_csv, exportar_excel, exportar_pdf


class SmokeTest(unittest.TestCase):
    def test_review_and_exports(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / 'resenaia.db'
            shutil.copy2(database.DB_PATH, db)
            with patch.object(database, 'DB_PATH', db):
                business = registrar_negocio('Smoke test restaurant', 'restaurante')
                result = analizar_y_guardar(business, 'La comida estuvo deliciosa, pero el servicio fue lento')
                self.assertTrue(result['guardada'])
                self.assertIn(result['resumen']['sentimiento'], ('positivo', 'negativo', 'neutro', 'mixto'))
                with sqlite3.connect(db) as conn:
                    self.assertEqual(conn.execute('SELECT COUNT(*) FROM resenas WHERE negocio_id=?', (business,)).fetchone()[0], 1)
                    self.assertEqual(conn.execute('PRAGMA foreign_key_check').fetchall(), [])
                report = generar_reporte(negocio_id=business)
                self.assertTrue(exportar_csv(report))
                self.assertTrue(exportar_excel(report).startswith(b'PK'))
                self.assertTrue(exportar_pdf(report).startswith(b'%PDF'))
