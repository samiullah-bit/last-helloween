# 🎃 PRÁCTICA PUNTUABLE ESPECIAL: EL ÚLTIMO HALLOWEEN
## *La Víspera Olvidada: El Misterio de la Mansión del Cuervo*

**Ciclo Formativo:** 1º de Desarrollo de Aplicaciones Web (DAW)
**Carga de Trabajo Estimada:** 18 - 20 horas  
**Modalidad:** Individual  (sin IA)

---

```
  _               ____  _____   _   _     _     _     _     _____  _     _ _____ _____ _   _ 
 | |        /\   / ___||_   _| | | | |   / \   | |   | |   | ()  || |   | | ____| ____| \ | |
 | |       /  \  \___ \  | |   | |_| |  / ^ \  | |   | |   | ()  || | _ | |  _| |  _| |  \| |
 | |___   / /\ \  ___) | | |   |  _  | / / \ \ | |___| |___| ()  || |/ \| | |___| |___| |\  |
 |_____| /_/  \_\|____/  |_|   |_| |_|/_/   \_\|_____|_____|\____/ |__/ \__|_____|_____|_| \_|
                                                                                            
                   E L   E N I G M A   D E L   C U E R V O   ( 1 9 2 4 )
```

---

## 1. 🕯️ Introducción y Contexto Narrativo

Noviembre toca a su fin y los vientos helados anuncian el solsticio. Sin embargo, en el desvío de la colina que domina el valle, el calendario parece haberse congelado: la niebla de la noche de Halloween jamás se disipó sobre la **Mansión del Cuervo**. 

Cuentan las crónicas que hace exactamente un siglo, durante la víspera de Todos los Santos de 1924, el doctor y alquimista Alistair Raven selló las puertas del caserón tras un experimento que quebrantó el velo entre realidades. Nadie ha logrado entrar y salir con vida desde entonces.

Encarnas a un investigador que ha decidido adentrarse en la propiedad para romper el sello ritual antes de que termine noviembre. Nada más cruzar el cancel de hierro forjado, la verja se cierra a tus espaldas. Tienes doce turnos de exploración antes de que la medianoche perpetua consuma tu mente y tu cuerpo.

Tu misión consiste en **programar el motor narrativo, la gestión de inventario y estados psicológicos, los acertijos mecánicos y el sistema de enfrentamientos por turnos**. Desarrollarás tu código estructurado en módulos independientes, garantizando robustez mediante manejo de excepciones y pruebas unitarias.

---

## 2. 🎯 Resultados de Aprendizaje y Criterios de Evaluación

Esta práctica evalúa los Resultados de Aprendizaje mediante la siguiente ponderación:

| Criterio | Descripción | Puntuación |
| :--- | :--- | :---: |
| **CE 1** | **Escribe programas simples:** Modularización adecuada en 5 ficheros, ausencia de efectos laterales al importar, inicialización limpia del juego y ejecución autónoma fluida de `main.py`. | **2.0 pts** |
| **CE 2** | **Utiliza parámetros en la llamada a funciones:** Definición rigurosa de parámetros posicionales y opcionales, retornos explícitos con tipos adecuados (`int`, `str`, `bool`, `dict`, `tuple`), mutación controlada de diccionarios y prohibición de variables globales mutables. | **2.0 pts** |
| **CE 3** | **Crea programas ejecutables usando estructuras de control:** Dominio de bifurcaciones condicionales (`if-elif-else`), bucles determinados (`for`) e indeterminados (`while`), algoritmos de búsqueda y combinatoria sin bloqueos infinitos. | **2.5 pts** |
| **CE 4** | **Comenta y documenta el código:** Inclusión de *docstrings* (PEP 257) en todos los módulos y funciones indicando propósito, parámetros y retorno; comentarios oportunos en algoritmos no triviales. | **1.5 pts** |
| **CE 5** | **Sentencias robustas y sintaxis del lenguaje:** Manejo seguro de excepciones con `try-except ValueError`, uso idiomático de colecciones (`list`, `dict`), cumplimiento de la guía de estilo PEP 8 y superación de la batería de pruebas. | **2.0 pts** |
| **TOTAL** | | **10.0 pts** |

---

## 3. 🎮 Gamificación Extra: El Motor "Supervitaminado"

Tu proyecto debe funcionar en **dos modalidades complementarias**:

1. **Modo Autónomo (Tu Juego Base):**  
   Al ejecutar `python3 main.py`, tu aventura debe jugarse íntegramente en consola estándar utilizando únicamente tu lógica y tus módulos.
2. **Modo Supervitaminado (Entorno Gráfico y Motivacional):**  
   El equipo docente ha preparado la carpeta `motor_supervitaminado/` (la cual **no debes modificar**). Si has programado tus funciones respetando fielmente los nombres, parámetros y tipos de retorno especificados, podrás ejecutar:
   ```bash
   python3 motor_supervitaminado/super_game.py
   ```
   ¡Y tu propio código cobrará vida con un entorno inmersivo tipo aventura gráfica retro!
   * Ilustraciones góticas en **arte ASCII** de cada criatura y estancia.
   * Paleta cromática ANSI y **animación de máquina de escribir**.
   * **Barras HUD interactivas** de Vitalidad y Cordura con colores dinámicos.
   * **Distorsión paranoica en tiempo real**: cuando la cordura de tu personaje cae en estado *Paranoico* o *Catatónico*, los textos del entorno tiemblan y se distorsionan psicológicamente.
   * **Sistema de 10 Logros desbloqueables** que premian tu pericia y curiosidad.

> ⚠️ **REGLA DE INTEGRIDAD:** No modifiques ningún archivo dentro de las carpetas `motor_supervitaminado/` ni `tests/`. Toda tu solución debe residir en `modulos/` y en `main.py`.

---

## 4. 🗂️ Arquitectura del Repositorio

El proyecto se estructura de la siguiente manera:

```text
last_halloween/
├── README.md                      # Enunciado y especificación técnica (este documento)
├── GUIA_DOCENTE.md                # Guía curricular y criterios pedagógicos
├── main.py                        # Punto de entrada de tu juego autónomo
├── ejecutar_pruebas.py            # Batería de pruebas unitarias automatizadas
├── modulos/                       # PAQUETE DONDE DEBES PROGRAMAR TU SOLUCIÓN:
│   ├── __init__.py
│   ├── utils.py                   # E/S segura, excepciones, azar determinista y dados
│   ├── jugador.py                 # Ficha de personaje (dict), inventario (list) y psique
│   ├── puzles.py                  # Aritmética modular, caja fuerte y acertijos
│   ├── combate.py                 # Combate por turnos RPG, debilidades y dados
│   └── narrativa.py               # Grafo de estancias, decisiones y evaluación de finales
├── motor_supervitaminado/         # [NO TOCAR] Capa visual y logros (gamificación)
│   ├── __init__.py
│   ├── super_game.py              # Launcher enriquecido
│   ├── interfaz.py                # Renderizado ANSI, HUD y distorsión paranoica
│   ├── arte_ascii.py              # Galería de ilustraciones temáticas
│   └── logros.py                  # Sistema de trofeos de Halloween
└── tests/                         # [NO TOCAR] Pruebas unitarias de autocomprobación
    ├── __init__.py
    ├── test_utils.py
    ├── test_jugador.py
    ├── test_puzles.py
    ├── test_combate.py
    └── test_narrativa.py
```

---

## 5. 📋 Especificación Contractual de los Módulos

### 5.1. Módulo `modulos/utils.py` (Entrada/Salida, Excepciones y Azar)

* **`leer_entero(mensaje: str, minimo: int, maximo: int) -> int`**  
  Solicita un número entero mostrando el rango permitido. Captura `ValueError` mediante `try-except` si la entrada contiene caracteres no numéricos o espacios vacíos. Insiste en bucle hasta que el usuario introduzca un entero dentro de `[minimo, maximo]`.
* **`leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str`**  
  Lee una cadena limpiando espacios externos (`.strip()`) y pasándola a minúsculas (`.lower()`). Si `permitir_vacio` es `False`, repite la petición si la cadena queda vacía. Si se proporciona `opciones_validas` (ej: `["norte", "sur"]`), verifica que pertenezca a la lista.
* **`tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int`**  
  Simula el lanzamiento de dados devolviendo la suma total.  
  * Si `valor_forzado` no es `None`, devuelve directamente dicho valor (facilita pruebas deterministas).  
  * Si `caras < 2`, asegura al menos 2 caras. Si `cantidad <= 0`, devuelve 0.
* **`comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool`**  
  Determina si un evento con probabilidad `porcentaje` (0 a 100) ocurre.  
  * Si `porcentaje <= 0` retorna `False`; si `porcentaje >= 100` retorna `True`.  
  * Si `valor_azar` no es `None`, se utiliza dicho entero (entre 1 y 100) en lugar de llamar a `random.randint(1, 100)`. Retorna `True` si `valor_azar <= porcentaje`.

---

### 5.2. Módulo `modulos/jugador.py` (Ficha, Inventario y Psique)

El personaje se representa con un diccionario de datos mutable con las claves:  
`"nombre"` (`str`), `"arquetipo"` (`str`), `"vida"` (`int`), `"vida_max"` (`int`), `"cordura"` (`int`), `"cordura_max"` (`int`), `"estado_mental"` (`str`), `"inventario"` (`list` de `str`), `"turno"` (`int`), `"reliquias"` (`int`), `"habitacion_actual"` (`str`).

* **Arquetipos:**  
  * `"detective"`: `vida_max`: 110, `cordura_max`: 90, inventario: `["linterna", "cuaderno"]`.  
  * `"ocultista"`: `vida_max`: 85, `cordura_max`: 120, inventario: `["amuleto", "vela_negra"]`.  
  * `"medico"`: `vida_max`: 100, `cordura_max`: 100, inventario: `["botiquin", "bisturi"]`.  
  *(Cualquier otro arquetipo se inicializa como `"detective"`).*
* **Estados Mentales (`calcular_estado_mental(cordura: int, vida: int) -> str`):**  
  * `"CATATONICO"`: Si `cordura <= 0` o `vida <= 0`.  
  * `"PARANOICO"`: Si no está catatónico y `cordura < 35`, o simultáneamente `cordura < 50` y `vida < 30`.  
  * `"INQUIETO"`: Si no cumple lo anterior y `cordura < 70` o `vida < 45`.  
  * `"ESTABLE"`: En cualquier otro caso.
* **Funciones del Módulo:**  
  * **`crear_jugador(nombre: str, arquetipo: str = "detective") -> dict`**  
    Inicializa el diccionario con turno en 1, reliquias en 0, habitación en `"vestibulo"` y estado mental calculado.
  * **`modificar_vida(jugador: dict, cantidad: int) -> int`**  
    Suma/resta vida acotando estrictamente en `[0, vida_max]`. Actualiza `estado_mental` y devuelve el nuevo valor.
  * **`modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int`**  
    Si `cantidad < 0` (pérdida mental):  
    1. Si `tiene_luz` es `True`, la pérdida se reduce a la mitad entera truncada hacia cero (`int(cantidad / 2)`).  
    2. Si `jugador["turno"]` es múltiplo de 3 (*la Hora Bruja*), la pérdida se agrava con 4 puntos de daño psíquico adicionales.  
    Acota la cordura en `[0, cordura_max]`, actualiza `estado_mental` y devuelve el nuevo valor.
  * **`agregar_item(jugador: dict, item: str, limite: int = 4) -> bool`**  
    Limpia el nombre a minúsculas. Si `len(inventario) < limite`, el ítem no está ya en la mochila y no es vacío, lo añade y retorna `True`; en caso contrario retorna `False`.
  * **`eliminar_item(jugador: dict, item: str) -> bool`**  
    Retira el ítem si existe en la mochila y retorna `True`; si no está, retorna `False`.
  * **`tiene_item(jugador: dict, item: str) -> bool`**  
    Retorna `True` si el ítem (en minúsculas) se encuentra en el inventario.
  * **`usar_item(jugador: dict, item: str) -> str`**  
    Aplica el beneficio de consumibles y lo retira de la mochila:  
    * `"botiquin"`: +35 Vida.  
    * `"amuleto"`: +30 Cordura.  
    * `"vela_negra"`: +20 Cordura y +15 Vida.  
    * `"tonico"`: +20 Vida y +15 Cordura.  
    Si el objeto no está o no es consumible, devuelve un mensaje de error sin consumirlo.
  * **`esta_vivo(jugador: dict) -> bool`**  
    Retorna `True` si y solo si `vida > 0` y `cordura > 0`.
  * **`obtener_estado_formateado(jugador: dict) -> str`**  
    Devuelve un panel textual multilínea listo para imprimir por consola con el estado y los objetos.

---

### 5.3. Módulo `modulos/puzles.py` (Aritmética y Deducción)

* **`calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int`**  
  En un reloj de 12 horas (marcado de 1 a 12, sin hora 0), calcula la hora tras sumar `horas_a_sumar`.  
  *Fórmula de base 1:* `((hora_actual - 1 + horas_a_sumar) % 12) + 1`.
* **`evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple`**  
  Compara dos cadenas numéricas de la misma longitud y retorna `(aciertos_posicion, aciertos_fuera_posicion)`.  
  * `aciertos_posicion`: dígitos idénticos en la misma posición exacta.  
  * `aciertos_fuera_posicion`: dígitos que aparecen en el código secreto pero en otra posición, **sin duplicar conteos** si hay dígitos repetidos.  
  * Si las longitudes difieren, devuelve `(0, 0)`.
* **`evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str`**  
  Compara dos números enteros de tres dígitos (100–999):  
  * Coinciden: `"EXACTO"`.  
  * Diferencia $\le 15$: `"ARDIENDO_MAYOR"` (si secreto > intento) o `"ARDIENDO_MENOR"` (si secreto < intento).  
  * Diferencia $> 15$: `"FRIO_MAYOR"` (si secreto > intento) o `"FRIO_MENOR"` (si secreto < intento).
* **`verificar_palabra_clave(intento: str, solucion: str) -> bool`**  
  Comprueba si el intento coincide con la palabra solución ignorando mayúsculas y espacios externos.
* **`desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool`**  
  Retorna `True` si la opción seleccionada (en minúsculas) está dentro de `opciones_seguras`.

---

### 5.4. Módulo `modulos/combate.py` (Enfrentamientos por Turnos)

* **Bestiario:**  
  * `"cuervo_sombrio"`: Vida 40, Ataque [6, 12], Debilidad `"linterna"`, Huida 50%.  
  * `"espectro"`: Vida 55, Ataque [8, 16], Debilidad `"vela_negra"`, Huida 35%.  
  * `"doctor_plaga"`: Vida 75, Ataque [12, 20], Debilidad `"amuleto"`, Huida 20%.  
  * `"dama_del_velo"`: Vida 95, Ataque [15, 25], Debilidad `"bisturi"`, Huida 10%.
* **Funciones:**  
  * **`crear_monstruo(tipo: str) -> dict`**: Devuelve los datos de la criatura. Si no existe, genera `"cuervo_sombrio"`.  
  * **`calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple`**:  
    Daño base: 2 dados de 6 caras (2 a 12). Si el jugador porta la debilidad del monstruo en su inventario, suma +10 de daño crítico. Retorna `(dano_total, es_critico)`.  
  * **`calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int`**:  
    Genera un daño aleatorio entre `ataque_min` y `ataque_max`.  
  * **`resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict`**:  
    Procesa un turno:  
    * `"huir"`: Evalúa la tirada contra `probabilidad_huida`. Si falla, el monstruo ataca.  
    * `"atacar"`: El jugador golpea. Si la vida del enemigo cae a 0 o menos, es derrotado y no contraataca. Si sobrevive, contrataca.  
    * `"calmarse"`: Recupera 15 de cordura; el monstruo ataca pero su daño se divide a la mitad entera (`dano // 2`).  
    * `"usar_item"`: Aplica el efecto del objeto; el monstruo contrataca normalmente.  
    Retorna un diccionario con: `huida_exitosa`, `dano_monstruo_recibido`, `dano_jugador_recibido`, `cordura_cambio`, `monstruo_derrotado`, `mensaje`.

---

### 5.5. Módulo `modulos/narrativa.py` (Estancias y Finales)

Grafo de exploración con al menos 6 estancias: `"vestibulo"`, `"biblioteca"`, `"botica"`, `"sotano"`, `"capilla"`, `"desvan_ritual"`. Cada avance entre salas incrementa `jugador["turno"] += 1`.

* **`determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple`**  
  Evalúa el desenlace y retorna `(codigo_final, descripcion)` según prioridad:  
  1. `"colapso_fisico"`: Si `jugador["vida"] <= 0`.  
  2. `"locura_eterna"`: Si `jugador["vida"] > 0` pero `jugador["cordura"] <= 0`.  
  3. `"pacto_sombrio"`: Si `pacto_aceptado` es `True`.  
  4. `"victoria_legendaria"`: Vivo, `escapo_con_exito == True`, `reliquias >= 2`, y tanto vida como cordura son $\ge 50$.  
  5. `"victoria_agonica"`: Vivo, escapó con al menos 1 reliquia, pero vida o cordura $< 50$.  
  6. `"huida_cobarde"`: Vivo, escapó sin ninguna reliquia (`reliquias == 0`).  
  7. `"atrapado_en_la_niebla"`: Si `turno > 12` o no logró escapar.

---

## 6. 🧪 Autocomprobación y Batería de Pruebas

Para comprobar tu avance en cualquier momento:
```bash
python3 ejecutar_pruebas.py
```
El script ejecutará las **30 pruebas unitarias** organizadas por módulo e imprimirá un informe detallado con tu puntuación acumulada.

---

## 7. 🚀 Cómo Lanzar el Juego

* **Tu juego autónomo en terminal:**
  ```bash
  python3 main.py
  ```
* **Tu juego supervitaminado (¡Gamificación activada!):**
  ```bash
  python3 motor_supervitaminado/super_game.py
  ```

¡Que tu pulso no tiemble y logres romper la maldición del Cuervo antes del alba! 🎃🕯️
