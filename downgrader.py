import tkinter as tk
from tkinter import filedialog, messagebox
import gzip
import re
import os
import subprocess
import platform

def open_folder(folder_path):
    """Abre la carpeta en el explorador de archivos del sistema operativo."""
    try:
        if platform.system() == "Windows":
            os.startfile(folder_path)
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", folder_path])
        else:  # Linux
            subprocess.Popen(["xdg-open", folder_path])
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo abrir la carpeta:\n{str(e)}")

class PremiereDowngraderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CONVERSOR DE PROYECTOS PREMIERE")
        self.root.geometry("600x420")
        self.root.configure(bg="#ffffff")
        
        # Fuente por defecto
        self.default_font = ("Segoe UI", 10)
        self.title_font = ("Segoe UI", 16, "bold")

        # --- Cabecera ---
        header_frame = tk.Frame(root, bg="#ffffff")
        header_frame.pack(pady=20)

        # Icono simulado (texto estilizado)
        icon_label = tk.Label(header_frame, text="Pr\nPROJ", bg="#4a1a5e", fg="white", 
                              font=("Arial", 12, "bold"), width=5, height=2, relief="flat")
        icon_label.pack(side=tk.LEFT, padx=(0, 15))

        title_label = tk.Label(header_frame, text="CONVERSOR DE PROYECTOS\nPREMIERE", 
                               font=self.title_font, bg="#ffffff", justify="left")
        title_label.pack(side=tk.LEFT)

        # --- Descripción ---
        desc_text = ("Sube un archivo de proyecto de Premiere (.prproj) y esta herramienta\n"
                     "lo convertirá instantáneamente para que se pueda abrir en cualquier\n"
                     "versión de Premiere.")
        desc_label = tk.Label(root, text=desc_text, font=self.default_font, 
                              bg="#ffffff", fg="#555555", justify="center")
        desc_label.pack(pady=(0, 20))

        # --- Zona de selección y conversión (Marco gris) ---
        main_frame = tk.Frame(root, bg="#ffffff", bd=2, relief="groove", padx=20, pady=20)
        main_frame.pack(padx=40, fill="x")

        # Selector de archivo
        file_frame = tk.Frame(main_frame, bg="#ffffff")
        file_frame.pack(pady=(0, 15))

        self.select_btn = tk.Button(file_frame, text="Seleccionar archivo", 
                                    command=self.select_file, font=self.default_font)
        self.select_btn.pack(side=tk.LEFT, padx=(0, 10))

        self.file_label = tk.Label(file_frame, text="Ningún archivo seleccionado", 
                                   font=self.default_font, bg="#ffffff", fg="#777777")
        self.file_label.pack(side=tk.LEFT)

        # Botón de Convertir
        self.convert_btn = tk.Button(main_frame, text="Convertir", command=self.convert_file,
                                     bg="#6a1b7a", fg="white", font=("Segoe UI", 12, "bold"),
                                     width=20, pady=5, state=tk.DISABLED,
                                     activebackground="#4a1a5e", activeforeground="white")
        self.convert_btn.pack(pady=(0, 15))

        # Texto de ayuda inferior
        help_label = tk.Label(main_frame, text="El archivo se guardará automáticamente al hacer clic en Convertir.", 
                              font=("Segoe UI", 9), bg="#ffffff", fg="#777777")
        help_label.pack()

        self.selected_filepath = None

    def select_file(self):
        filepath = filedialog.askopenfilename(
            title="Seleccionar Proyecto de Premiere",
            filetypes=[("Proyecto de Premiere", "*.prproj"), ("Todos los archivos", "*.*")]
        )
        if filepath:
            self.selected_filepath = filepath
            filename = os.path.basename(filepath)
            self.file_label.config(text=filename, fg="#000000")
            self.convert_btn.config(state=tk.NORMAL)

    def convert_file(self):
        if not self.selected_filepath:
            messagebox.showwarning("Advertencia", "Por favor, selecciona un archivo primero.")
            return

        try:
            # 1. Leer y descomprimir el archivo .prproj
            with gzip.open(self.selected_filepath, 'rb') as f_in:
                xml_content = f_in.read()

            # 2. Convertir a string para aplicar la expresión regular
            xml_str = xml_content.decode('utf-8')

            # 3. Modificar la versión usando regex
            pattern = r'(<Project[^>]*Version=")\d+(")'
            replacement = r'\g<1>1\g<2>'
            
            new_xml_str, num_subs = re.subn(pattern, replacement, xml_str)

            if num_subs == 0:
                messagebox.showerror("Error", "No se pudo encontrar la etiqueta de versión en el archivo. "
                                              "El archivo podría estar dañado o no ser un proyecto válido de Premiere.")
                return

            # 4. Recomprimir y guardar
            base, ext = os.path.splitext(self.selected_filepath)
            new_filename = f"{base}_DOWNGRADED{ext}"
            
            with gzip.open(new_filename, 'wb') as f_out:
                f_out.write(new_xml_str.encode('utf-8'))

            # 5. Mostrar ventana de éxito personalizada
            self.show_success_window(new_filename)
            
            # Resetear la interfaz
            self.file_label.config(text="Ningún archivo seleccionado", fg="#777777")
            self.convert_btn.config(state=tk.DISABLED)
            self.selected_filepath = None

        except gzip.BadGzipFile:
            messagebox.showerror("Error", "El archivo seleccionado no es un archivo gzip válido. "
                                          "Asegúrate de que sea un archivo .prproj.")
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error inesperado:\n{str(e)}")

    def show_success_window(self, filepath):
        """Muestra una ventana emergente con la ruta y un botón para abrir la carpeta."""
        folder_path = os.path.dirname(filepath)
        filename = os.path.basename(filepath)

        # Crear ventana Toplevel
        success_win = tk.Toplevel(self.root)
        success_win.title("Conversión Exitosa")
        success_win.geometry("500x220")
        success_win.configure(bg="#ffffff")
        success_win.transient(self.root) # Mantenerla al frente
        success_win.grab_set()           # Hacerla modal

        # Mensaje de éxito
        tk.Label(success_win, text="¡Archivo convertido exitosamente!", 
                 font=("Segoe UI", 14, "bold"), bg="#ffffff", fg="#2e7d32").pack(pady=(20, 10))
        
        # Nombre del archivo
        tk.Label(success_win, text=f"Guardado como: {filename}", 
                 font=("Segoe UI", 10), bg="#ffffff", fg="#333333").pack(pady=5)

        # Ruta de la carpeta
        tk.Label(success_win, text=f"Ubicación:\n{folder_path}", 
                 font=("Segoe UI", 9), bg="#ffffff", fg="#777777", wraplength=450).pack(pady=5)

        # Marco para botones
        btn_frame = tk.Frame(success_win, bg="#ffffff")
        btn_frame.pack(pady=15)

        # Botón para abrir la carpeta
        open_btn = tk.Button(btn_frame, text="📂 Abrir carpeta", 
                             command=lambda: open_folder(folder_path),
                             bg="#6a1b7a", fg="white", font=("Segoe UI", 10, "bold"),
                             padx=10, pady=5)
        open_btn.pack(side=tk.LEFT, padx=10)

        # Botón para cerrar
        close_btn = tk.Button(btn_frame, text="Cerrar", 
                              command=success_win.destroy,
                              font=("Segoe UI", 10), padx=10, pady=5)
        close_btn.pack(side=tk.LEFT, padx=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = PremiereDowngraderApp(root)
    root.mainloop()