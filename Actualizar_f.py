from tkinter import *
import subprocess
from tkinter import ttk, messagebox
import pymysql

class Actual:
    def __init__ (self,ventana):
        def mostrar_bd():
            tabla_seleccionada = combobox_tablas.get()
            bd = pymysql.connect(
                host="localhost",
                user="root",
                passwd="",
                db="proyecto"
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
            
            # Llenar los campos con los valores de la fila seleccionada
            modelo_campo.delete(0, END)
            modelo_campo.insert(0, values[0])
            
            costo_campo.delete(0, END)
            costo_campo.insert(0, values[1])
            
            tamaño_campo.delete(0, END)
            tamaño_campo.insert(0, values[2])
            
            almacenamiento_campo.delete(0, END)
            almacenamiento_campo.insert(0, values[3])
            
            procesador_campo.delete(0, END)
            procesador_campo.insert(0, values[4])
            
            batería_campo.delete(0, END)
            batería_campo.insert(0, values[5])
            
            actualización_campo.delete(0, END)
            actualización_campo.insert(0, values[6])

        def actualizar_dato():
            modelo = modelo_campo.get()
            costo = costo_campo.get()
            tamaño = tamaño_campo.get()
            almacenamiento = almacenamiento_campo.get()
            procesador = procesador_campo.get()
            batería = batería_campo.get()
            actualización = actualización_campo.get()
            tabla_seleccionada = combobox_tablas.get()

            if not modelo or not costo or not tamaño or not almacenamiento or not procesador or not batería or not batería:
                messagebox.showerror("Error", "Por favor, complete todos los campos.")
                return

            respuesta = messagebox.askyesno("Confirmar", f"¿Estás seguro de que quieres actualizar la tabla con modelo {modelo}?")

            if respuesta:
                try:
                    bd = pymysql.connect(
                        host="localhost",
                        user="root",
                        passwd="",
                        db="Proyecto"
                    )
                    cursor_sql = bd.cursor()
                    sql = """UPDATE `{}` 
                            SET modelo = %s, costo = %s, tamaño = %s, almacenamiento = %s, procesador = %s, batería = %s, actualización = %s
                            WHERE modelo = %s""".format(tabla_seleccionada)
                    cursor_sql.execute(sql, (modelo_campo.get(), costo_campo.get(), tamaño_campo.get(), almacenamiento_campo.get(), procesador_campo.get(), batería_campo.get(), actualización_campo.get(), modelo_campo.get()))
                    bd.commit()
                    bd.close()

                    # Actualizar la vista de la tabla
                    for item in tree.get_children():
                        tree.delete(item)
                    mostrar_bd()
                    limpiar_campos()
                    messagebox.showinfo("Información", f"tabla con modelo {modelo} actualizado exitosamente")
                except Exception as e:
                    messagebox.showerror("Error", f"No se pudo actualizar la tabla: {e}")

        def limpiar_campos():
            modelo_campo.delete(0, END)
            costo_campo.delete(0, END)
            tamaño_campo.delete(0, END)
            almacenamiento_campo.delete(0, END)
            procesador_campo.delete(0, END)
            batería_campo.delete(0, END)
            actualización_campo.delete(0, END)

        self.catalogo = ventana  
        self.catalogo.title("IDside")  
        self.catalogo.geometry("1030x700+125+0")  
        self.catalogo.iconbitmap("Pruebas/inono IDside.ico")  
        self.catalogo.resizable(0, 0) 

        label_SI = Label(self.catalogo, text="IDside", font=("Helvetica Neue", 35, "bold"))
        label_SI.place(x=500, y=0)

        # Crear el marco para el Treeview y el Scrollbar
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
        tree.column("Modelo", width=50)
        tree.column("Costo", width=10)
        tree.column("Tamaño", width=30)
        tree.column("Almacenamiento", width=50)
        tree.column("Procesador", width=20)
        tree.column("Batería", width=100)
        tree.column("Actualización", width=50)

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
        scrollbar = Scrollbar(frame, orient=VERTICAL, command=tree.yview)
        scrollbar.pack(side=RIGHT, fill=Y)

        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side=LEFT, fill=BOTH, expand=True)

        # Configurar la selección de filas
        tree.bind("<ButtonRelease-1>", seleccionar_fila)

        # Campos y etiquetas para la actualización
        label_modelo = Label(self.catalogo, text="Modelo:")
        label_modelo.place(x=50, y=620)
        modelo_campo = Entry(self.catalogo)
        modelo_campo.place(x=150, y=620, width=200)

        label_costo = Label(self.catalogo, text="Costo:")
        label_costo.place(x=50, y=660)
        costo_campo = Entry(self.catalogo)
        costo_campo.place(x=150, y=660, width=200)

        label_tamaño = Label(self.catalogo, text="Tamaño:")
        label_tamaño.place(x=50, y=700)
        tamaño_campo = Entry(self.catalogo)
        tamaño_campo.place(x=150, y=700, width=200)

        label_almacenamiento = Label(self.catalogo, text="Almacenamiento:")
        label_almacenamiento.place(x=400, y=620)
        almacenamiento_campo = Entry(self.catalogo)
        almacenamiento_campo.place(x=500, y=620, width=200)

        label_procesador = Label(self.catalogo, text="Procesador:")
        label_procesador.place(x=400, y=660)
        procesador_campo = Entry(self.catalogo)
        procesador_campo.place(x=500, y=660, width=200)

        label_bateria = Label(self.catalogo, text="Batería:")
        label_bateria.place(x=400, y=700)
        batería_campo = Entry(self.catalogo)
        batería_campo.place(x=500, y=700, width=200)

        label_actualización = Label(self.catalogo, text="Actualización:")
        label_actualización.place(x=750, y=620)
        actualización_campo = Entry(self.catalogo)
        actualización_campo.place(x=850, y=620, width=200)

        boton_actualizar = Button(self.catalogo, text="Actualizar", command=actualizar_dato)
        boton_actualizar.place(x=800, y=550,  width=140, height=60)

        def cancelar_cerrar():
          self.catalogo.destroy()

        boton_atras = Button(self.catalogo, text="Atras", bg="white", command=cancelar_cerrar)
        boton_atras.place(x=10, y=10)

        mostrar_bd()

if __name__ == "__main__":
    catalogo = Tk()
    app = Actual(catalogo)
    catalogo.mainloop()