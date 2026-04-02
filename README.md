# Lista de Tareas - Aplicación GUI con Tkinter SEMANA 16(MEJORADA)
---
## Descripción

Esta aplicación es una lista de tareas (To-Do List) desarrollada en Python utilizando Tkinter. Permite al usuario gestionar sus tareas diarias de forma interactiva, incorporando tanto el uso del mouse como atajos de teclado para mejorar la experiencia de uso.

## Funcionalidades

* ✅ Añadir nuevas tareas
* ✔️ Marcar tareas como completadas
* ❌ Eliminar tareas
* 🎯 Mostrar estado de tareas como `[Hecho]`

## Atajos de Teclado

* Enter → Añadir tarea
* C → Marcar tarea como completada
* Delete / Backspace → Eliminar tarea
* Escape → Cerrar la aplicación

##  Interfaz Gráfica

La aplicación incluye:

* Campo de entrada (Entry)
* Botones de acción
* Lista de tareas (Listbox)

##  Ejecución

### Ejecutar desde Python:

```
python main.py
```

### Ejecutar como programa:

Abrir el archivo:

```
dist/ListaTareas.exe
```

##  Empaquetado

El ejecutable fue generado con:

```
pyinstaller --noconsole --onefile --name ListaTareas main.py
```

##  Autor

Proyecto desarrollado por Jenny Manzano

## Nota Importante

El archivo ejecutable (ListaTareas.exe) no puede ejecutarse directamente desde Visual Studio Code, ya que el editor intenta abrirlo como si fuera un archivo de texto (archivo binario).

- Forma correcta de ejecutar

Para ejecutar la aplicación correctamente:

1. Ir a la carpeta dist/ desde el explorador de archivos de Windows.
2. Hacer doble clic en ListaTareas.exe.

O desde la terminal:

cd dist
.\ListaTareas.exe

De esta forma se abrirá la interfaz gráfica correctamente.
