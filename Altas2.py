from tkinter import *
import pymysql
from tkinter import messagebox
#from Confirmación_alta import confirm_alta

class altas_2:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.geometry("500x600+390+70")
        self.ventana.title("IDside")
        self.ventana.iconbitmap("Pruebas/icono IDside.ico")
        self.ventana.resizable(0,0)

        #Selección de la tabla
        var = StringVar(ventana)
        var.set('Seleccione el producto')

        opciones = ['iPhone', 'iPad', 'MacBook', 'iMac', 'Otra Marca']

        option = OptionMenu(ventana, var,*opciones)
        option.place(x=160, y=15, height=20)

        #Botones

        def cancelar_cerrar():
          ventana.destroy()

        boton_cancelar = Button(ventana, text="Cancelar", bg="white", command=cancelar_cerrar)
        boton_cancelar.place(x=100, y=550)

        boton_alta = Button(ventana, text="Dar de Alta", bg="white", command=lambda:insertar_lambda())
        boton_alta.place(x= 300, y=550)

        #Información
        lbl_modelo = Label(ventana, text="Nombre del producto", font=("Helvetica Neue", 20, 'bold'))
        lbl_modelo.place(x=145, y=60)
        modelo = Entry(ventana)
        modelo.place(x=155, y=100)

        lbl_costo = Label(ventana, text="Precio", font=("Helvetica Neue", 20, 'bold'))
        lbl_costo.place(x=25, y=140)
        costo = Entry(ventana)
        costo.place(x=25, y=170, width=170, height=30)

        lbl_tamaño = Label(ventana, text="Tamaño", font=("Helvetica Neue", 20, 'bold'))
        lbl_tamaño.place(x=270, y=140)
        tamaño = Entry(ventana)
        tamaño.place(x=270, y=170, width=100, height=30)

        lbl_almacenamiento = Label(ventana, text="Almacenamiento", font=("Helvetica Neue", 20, 'bold'))
        lbl_almacenamiento.place(x=25, y=210)
        almacenamiento = Entry(ventana)
        almacenamiento.place(x=25, y=250, width=170, height=30)

        lbl_procesador = Label(ventana, text="Procesador", font=("Helvetica Neue", 20, 'bold'))
        lbl_procesador.place(x=300, y=210)
        procesador = Entry(ventana)
        procesador.place(x=300, y=250, width=130, height=30)

        lbl_bateria = Label(ventana, text="Bateria", font=("Helvetica Neue", 20, 'bold'))
        lbl_bateria.place(x=25, y=300)
        bateria = Entry(ventana)
        bateria.place(x=25, y=330, width=170, height=30)

        lbl_actualizacion = Label(ventana, text="Continuidad", font=("Helvetica Neue", 20, 'bold'))
        lbl_actualizacion.place(x=300, y=300)
        actualizacion = Entry(ventana)
        actualizacion.place(x=300, y=330, width=170, height=30)

        def insertar_lambda():
          if tamaño.get() == "":
            messagebox.showerror("Error", "El campo Tamaño no puede estar vacío")

          elif almacenamiento.get() == '':
            messagebox.showerror("Error", "El campo Almacenamiento Paterno no puede estar vacío")
              
          elif procesador.get() == '':
            messagebox.showerror("Error", "El campo Procesador no puede estar vacío")
                  
          elif bateria.get() == '':
            messagebox.showerror("Error", "El campo Bateria no puede estar vacío")
                
          elif actualizacion.get() == '':
            messagebox.showerror("Error", "El campo Actualización no puede estar vacío")
          
          elif modelo.get() == '':
            messagebox.showerror("Error", "El campo Nombre del Producto no puede estar vacío")
          
          elif costo.get() == '':
            messagebox.showerror("Error", "El campo Precio no puede estar vacío")

          elif var.get() == '':
            messagebox.showerror("No ha Seleccionado un Producto")

          else:
            insertar()
            ventana.destroy()

        def insertar():

          bd = pymysql.connect(
          host = "localhost",
          user = "root",
          passwd = "",
          db = "proyecto")

          cursor_sql = bd.cursor()  # Función para ejecutar los comandos de SQL

          if var.get()=='iPhone':
            sql = "INSERT INTO iPhone_1 (modelo, costo, tamaño, almacenamiento, procesador, batería, actualización) VALUES ('{0}', '{1}', '{2}', '{3}', '{4}', '{5}', '{6}')".format(modelo.get(), costo.get(), tamaño.get(), almacenamiento.get(), procesador.get(), bateria.get(), actualizacion.get())

          elif var.get()=='iPad':
            sql = "INSERT INTO iPad_0 (modelo, costo, tamaño, almacenamiento, procesador, batería, actualización) VALUES ('{0}', '{1}', '{2}', '{3}', '{4}', '{5}', '{6}')".format(modelo.get(), costo.get(), tamaño.get(), almacenamiento.get(), procesador.get(), bateria.get(), actualizacion.get())

          elif var.get()=='MacBook':
            sql = "INSERT INTO MacBook_0 (modelo, costo, tamaño, almacenamiento, procesador, batería, actualización) VALUES ('{0}', '{1}', '{2}', '{3}', '{4}', '{5}', '{6}')".format(modelo.get(), costo.get(), tamaño.get(), almacenamiento.get(), procesador.get(), bateria.get(), actualizacion.get())

          elif var.get()=='iMac':
            sql = "INSERT INTO iMac_0 (modelo, costo, tamaño, almacenamiento, procesador, batería, actualización) VALUES ('{0}', '{1}', '{2}', '{3}', '{4}', '{5}', '{6}')".format(modelo.get(), costo.get(), tamaño.get(), almacenamiento.get(), procesador.get(), bateria.get(), actualizacion.get())

          elif var.get()=='Otra Marca':
            sql = "INSERT INTO Otra_marca (modelo, costo, tamaño, almacenamiento, procesador, batería, actualización) VALUES ('{0}', '{1}', '{2}', '{3}', '{4}', '{5}', '{6}')".format(modelo.get(), costo.get(), tamaño.get(), almacenamiento.get(), procesador.get(), bateria.get(), actualizacion.get())

          try:
            cursor_sql.execute(sql)
            bd.commit() # Guarda los datos de forma permanente en la BD
            messagebox.showinfo(message="Registro exitoso", title="AVISO")

          except:
            bd.rollback()
            messagebox.showerror(message="Error al dar de alta", title="ERROR")
            bd.close()

def mostrar_confirm_alta(self):
        self.ventana.destroy()
        ventana_confirm_alta = Tk()
        VentanaOperacion(ventana_confirm_alta)

class VentanaOperacion:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Confirmación")
        self.ventana.geometry("300x200+490+250")
        confirm_alta(self.ventana)
        self.ventana.mainloop()


if __name__ == "__main__":
    Ventana = Tk()
    app = altas_2(Ventana)
    Ventana.mainloop()