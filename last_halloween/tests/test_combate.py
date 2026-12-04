import unittest
import os

if os.environ.get("TEST_SOLUCION") == "1":
    from solucion_profesor import combate
    from solucion_profesor import jugador as mod_jugador
else:
    from modulos import combate
    from modulos import jugador as mod_jugador


class TestCombate(unittest.TestCase):

    def test_creacion_monstruos(self):
        """Verifica los atributos base del bestiario."""
        cuervo = combate.crear_monstruo("cuervo_sombrio")
        self.assertEqual(cuervo["vida"], 40)
        self.assertEqual(cuervo["debilidad"], "linterna")

        dama = combate.crear_monstruo("dama_del_velo")
        self.assertEqual(dama["vida"], 95)
        self.assertEqual(dama["debilidad"], "bisturi")

        defecto = combate.crear_monstruo("inexistente")
        self.assertEqual(defecto["nombre"], "cuervo_sombrio")

    def test_dano_jugador_con_y_sin_debilidad(self):
        """Comprueba el daño base y el bono crítico (+10) al portar la debilidad."""
        p = mod_jugador.crear_jugador("Test", "detective")
        m = combate.crear_monstruo("cuervo_sombrio")  # debilidad: "linterna"

        # Detective tiene "linterna" -> crítico activado
        dano, critico = combate.calcular_dano_jugador(p, m, dados_manuales=8)
        self.assertEqual(dano, 18)
        self.assertTrue(critico)

        # Si le quitamos la linterna -> daño normal
        mod_jugador.eliminar_item(p, "linterna")
        dano, critico = combate.calcular_dano_jugador(p, m, dados_manuales=8)
        self.assertEqual(dano, 8)
        self.assertFalse(critico)

    def test_dano_monstruo(self):
        """Verifica que el daño del monstruo respete los rangos o el dado manual."""
        m = combate.crear_monstruo("cuervo_sombrio")  # [6, 12]
        dano = combate.calcular_dano_monstruo(m, dado_manual=10)
        self.assertEqual(dano, 10)

    def test_turno_atacar_derrota_inmediata(self):
        """Si el jugador fulmina al enemigo, este no debe contraatacar."""
        p = mod_jugador.crear_jugador("Test", "detective")
        m = combate.crear_monstruo("cuervo_sombrio")
        m["vida"] = 5

        resultado = combate.resolver_turno_combate(
            p, m, accion="atacar", dano_jugador_manual=10, dano_monstruo_manual=10
        )
        self.assertTrue(resultado["monstruo_derrotado"])
        self.assertEqual(resultado["dano_monstruo_recibido"], 0)
        self.assertLessEqual(m["vida"], 0)

    def test_turno_huir_exitoso_y_fallido(self):
        """Comprueba resolución de huida según tirada de probabilidad."""
        p = mod_jugador.crear_jugador("Test", "detective")
        m = combate.crear_monstruo("cuervo_sombrio")  # huida 50%

        # Tirada 30 <= 50 -> huida exitosa sin daño
        res_exito = combate.resolver_turno_combate(p, m, accion="huir", tirada_huida=30)
        self.assertTrue(res_exito["huida_exitosa"])
        self.assertEqual(res_exito["dano_monstruo_recibido"], 0)

        # Tirada 80 > 50 -> huida fallida con contraataque
        res_fallo = combate.resolver_turno_combate(p, m, accion="huir", tirada_huida=80, dano_monstruo_manual=12)
        self.assertFalse(res_fallo["huida_exitosa"])
        self.assertEqual(res_fallo["dano_monstruo_recibido"], 12)


if __name__ == '__main__':
    unittest.main()
