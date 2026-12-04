import unittest
import os
import io
from unittest.mock import patch

if os.environ.get("TEST_SOLUCION") == "1":
    from solucion_profesor import utils
else:
    from modulos import utils


class TestUtils(unittest.TestCase):

    def test_leer_entero_valido_y_rango(self):
        """Comprueba que leer_entero acepta entradas numéricas dentro del rango."""
        with patch('builtins.input', side_effect=['5']):
            resultado = utils.leer_entero("Introduce número: ", 1, 10)
            self.assertEqual(resultado, 5)

    def test_leer_entero_reintento_por_letras_y_rango(self):
        """Comprueba que leer_entero captura ValueError y números fuera de rango hasta acertar."""
        with patch('builtins.input', side_effect=['abc', '20', '-1', '7']):
            resultado = utils.leer_entero("Introduce número: ", 1, 10)
            self.assertEqual(resultado, 7)

    def test_leer_texto_limpieza_y_opciones(self):
        """Comprueba la normalización a minúsculas y validación de opciones."""
        with patch('builtins.input', side_effect=['   NORTE  ']):
            resultado = utils.leer_texto("Dirección: ", opciones_validas=["norte", "sur"])
            self.assertEqual(resultado, "norte")

    def test_leer_texto_no_permite_vacio(self):
        """Comprueba que no permite cadenas vacías si permitir_vacio=False."""
        with patch('builtins.input', side_effect=['   ', '', 'investigar']):
            resultado = utils.leer_texto("Acción: ", permitir_vacio=False)
            self.assertEqual(resultado, "investigar")

    def test_tirar_dados_normal_y_forzado(self):
        """Comprueba el lanzamiento de dados tanto aleatorio como determinista."""
        # Forzado para testing
        self.assertEqual(utils.tirar_dados(6, 2, valor_forzado=11), 11)
        # Cantidad negativa o cero retorna 0
        self.assertEqual(utils.tirar_dados(6, 0), 0)
        # Aleatorio acotado
        resultado = utils.tirar_dados(caras=6, cantidad=2)
        self.assertTrue(2 <= resultado <= 12)

    def test_comprobar_probabilidad(self):
        """Comprueba la probabilidad con extremos y valores forzados."""
        self.assertFalse(utils.comprobar_probabilidad(0))
        self.assertTrue(utils.comprobar_probabilidad(100))
        # Con azar determinista inyectado
        self.assertTrue(utils.comprobar_probabilidad(40, valor_azar=35))
        self.assertFalse(utils.comprobar_probabilidad(40, valor_azar=45))


if __name__ == '__main__':
    unittest.main()
