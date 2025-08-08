from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import pymysql

class Formcuenta:
    def __init__(self,ventana):
        self.ventana = ventana
        self.ventana.geometry("600x500+350+70")
        self.ventana.iconbitmap("Pruebas/icono IDside.ico") #metodo para ponerle el icono a la ventana
        self.ventana.resizable(0,0)

        #Titulo
        lbl_titulo = Label(self.ventana,text="Crear Cuenta Nueva",font=("Helvetica Neue", 30, 'bold'))
        lbl_titulo.pack()

        #Instrucción
        lbl_ins = Label(self.ventana, text="Ingrese la información solicitada para crear una cuenta")
        lbl_ins.pack()

        #Nombre
        lbl_nombre = Label(self.ventana, text="Nombres", font=("Helvetica Neue", 15, "bold"))
        lbl_nombre.place(x=40, y=100)
        nombre = Entry(self.ventana)
        nombre.place(x=40,y=125, width=150, height=30)

        #AP
        lbl_ap = Label(self.ventana, text="Apellido Paterno", font=("Helvetica Neue", 15, "bold"))
        lbl_ap.place(x=210, y=100)
        ap = Entry(self.ventana)
        ap.place(x=210, y=125, width=150, height=30)

        #AM
        lbl_am = Label(self.ventana, text="Apellido Materno", font=("Helvetica Neue", 15, "bold"))
        lbl_am.place(x=380, y=100)
        am = Entry(self.ventana)
        am.place(x=380, y=125, width=150, height=30)

        #Correo
        lbl_correo = Label(self.ventana, text="Correo", font=("Helvetica Neue", 15, "bold"))
        lbl_correo.place(x=40, y=175)
        correo = Entry(self.ventana)
        correo.place(x=40, y=200, width=200, height=30)

        #Contraseña
        lbl_contraseña = Label(self.ventana, text="Contraseña", font=("Helvetica Neue", 15, "bold"))
        lbl_contraseña.place(x=260, y=175)
        contraseña = Entry(self.ventana, show="*")
        contraseña.place(x=260, y=200, width=200, height=30)

        #Fecha
        lbl_fecha_nac = Label(self.ventana, text="Fecha de Nacimiento:", font=("Helvetica Neue", 15, "bold"))
        lbl_fecha_nac.place(x=40, y=255)

        lbl_dia = Label(self.ventana, text="Día", font=("Helvetica Neue", 15, "bold"))
        lbl_dia.place(x=40, y=285)
        dia = Entry(self.ventana)
        dia.place(x=40, y=310, width=100, height=30)

        lbl_mes = Label(self.ventana, text="Mes", font=("Helvetica Neue", 15, "bold"))
        lbl_mes.place(x=170, y=285)
        mes = Entry(self.ventana)
        mes.place(x=170, y=310, width=100, height=30)

        lbl_año = Label(self.ventana, text="Año", font=("Helvetica Neue", 15, "bold"))
        lbl_año.place(x=290, y=285)
        año = Entry(self.ventana)
        año.place(x=290, y=310, width=100, height=30)

        #Combobox
        lbl_usuario = Label(ventana, text="Tipo de usuario: 1=Usuario, 2=Administrador", font=("Helvetica Neue", 15, "bold"))
        lbl_usuario.place(x=40, y=360)
        datos_combobox = [1,2]
        combobox = ttk.Combobox(ventana, values= datos_combobox, state="readonly")
        combobox.place(x=40, y=390, width=120, height=30)
        combobox.current(0)
        
        def cancelar_cerrar():
          self.ventana.destroy()

        #Botones
        cancelar = Button(self.ventana, text="Cancelar", bg="white", command=cancelar_cerrar)
        cancelar.place(x=345, y=445, width=110, height= 40)

        enviar = Button(self.ventana, text="Enviar", bg="white", command= lambda:insertar_lambda())
        enviar.place(x=470, y=445, width=110, height= 40)

        #comandos para la BD
        def insertar_lambda():
          if nombre.get() == "":
            messagebox.showerror("Error", "El campo Nombre no puede estar vacío")

          elif ap.get() == '':
            messagebox.showerror("Error", "El campo Apellido Paterno no puede estar vacío")
      
          elif am.get() == '':
            messagebox.showerror("Error", "El campo Apellido Materno no puede estar vacío")
           
          elif correo.get() == '':
            messagebox.showerror("Error", "El campo Correo no puede estar vacío")
        
          elif contraseña.get() == '':
            messagebox.showerror("Error", "El campo Contraseña no puede estar vacío")
        
          elif dia.get() == '':
            messagebox.showerror("Error", "El campo Dia no puede estar vacío")
        
          elif mes.get() == '':
            messagebox.showerror("Error", "El campo Mes no puede estar vacío")
        
          elif año.get() == '':
            messagebox.showerror("Error", "El campo Año no puede estar vacío")

          elif combobox.get() == '':
            messagebox.showerror("Error", "El campo Tipo de usuario no puede estar vacío")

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

          # Verificar si el nombre ya existe
          sql_verificar = "SELECT * FROM usuario WHERE nombre = '{0}'".format(correo.get())
          cursor_sql.execute(sql_verificar)
          resultado = cursor_sql.fetchone()

          if resultado:
            messagebox.showerror(message="El nombre ya existe", title="ERROR")
          else:
            sql = "INSERT INTO usuario (correo, contraseña, nombre, ap, am, dia, mes, año, rol) VALUES ('{0}', '{1}', '{2}', '{3}', '{4}', '{5}', '{6}', '{7}', '{8}')".format(correo.get(), contraseña.get(), nombre.get(), ap.get(), am.get(), dia.get(), mes.get(), año.get(), combobox.get())

          try:
            cursor_sql.execute(sql)
            cursor_sql.fetchall()
            bd.commit() # Guarda los datos de forma permanente en la BD
            messagebox.showinfo(message="Registro exitoso", title="AVISO")

          except:
           bd.rollback()
           messagebox.showerror(message="Usuario no registrado", title="ERROR")
           bd.close()



if __name__ == "__main__":
    Ventana = Tk()
    app = Formcuenta(Ventana)
    Ventana.mainloop()