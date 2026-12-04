import unittest
import os

if os.environ.get("TEST_SOLUCION") == "1":
    from solucion_profesor import narrativa
    from solucion_profesor import jugador as mod_jugador
else:
    from modulos import narrativa
    from modulos import jugador as mod_jugador


class TestNarrativa(unittest.TestCase):

    def test_final_colapso_fisico(self):
        """Vida <= 0 desencadena colapso físico."""
        p = mod_jugador.crear_jugador("Test", "detective")
        p["vida"] = 0
        cod, _ = narrativa.determinar_final(p, escapo_con_exito=False)
        self.assertEqual(cod, "colapso_fisico")

    def test_final_locura_eterna(self):
        """Vida > 0 pero Cordura <= 0 desencadena locura eterna."""
        p = mod_jugador.crear_jugador("Test", "detective")
        p["vida"] = 50
        p["cordura"] = 0
        cod, _ = narrativa.determinar_final(p, escapo_con_exito=True)
        self.assertEqual(cod, "locura_eterna")

    def test_final_pacto_sombrio(self):
        """Aceptar el pacto prohibido prevalece sobre la huida normal."""
        p = mod_jugador.crear_jugador("Test", "detective")
        p["vida"] = 80
        p["cordura"] = 80
        cod, _ = narrativa.determinar_final(p, escapo_con_exito=False, pacto_aceptado=True)
        self.assertEqual(cod, "pacto_sombrio")

    def test_final_victoria_legendaria(self):
        """Vivo, sano (>=50 vida y cordura), escapó y con al menos 2 reliquias."""
        p = mod_jugador.crear_jugador("Test", "detective")
        p["vida"] = 70
        p["cordura"] = 65
        p["reliquias"] = 2
        cod, _ = narrativa.determinar_final(p, escapo_con_exito=True)
        self.assertEqual(cod, "victoria_legendaria")

    def test_final_victoria_agonica(self):
        """Escapó con al menos 1 reliquia pero maltrecho (< 50 vida o cordura)."""
        p = mod_jugador.crear_jugador("Test", "detective")
        p["vida"] = 40
        p["cordura"] = 60
        p["reliquias"] = 1
        cod, _ = narrativa.determinar_final(p, escapo_con_exito=True)
        self.assertEqual(cod, "victoria_agonica")

    def test_final_huida_cobarde_y_atrapado(self):
        """Escapó sin reliquias (huida cobarde) o se quedó atrapado."""
        p = mod_jugador.crear_jugador("Test", "detective")
        p["reliquias"] = 0
        cod_huida, _ = narrativa.determinar_final(p, escapo_con_exito=True)
        self.assertEqual(cod_huida, "huida_cobarde")

        cod_atrapado, _ = narrativa.determinar_final(p, escapo_con_exito=False)
        self.assertEqual(cod_atrapado, "atrapado_en_la_niebla")


if __name__ == '__main__':
    unittest.main()
