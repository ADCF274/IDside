from tkinter import *
import subprocess
from tkinter import ttk, messagebox
import pymysql

class Borrar:
    def __init__ (self, ventana):
        def mostrar_bd():
            tabla_seleccionada = combobox_tablas.get()
            bd = pymysql.connect(
                host="localhost",
                user="root",
                passwd="",
                db="Proyecto"
            )
            cursor_sql = bd.cursor()
            consulta = "SELECT * FROM `{}`".format(tabla_seleccionada)
            cursor_sql.execute(consulta)
            resultado = cursor_sql.fetchall()
            bd.close()

            if resultado:
                for row in resultado:
                    tree.insert("", "end", values=row)

        def seleccionar_fila(event):
            item = tree.selection()[0]  # Obtener la fila seleccionada
            values = tree.item(item, "values")
            
            # Llenar el campo con el valor de ID de la fila seleccionada
            modelo_campo.delete(0, END)
            modelo_campo.insert(0, values[0])

        def eliminar_dato():
            modelo = modelo_campo.get()
            tabla_seleccionada = combobox_tablas.get()

            if not modelo:
                messagebox.showerror("Error", "Por favor, ingrese el Modelo a eliminar.")
                return
            
            
            bd = pymysql.connect(
                host="localhost",
                user="root",
                passwd="",
                db="Proyecto"
            )
            cursor_sql = bd.cursor()
            consulta = "SELECT * FROM `{}` WHERE modelo = %s".format(tabla_seleccionada)
            cursor_sql.execute(consulta, (modelo,))
            tabla = cursor_sql.fetchone()

            if not tabla:
                bd.close()
                messagebox.showerror("Error", f"El Producto con Modelo {modelo} no existe.")
                return
            
            respuesta = messagebox.askyesno("Confirmar", f"¿Estás seguro de que quieres eliminar el producto con modelo {modelo}?")
            
            if respuesta:
                consulta = "DELETE FROM `{}` WHERE modelo = %s".format(tabla_seleccionada)
                cursor_sql.execute(consulta, (modelo,))
                bd.commit()
                bd.close()
                
                # Actualizar la vista de la tabla
                for item in tree.get_children():
                    tree.delete(item)
                mostrar_bd()
                limpiar_campos()
                messagebox.showinfo("Información", f"Producto con Modelo {modelo} eliminado exitosamente")

        def limpiar_campos():
            modelo_campo.delete(0, END)

        self.catalogo = ventana
        self.catalogo.title("IDside")  
        self.catalogo.geometry("1030x700+125+0")  
        self.catalogo.iconbitmap("Pruebas/icono IDside.ico")  
        self.catalogo.resizable(0, 0) 

        label_SI = Label(self.catalogo, text="IDside", font=("Helvetica Neue", 35, "bold"))
        label_SI.place(x=500, y=0)

        # Crear un marco para el Treeview y el Scrollbar
        frame = Frame(self.catalogo)
        frame.place(x=20, y=100, width=990, height=410)

        # Crear el Treeview
        tree = ttk.Treeview(frame, columns=("Modelo", "Costo", "Tamaño", "Almacenamiento", "Procesador", "Batería", "Actualización"), show="headings")
        tree.heading("Modelo", text="Modelo")
        tree.heading("Costo", text="Costo")
        tree.heading("Tamaño", text="Tamaño")
        tree.heading("Almacenamiento", text="Almacenamiento")
        tree.heading("Procesador", text="Procesador")
        tree.heading("Batería", text="Batería")
        tree.heading("Actualización", text="Actualización")

        # Ajustar el ancho de las columnas
        tree.column("Modelo", width=200)
        tree.column("Costo", width=50)
        tree.column("Tamaño", width=100)
        tree.column("Almacenamiento", width=100)
        tree.column("Procesador", width=100)
        tree.column("Batería", width=150)
        tree.column("Actualización", width=100)

        def seleccionar_tabla(event):
            mostrar_bd()

        #Combobox
        label_tablas = Label(self.catalogo, text="Seleccione la tabla:")
        label_tablas.place(x=20, y=550)

        combobox_tablas = ttk.Combobox(self.catalogo, values=["iPhone_1", "iPad_0", "MacBook_0", "iMac_0"])  # reemplaza con las tablas que deseas mostrar
        combobox_tablas.current(0)  # selecciona la primera opción por defecto
        combobox_tablas.place(x=150, y=550, width=200)

        combobox_tablas.bind("<<ComboboxSelected>>", seleccionar_tabla)

        # Crear el Scrollbar
        scrollbar = Scrollbar(frame, orient=VERTICAL)
        scrollbar.pack(side=RIGHT, fill=Y)

        # Configurar el Treeview para usar la barra de desplazamiento vertical
        tree.configure(yscrollcommand=scrollbar.set)
        tree.pack(side=LEFT, fill=BOTH, expand=True)

        scrollbar.config(command=tree.yview)

        # Configurar la selección de filas
        tree.bind("<ButtonRelease-1>", seleccionar_fila)

        # Campos y etiquetas para la eliminación
        label_id = Label(self.catalogo, text="Modelo:")
        label_id.place(x=565, y=680)
        modelo_campo = Entry(self.catalogo)
        modelo_campo.place(x=650, y=680, width=200)

        # Botón para eliminar el libro
        boton_eliminar = Button(self.catalogo, text="Eliminar", command=eliminar_dato)
        boton_eliminar.place(x=800, y=550,  width=140, height=60)

        def cancelar_cerrar():
          self.catalogo.destroy()

        boton_atras = Button(self.catalogo, text="Atras", bg="white", command=cancelar_cerrar)
        boton_atras.place(x=10, y=10)

        mostrar_bd()

if __name__ == "__main__":
    catalogo = Tk()
    app = Borrar(catalogo)
    catalogo.mainloop()