import unittest
import os

if os.environ.get("TEST_SOLUCION") == "1":
    from solucion_profesor import puzles
else:
    from modulos import puzles


class TestPuzles(unittest.TestCase):

    def test_reloj_12_horas_sin_hora_cero(self):
        """Calcula horas en un reloj analógico de 12 horas."""
        self.assertEqual(puzles.calcular_hora_reloj(9, 5), 2)
        self.assertEqual(puzles.calcular_hora_reloj(11, 1), 12)
        self.assertEqual(puzles.calcular_hora_reloj(12, 1), 1)
        self.assertEqual(puzles.calcular_hora_reloj(3, 12), 3)

    def test_evaluar_codigo_caja_fuerte_exacto(self):
        """Compara combinaciones idénticas."""
        pos, fuera = puzles.evaluar_codigo_caja_fuerte("382", "382")
        self.assertEqual(pos, 3)
        self.assertEqual(fuera, 0)

    def test_evaluar_codigo_caja_fuerte_desplazados_sin_duplicados(self):
        """Evita falsos duplicados en dígitos repetidos (Mastermind)."""
        # Secreto 382, intento 333 -> El primer 3 acierta en posición, los otros no cuentan
        pos, fuera = puzles.evaluar_codigo_caja_fuerte("333", "382")
        self.assertEqual(pos, 1)
        self.assertEqual(fuera, 0)

        # Secreto 382, intento 238 -> 3 dígitos presentes pero fuera de sitio
        pos, fuera = puzles.evaluar_codigo_caja_fuerte("238", "382")
        self.assertEqual(pos, 0)
        self.assertEqual(fuera, 3)

    def test_evaluar_proximidad_ritual(self):
        """Evalúa las pistas de cercanía caliente/fría y dirección."""
        self.assertEqual(puzles.evaluar_proximidad_ritual(350, 350), "EXACTO")
        self.assertEqual(puzles.evaluar_proximidad_ritual(350, 345), "ARDIENDO_MAYOR")
        self.assertEqual(puzles.evaluar_proximidad_ritual(350, 358), "ARDIENDO_MENOR")
        self.assertEqual(puzles.evaluar_proximidad_ritual(350, 200), "FRIO_MAYOR")
        self.assertEqual(puzles.evaluar_proximidad_ritual(350, 500), "FRIO_MENOR")

    def test_verificar_palabra_clave(self):
        """Comprueba anagramas o soluciones textuales ignorando espacios/mayúsculas."""
        self.assertTrue(puzles.verificar_palabra_clave("  cUErVO  ", "cuervo"))
        self.assertFalse(puzles.verificar_palabra_clave("cuervos", "cuervo"))

    def test_desactivar_mecanismo(self):
        """Evalúa palancas u opciones seguras en minúsculas."""
        seguras = ["azul", "engranaje"]
        self.assertTrue(puzles.desactivar_mecanismo("AZUL", seguras))
        self.assertFalse(puzles.desactivar_mecanismo("roja", seguras))


if __name__ == '__main__':
    unittest.main()
