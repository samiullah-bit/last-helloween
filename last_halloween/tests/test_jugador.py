import unittest
import os

if os.environ.get("TEST_SOLUCION") == "1":
    from solucion_profesor import jugador as mod_jugador
else:
    from modulos import jugador as mod_jugador


class TestJugador(unittest.TestCase):

    def test_creacion_arquetipos(self):
        """Verifica la inicialización de los arquetipos y sus inventarios iniciales."""
        detective = mod_jugador.crear_jugador("Holmes", "detective")
        self.assertEqual(detective["nombre"], "Holmes")
        self.assertEqual(detective["vida_max"], 110)
        self.assertEqual(detective["cordura_max"], 90)
        self.assertIn("linterna", detective["inventario"])
        self.assertEqual(detective["estado_mental"], "ESTABLE")

        ocultista = mod_jugador.crear_jugador("Crowley", "ocultista")
        self.assertEqual(ocultista["vida_max"], 85)
        self.assertEqual(ocultista["cordura_max"], 120)
        self.assertIn("amuleto", ocultista["inventario"])

        medico = mod_jugador.crear_jugador("Watson", "medico")
        self.assertEqual(medico["vida_max"], 100)
        self.assertEqual(medico["cordura_max"], 100)

        desconocido = mod_jugador.crear_jugador("Nadie", "guerrero")
        self.assertEqual(desconocido["arquetipo"], "detective")

    def test_estados_mentales(self):
        """Verifica los 4 umbrales psicológicos del personaje."""
        self.assertEqual(mod_jugador.calcular_estado_mental(cordura=80, vida=90), "ESTABLE")
        self.assertEqual(mod_jugador.calcular_estado_mental(cordura=60, vida=80), "INQUIETO")
        self.assertEqual(mod_jugador.calcular_estado_mental(cordura=30, vida=80), "PARANOICO")
        self.assertEqual(mod_jugador.calcular_estado_mental(cordura=40, vida=25), "PARANOICO")
        self.assertEqual(mod_jugador.calcular_estado_mental(cordura=0, vida=100), "CATATONICO")
        self.assertEqual(mod_jugador.calcular_estado_mental(cordura=100, vida=0), "CATATONICO")

    def test_modificar_vida_acotada(self):
        """Comprueba que la vida nunca sobrepase vida_max ni caiga bajo 0."""
        p = mod_jugador.crear_jugador("Test", "detective")
        mod_jugador.modificar_vida(p, 50)
        self.assertEqual(p["vida"], p["vida_max"])
        mod_jugador.modificar_vida(p, -500)
        self.assertEqual(p["vida"], 0)
        self.assertEqual(p["estado_mental"], "CATATONICO")

    def test_modificar_cordura_luz_y_hora_bruja(self):
        """Comprueba amortiguación por linterna y agravamiento en turnos múltiplos de 3."""
        p = mod_jugador.crear_jugador("Test", "detective")
        p["turno"] = 1
        p["cordura"] = 90
        # Pérdida normal
        mod_jugador.modificar_cordura(p, -20, tiene_luz=False)
        self.assertEqual(p["cordura"], 70)

        # Con fuente de luz activa, -20 se reduce a la mitad (-10)
        p["cordura"] = 90
        mod_jugador.modificar_cordura(p, -20, tiene_luz=True)
        self.assertEqual(p["cordura"], 80)

        # En turno 3 (Hora Bruja) sin luz: -20 se convierte en -24
        p["turno"] = 3
        p["cordura"] = 90
        mod_jugador.modificar_cordura(p, -20, tiene_luz=False)
        self.assertEqual(p["cordura"], 66)

    def test_gestion_inventario_limite_y_duplicados(self):
        """Comprueba capacidad máxima (4) y bloqueo de duplicados."""
        p = mod_jugador.crear_jugador("Test", "detective")
        # Detective ya tiene 2 items: ["linterna", "cuaderno"]
        self.assertTrue(mod_jugador.agregar_item(p, "pocion"))
        self.assertTrue(mod_jugador.agregar_item(p, "llave"))
        # Mochila llena (4/4)
        self.assertFalse(mod_jugador.agregar_item(p, "reliquia"))
        # No duplicados
        self.assertFalse(mod_jugador.agregar_item(p, "linterna"))
        # Eliminar
        self.assertTrue(mod_jugador.eliminar_item(p, "llave"))
        self.assertFalse(mod_jugador.tiene_item(p, "llave"))

    def test_usar_consumibles(self):
        """Comprueba el consumo de botiquín, amuleto y tónicos."""
        p = mod_jugador.crear_jugador("Test", "medico")
        p["vida"] = 50
        p["cordura"] = 50
        # Médico tiene "botiquin"
        msg = mod_jugador.usar_item(p, "botiquin")
        self.assertEqual(p["vida"], 85)
        self.assertFalse(mod_jugador.tiene_item(p, "botiquin"))

    def test_esta_vivo_y_formato(self):
        """Verifica la condición de vida (vida > 0 y cordura > 0) y el string de estado."""
        p = mod_jugador.crear_jugador("Test", "detective")
        self.assertTrue(mod_jugador.esta_vivo(p))
        p["cordura"] = 0
        self.assertFalse(mod_jugador.esta_vivo(p))
        estado_str = mod_jugador.obtener_estado_formateado(p)
        self.assertIn("Test", estado_str)
        self.assertIn("CATATONICO", estado_str)


if __name__ == '__main__':
    unittest.main()
