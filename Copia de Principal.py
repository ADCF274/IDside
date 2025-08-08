from tkinter import *
import os
from Editor_cuenta import Cuenta
from Comparar import Comp
from Caracteristicas_iPhone2 import Caracte_iPhone2
from Caracteristicas_iPad2 import Caracte_iPad2
from Caracteristicas_MacBook2 import Caracte_MacBook2
from Caracteristicas_iMac2 import Caracte_iMac2
from Cuestionario import Cuestion


class Principal:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.geometry("1030x700+125+0")
        self.ventana.title("IDside")
        self.ventana.iconbitmap("Pruebas/icono IDside.ico")
        self.ventanas = []

        barra = Frame(ventana, bg="#A4A4A4")
        barra.place(relx=0, rely=0, relwidth=0.265, relheight=1)

        lbl_principal = Label(ventana, text="Productos", font=("Helvetica Neue", 25, 'bold'))
        lbl_principal.place(relx=0.555, rely=0.01)
        
        #iPhone
        self.img_iPhone = PhotoImage(file="Proyecto/iPhone 15 Pro.png")
        imagen = Button(ventana,image = self.img_iPhone, bg="white", command=self.mostrar_caracteristicas_iPhone2)
        imagen.image = self.img_iPhone  # Guardar la referencia a la imagen
        imagen.place(relx=0.3, rely=0.07)

        #iPad
        self.img_iPad = PhotoImage(file="Proyecto/iPad Pro M4.png")
        imagen2 = Button(ventana, image = self.img_iPad, bg="white", command=self.mostrar_caracteristicas_iPad)
        imagen2.image = self.img_iPad  # Guardar la referencia a la imagen
        imagen2.place(relx=0.67, rely=0.07)

        #MacBook
        self.img_MacBook = PhotoImage(file="Proyecto/MacBook Pro M3.png")
        imagen3 = Button(ventana, image = self.img_MacBook, bg="white", command=self.mostrar_caracteristicas_MacBook)
        imagen3.image = self.img_MacBook  # Guardar la referencia a la imagen
        imagen3.place(relx=0.3, rely=0.54)

        #iMac
        self.img_iMac = PhotoImage(file="Proyecto/iMac M3.png")
        imagen4 = Button(ventana, image = self.img_iMac, bg="white", command=self.mostrar_caracteristicas_iMac)
        imagen4.image = self.img_iMac  # Guardar la referencia a la imagen
        imagen4.place(relx=0.67, rely=0.54)

        #Botones  
        boton_cuenta = Button(ventana, text="Cuenta", bg="white", command=self.mostrar_cuenta)
        boton_cuenta.place(relx=0.03, rely=0.03, relwidth=0.2, relheight=0.1)

        boton_comparar = Button(ventana, text="Comparar", bg="white", command=self.mostrar_comparar)
        boton_comparar.place(relx=0.04, rely=0.18)

        boton_cuestionario = Button(ventana, text="Cuestionario",  command=self.mostrar_cuestionario)        
        boton_cuestionario.place(relx=0.03, rely=0.26)

        #def cerrar_app(self):
                  #for ventana in self.ventanas:
                      #ventana.destroy()
                  #self.ventanas.destroy()
                  #sys.exit(0)

        def mostrar_cuenta():
          global ventana_cuenta
          ventana_cuenta = Tk()
          ventana_cuenta.geometry("500x180+390+200")
          ventana_cuenta.title("IDside")
          ventana_cuenta.iconbitmap("Pruebas/icono IDside.ico")
          ventana_cuenta.resizable(0,0)

          lbl_cuenta = Label(ventana_cuenta, text="👤  Cuenta", font=("Helvetica Neue", 30, 'bold'))
          lbl_cuenta.place(x=170, y=40)

          def cancelar_cerrar():
            ventana_cuenta.destroy()

          boton_atras = Button(ventana_cuenta, text="Atras", bg="white", command=cancelar_cerrar)
          boton_atras.place(x=20, y=20)

          boton_salir = Button(ventana_cuenta, text="Cerrar Sesión", bg="white",fg="red", command= confirmacion)
          boton_salir.place(x=330, y=120, width=150, height=40)

          #def cerrar_app(self):
                  #for ventana in self.ventanas:
                      #ventana.destroy()
                  #self.ventanas.destroy()
                  #sys.exit(0)

          def confirmacion():
              global ventana_salir
              ventana_salir = Tk()
              ventana_salir.geometry("300x200+490+250")
              ventana_salir.iconbitmap("Pruebas/icono IDside.ico")
              ventana_salir.resizable(0,0)

              lbl_confirm = Label(ventana_salir, text="Cerrar Sesión", font=("Helvetica Neue", 20, 'bold'))
              lbl_confirm.place(x=80, y=10)

              lbl_aviso = Label(ventana_salir, text="Esta segur@ de cerrar sesión de IDside")
              lbl_aviso.place(x=27, y=70)

              lbl_aviso2 = Label(ventana_salir, text="Esto cerrará la aplicación")
              lbl_aviso2.place(x=23, y=90)

              def cancelar_cerrar():
                ventana_salir.destroy()

              cancelar = Button(ventana_salir, text="Cancelar", bg="white", fg="blue", command=cancelar_cerrar)
              cancelar.place(x=30, y=150)

              salir = Button(ventana_salir, text="Cerrar Sesión", bg="white", fg="red", command=self.cerrar_app)
              salir.place(x=150, y=150)

              #def cerrar_app(self):
                  #for ventana in self.ventanas:
                      #ventana.destroy()
                 # self.ventanas.destroy()
                  #sys.exit(0)

    

    def mostrar_caracteristicas_iPhone2(self):
        VentanaOperacion()
    
    def mostrar_caracteristicas_iPad(self):
        VentanaOperacion1()

    def mostrar_caracteristicas_MacBook(self):
        VentanaOperacion2()

    def mostrar_caracteristicas_iMac(self):
        VentanaOperacion3()

    def mostrar_cuenta(self):
        VentanaOperacion4()

    def mostrar_comparar(self):
        VentanaOperacion5()

    def mostrar_cuestionario(self):
        VentanaOperacion6()

    def cerrar_app(self):
      for ventana in self.ventana:
        ventana.destroy()
      self.ventana.clear()


class VentanaOperacion:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("IDside_iPhone")
        self.ventana.geometry("500x360+390+150")
        Caracte_iPhone2(self.ventana)
        self.ventana.mainloop()

class VentanaOperacion1:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("IDside_iPad")
        self.ventana.geometry("500x360+390+150")
        Caracte_iPad2(self.ventana)
        self.ventana.mainloop()

class VentanaOperacion2:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("IDside_MacBook")
        self.ventana.geometry("500x360+390+150")
        Caracte_MacBook2(self.ventana)
        self.ventana.mainloop()

class VentanaOperacion3:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("IDside_iMac")
        self.ventana.geometry("500x360+390+150")
        Caracte_iMac2(self.ventana)
        self.ventana.mainloop()

class VentanaOperacion4:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("IDside")
        self.ventana.geometry("500x600+390+70")
        Cuenta(self.ventana)
        self.ventana.mainloop()

class VentanaOperacion5:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("IDside")
        self.ventana.geometry("1030x700+125+0")
        Comp(self.ventana)
        self.ventana.mainloop()

class VentanaOperacion6:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("IDside")
        self.ventana.geometry("500x600+390+70")
        Cuestion(self.ventana)
        self.ventana.mainloop()


if __name__ == "__main__":
    ventana = Tk()
    app = Principal(ventana)
    ventana.mainloop()