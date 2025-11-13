# Proyecto: desktop-pyside-todo

Aplicación de escritorio sencilla de lista de tareas usando **PySide6** (Qt para Python).

## Requisitos

- Python 3.10+
- PySide6

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate  # Windows

pip install PySide6
```

## Cómo ejecutar

```bash
python main.py
```

Verás una ventana con una lista de tareas, un campo de texto y dos botones:

- **Añadir**: agrega el texto escrito como nueva tarea.
- **Eliminar seleccionada**: elimina la tarea actualmente seleccionada.

## Empaquetado (idea rápida)

Para crear un ejecutable de escritorio puedes probar con:

```bash
pip install pyinstaller
pyinstaller --noconsole --name pyside-todo main.py
```

El ejecutable aparecerá en la carpeta `dist/`.
