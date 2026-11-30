# 🎬 Convertidor de Proyectos Premiere (Premiere Project Downgrader)

Una herramienta de escritorio **100% offline** que permite abrir proyectos de Adobe Premiere Pro (`.prproj`) creados en versiones recientes en versiones anteriores del programa. 

Esta aplicación está inspirada en herramientas web como *joshcluderay.com* y ha sido desarrollada en Python con una interfaz gráfica (GUI) nativa, ligera y fácil de usar.

---

## ✨ Características

*   **Interfaz Gráfica Amigable**: Diseño limpio y en español, similar a las herramientas web modernas.
*   **Funcionamiento 100% Offline**: No requiere conexión a internet. Tus archivos no salen de tu computadora.
*   **No destructivo**: Nunca modifica el archivo original. Crea una copia nueva con el sufijo `_DOWNGRADED` en el mismo directorio.
*   **Acceso Rápido**: Al finalizar, muestra un mensaje con la ruta del archivo y un botón para abrir la carpeta contenedora con un solo clic.
*   **Multiplataforma**: Funciona en Windows, macOS y Linux (ejecutando el script de Python).

---

## 🛠️ ¿Cómo funciona internamente?

Un archivo `.prproj` no es más que un archivo **XML** comprimido con el algoritmo **GZIP**. 
Dentro del XML, existe una etiqueta llamada `<Project>` que contiene un atributo `Version="XX"` (donde XX es el número de la versión de Premiere que lo creó).

Premiere bloquea la apertura si detecta que el archivo fue creado en una versión superior. Esta herramienta realiza el siguiente proceso:
1. Descomprime el archivo `.prproj` en memoria.
2. Busca la etiqueta `<Project ... Version="XX">` usando expresiones regulares.
3. Cambia el valor de la versión a `"1"`.
4. Vuelve a comprimir el XML y lo guarda como un nuevo archivo `.prproj`.

---
## Vista previa 🖥️
![Modo Escritorio](Preview.png)


---

## 🚀 Requisitos (Ejecutar desde el código fuente)

Si deseas ejecutar la aplicación desde el código fuente, necesitas:
*   **Python 3.10.8** o superior.
*   No se requieren librerías externas (todo usa la librería estándar de Python: `tkinter`, `gzip`, `re`, `os`, `subprocess`).

### Instrucciones de uso (Python)
1. Clona este repositorio o descarga el archivo `downgrader_es.py`.
2. Abre una terminal en la carpeta del archivo.
3. Ejecuta:
   ```bash
   python downgrader.py
   ```

### Instala PyInstaller:

   ```bash
   pip install pyinstaller
   ```

### Ejecuta el siguiente comando en la carpeta de tu proyecto:

   ```bash
   pyinstaller --onefile --noconsole --name "DowngraderPremiere" downgrader_es.py
   (Opcional: Si tienes un icono, agrega --icon="tu_icono.ico" al comando).
   ```
Busca tu ejecutable en la carpeta dist/. El archivo DowngraderPremiere.exe es totalmente portable y funciona en cualquier PC con Windows.

### ⚠️ Advertencias y Limitaciones
Pérdida de efectos: Como se menciona en la herramienta original, este es un "truco". Al abrir un proyecto en una versión anterior, algunos filtros, efectos o transiciones que no existían en esa versión anterior podrían perderse o comportarse de forma extraña.

Falsos Positivos de Antivirus: Los ejecutables creados con PyInstaller a veces son detectados erróneamente como virus por Windows Defender (debido a la forma en que se empaquetan). Si esto sucede, agrega el archivo a las exclusiones de tu antivirus.

Proyectos dañados: Asegúrate de usar archivos .prproj válidos. Si el archivo no es un gzip válido, la herramienta mostrará un error.


## ⬇️ Descargar

**[📥 Descargar (v1.0)](https://github.com/TotirDeloper/downgrade_premiere/releases/tag/v1.0)**

*   **Tamaño:** ~9 MB 
*   **No requiere instalación** (Portable)

> ⚠️ **Nota importante sobre la seguridad:**
> Esta versión compilada (`.exe`) **no requiere tener Python instalado** para funcionar. 
> 
> Sin embargo, si eres una persona precavida, **se recomienda utilizar la versión NO compilada (`downgrader.py`)**, que te permite leer el código y compilarlo tú mismo para tu mayor tranquilidad.

*(Para ejecutar la versión en Python, solo necesitas tener Python 3.10 o superior y ejecutar `python downgrader.py` en la consola).*



### 📄 Licencia
Este proyecto es de código abierto y está disponible bajo la licencia MIT. Puedes usarlo, modificarlo y distribuirlo libremente.

Hecho con ❤️ para la comunidad de editores de video.
