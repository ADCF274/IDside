from tkinter import *
from tkinter import messagebox
import pymysql
from Form_cuenta import Formcuenta
from Bienvenida import Bienvenida
from CRUD import crud

class Index:
    def __init__(self,ventana):
        self.ventana = ventana
        self.ventana.geometry("600x600+350+70") #Para centrarla se le pone +500+200
        self.ventana.title("Index")
        self.ventana.resizable(0,0) #metodo para que el usuario no manipule el tamaño de la ventana
        self.ventana.iconbitmap("Pruebas/icono IDside.ico") #metodo para ponerle el icono a la ventana

        img = PhotoImage(file="Proyecto/Copia de Logo IDside.png")
        imagen = Label(ventana, image = img, bg="white")
        imagen.image = img
        imagen.pack()

        #Labels
        lbl_index = Label(ventana, text="Inicie sesión en IDside", font=("Helvetica Neue", 30, 'bold'))
        lbl_index.place(x=135, y=200)

        lbl_index2 = Label(ventana, text="Inicie sesión con correo y contraseña para conocer mejor a los productos de Apple")
        lbl_index2.place(x=45, y=260)

        #Correo
        lbl_correo = Label(ventana, text="Correo", font=("Helvetica Neue", 17, "bold"))
        lbl_correo.place(x=200, y=310)
        correo = Entry(ventana, text= "Correo")
        correo.place(x=200, y=335)

        #Contraseña
        lbl_contraseña = Label(ventana, text="Contraseña", font=("Helvetica Neue", 17, "bold"))
        lbl_contraseña.place(x=200, y=375)
        contraseña = Entry(ventana, text= "Contraseña", show="*")
        contraseña.place(x=200, y=400)

        #Botones 
        iniciar_sesion = Button(ventana, text="Iniciar Sesión", bg="blue", command=lambda:entrar())
        iniciar_sesion.place(x=470, y=545, width=110, height= 40)

        def cancelar_cerrar():
          ventana.destroy()

        cancelar = Button(ventana, text="Cancelar", bg="white", command=cancelar_cerrar)
        cancelar.place(x=345, y=545, width=110, height= 40)

        crear_cuenta = Button(ventana, text="Crear Cuenta", fg="blue", command=self.mostrar_form_cuenta)
        crear_cuenta.place(x=240, y=440)

        #checkbutton_terminos = Checkbutton(ventana, text="Acepta los terminos y condiciones", onvalue= 1, offvalue= 0) #para la palimita, 1=verdadero y 0=falso
        #checkbutton_terminos.place(x=180, y=480)


        def entrar():
          if correo.get() =="":
            messagebox.showerror("Error", "El campo Correo no puede estar vacío")
          elif contraseña.get() =="":
            messagebox.showerror("Error", "El campo Constraseña no puede estar vacío")
          #elif checkbutton_terminos.get() == 0:
            #messagebox.showerror("Error", "No ha aceptado los terminos y condiciones de IDside")
          else:
            bd = pymysql.connect(
            host = "localhost",
            user = "root",
            passwd = "",
            db = "proyecto"
            )

            cursor_sql = bd.cursor()  # Función para ejecutar los comandos de SQL

            if cursor_sql.execute("SELECT * FROM usuario WHERE rol=1 AND correo = '"+correo.get()+"' AND contraseña = '"+contraseña.get()+"'"):
              cursor_sql.fetchall()
              messagebox.showinfo(title = "Inicio de de sesión correcta", message = "Usuario y contraseña correcta")

              correo.delete(0, END)
              correo.delete(0, END)
              correo.focus_set()
              self.mostrar_bienvenida()

            elif cursor_sql.execute("SELECT * FROM usuario WHERE rol=2 AND correo = '"+correo.get()+"' AND contraseña = '"+contraseña.get()+"'"):
              cursor_sql.fetchall()
              messagebox.showinfo(title = "Inicio de de sesión correcta", message = "Usuario y contraseña correcta")

              correo.delete(0, END)
              correo.delete(0, END)
              correo.focus_set()
              self.mostrar_crud()

            else:
              messagebox.showerror(title="Inicio de sesión incorrecta", message="Usuario o contraseña incorrecta")
              correo.delete(0, END)
              contraseña.delete(0, END)
              correo.focus_set()

            bd.close()

    def mostrar_form_cuenta(self):
      VentanaOperacion()

    def mostrar_bienvenida(self):
      self.ventana.destroy()
      VentanaOperacion2()

    def mostrar_crud(self):
          self.ventana.destroy()
          VentanaOperacion3()

class VentanaOperacion:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("Formulario Cuenta")
        self.ventana.geometry("600x500+350+70")
        Formcuenta(self.ventana)
        self.ventana.mainloop()

class VentanaOperacion2:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("Bienvenida")
        self.ventana.geometry("700x500+280+70")
        Bienvenida(self.ventana)
        self.ventana.mainloop()

class VentanaOperacion3:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("CRUD")
        self.ventana.geometry("1030x700+125+0")
        crud(self.ventana)
        self.ventana.mainloop()

if __name__ == "__main__":
    ventana = Tk()
    app = Index(ventana)
    ventana.mainloop()