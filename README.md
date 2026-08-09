# Atari Pong

Proyecto académico para analizar, diseñar e implementar una versión del videojuego **Atari Pong**, aplicando conceptos de programación, estructuras lógicas, estructuras repetitivas y organización del código.

## 1. Tecnologías utilizadas

- **Lenguaje:** Python
- **Librería:** Pygame
- **IDE recomendado:** Visual Studio Code, PyCharm o cualquier editor compatible con Python
- **Control de versiones:** Git y GitHub

## 2. Objetivo de esta primera versión

La primera versión corresponde al inicio del desarrollo del software. Se implementa:

- Inicialización de Pygame.
- Configuración de la ventana.
- Pantalla principal.
- Menú de navegación.
- Selección entre las opciones **JUGAR** y **SALIR**.
- Navegación mediante flechas o teclas W/S.
- Selección mediante Enter o Espacio.
- Bucle principal del programa.
- Condicionales para controlar las acciones del usuario.
- Separación del código en archivos para facilitar su mantenimiento.

> Nota: en esta etapa el modo de juego todavía no contiene las paletas, pelota ni marcador. La opción JUGAR muestra una pantalla temporal para demostrar que la selección del menú funciona.

## 3. Estructura del proyecto

```text
atari-pong/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── src/
│   ├── main.py
│   ├── menu.py
│   └── config.py
│
├── diagrams/
│   ├── flujo_general.png
│   └── flujo_menu.png
│
└── docs/
    └── evidencias/
```

## 4. Instalación

### Clonar el repositorio

Después de crear el repositorio en GitHub:

```bash
git clone URL_DE_TU_REPOSITORIO
cd atari-pong
```

### Crear un entorno virtual (recomendado)

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Instalar Pygame

```bash
pip install -r requirements.txt
```

## 5. Ejecución

Desde la carpeta raíz:

```bash
python src/main.py
```

Si tu sistema utiliza `python3`:

```bash
python3 src/main.py
```

## 6. Controles

| Tecla | Función |
|---|---|
| Flecha arriba / W | Subir en el menú |
| Flecha abajo / S | Bajar en el menú |
| Enter / Espacio | Seleccionar |
| Cerrar ventana | Salir del programa |
| Escape | Regresar desde la pantalla temporal |

## 7. Relación con los conceptos de clase

### Condicionales

En `menu.py` se utilizan estructuras `if` para determinar qué tecla presionó el usuario y qué acción debe ejecutarse.

Ejemplo:

```python
if event.key in (pygame.K_UP, pygame.K_w):
    self.selected = (self.selected - 1) % len(self.options)
```

También se utilizan condiciones para diferenciar entre **JUGAR** y **SALIR**.

### Bucles

El programa utiliza un ciclo `while` para mantener activo el menú y un ciclo `for` para revisar los eventos generados por Pygame.

```python
while running:
    for event in pygame.event.get():
        ...
```

### Organización

El código se divide en tres archivos:

- `main.py`: controla el flujo principal.
- `menu.py`: contiene la lógica y representación del menú.
- `config.py`: centraliza las constantes de configuración.

Esta organización permite agregar posteriormente la lógica del juego sin concentrar todo el código en un solo archivo.

## 8. Diagramas de flujo

Los diagramas incluidos en `diagrams/` representan:

1. **Flujo general:** inicio, inicialización, menú, selección y finalización.
2. **Flujo del menú:** navegación, selección y retorno de acciones.

Estos diagramas sirven como referencia para relacionar el diseño lógico con la implementación.

## 9. Próximas etapas

### Paso 1

- [x] Configuración inicial del proyecto.
- [x] Preparación del entorno.
- [x] Pantalla y menú.
- [x] Estructura inicial del código.
- [x] Diagramas de flujo.
- [ ] Crear y publicar repositorio de GitHub.
- [ ] Grabar video explicativo del avance.

### Paso 2

- [ ] Crear las paletas.
- [ ] Implementar movimiento de los jugadores.
- [ ] Crear la pelota.
- [ ] Implementar movimiento de la pelota.
- [ ] Implementar colisiones.
- [ ] Implementar marcador.
- [ ] Implementar condiciones de victoria.
- [ ] Realizar pruebas.
- [ ] Grabar video demostrativo.

## 10. Autor

**Estudiante:** [Tu nombre]  
**Asignatura:** [Nombre de la asignatura]  
**Docente:** [Nombre del docente]  
**Institución:** [Nombre de la institución]  
**Fecha:** [Fecha de entrega]
