"""
Aplicativo de escritorio que permite importar archivos Excel.

@author Stiven Muñoz Murillo
@version 01/06/2020
"""

from tkinter import Tk, messagebox, filedialog, Label, Canvas, Button
from controllers.excelController import procesar_excel


# App de Escritorio.
tk = Tk()


# Función usada por el App, para pedir los archivos.
def get_excel():
    import_file_path = filedialog.askopenfilename(
        initialdir="assets", filetypes=(("excel files", ["*.xls", "*.xlsx"]), ("all files", "*.*")))

    if not import_file_path:
        print("Seleccione un archivo, por favor.")
    else:
        procesar_excel(import_file_path)


# Acción del boton de salida de la App.
def exit_tk():
    MsgBox = messagebox.askquestion(
        'Salir del Aplicativo', '¿Realmente desea salir?', icon='warning')
    if MsgBox == 'yes':
        tk.destroy()
        print("Adiós.")


# Invoco la App de Escritorio.
if __name__ == '__main__':
    tk.title("Lector de Archivos Excel")

    canvas = Canvas(tk, width=300, height=300,
                    bg='lightsteelblue2', relief='raised')
    canvas.pack()

    label = Label(tk, text='Almacenar Excel en MongoDB', bg='lightsteelblue2')
    label.config(font=('helvetica', 14))
    canvas.create_window(150, 60, window=label)

    btn_browse = Button(text='Importar Excel', command=get_excel,
                        bg='green', fg='white', font=('helvetica', 12, 'bold'))

    canvas.create_window(150, 150, window=btn_browse)

    btn_exit = Button(tk, text='Salir', command=exit_tk,
                      bg='brown', fg='white', font=('helvetica', 12, 'bold'))
    canvas.create_window(150, 230, window=btn_exit)

    tk.mainloop()
