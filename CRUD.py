from tkinter import *
from Altas2 import altas_2
from Actualizar_f import Actual
from Eliminar_f import Borrar
from Editor_cuenta import Cuenta

class crud:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.geometry("1030x700+125+0")
        self.ventana.title("IDside")
        self.ventana.iconbitmap("Pruebas/icono IDside.ico")

        barra = Frame(ventana, bg="#A4A4A4")
        barra.place(relx=0, rely=0, relwidth=0.265, relheight=1)

        lbl_principal = Label(ventana, text="Productos", font=("Helvetica Neue", 25, 'bold'))
        lbl_principal.place(relx=0.555, rely=0.01)

        #iPhone
        img_iPhone = PhotoImage(file="Proyecto/Copia de iPhone.png")
        imagen = Label(ventana, image = img_iPhone, bg="white")
        imagen.image = img_iPhone
        imagen.place(relx=0.3, rely=0.07)

        #iPad
        img_iPad = PhotoImage(file="Proyecto/Copia de iPad.png")
        imagen = Label(ventana, image = img_iPad, bg="white")
        imagen.image = img_iPad
        imagen.place(relx=0.67, rely=0.07)

        #MacBook
        img_MacBook = PhotoImage(file="Proyecto/Copia de MacBook.png")
        imagen = Label(ventana, image = img_MacBook, bg="white")
        imagen.image = img_MacBook
        imagen.place(relx=0.3, rely=0.54)

        #iMac
        img_iMac = PhotoImage(file="Proyecto/Copia de iMac.png")
        imagen = Label(ventana, image = img_iMac, bg="white")
        imagen.image = img_iMac
        imagen.place(relx=0.67, rely=0.54)

        #Botones
        boton_cuenta = Button(ventana, text="Cuenta", bg="white", command=self.mostrar_cuenta)
        boton_cuenta.place(relx=0.03, rely=0.03, relwidth=0.2, relheight=0.1)

        #boton_favoritos = Button(ventana, text="Favoritos", bg="white")
        #boton_favoritos.place(relx=0.03, rely=0.18)

        boton_comparar = Button(ventana, text="Comparar", bg="white")
        boton_comparar.place(relx=0.03, rely=0.26)

        boton_CRUD = Label(ventana, text="CRUD")
        boton_CRUD.place(relx=0.03, rely=0.34)

        CRUD_altas = Button(ventana, text="Altas", bg="white", command=self.mostrar_altas2)
        CRUD_altas.place(relx=0.03, rely=0.4, relwidth=0.2, relheight=0.08)

        CRUD_consultas = Button(ventana, text="Consultas", bg="white", command=self.mostrar_consultas)
        CRUD_consultas.place(relx=0.03, rely=0.5, relwidth=0.2, relheight=0.08)

        CRUD_bajas = Button(ventana, text="Bajas", bg="white", command=self.mostrar_bajas)
        CRUD_bajas.place(relx=0.03, rely=0.6, relwidth=0.2, relheight=0.08)

    def mostrar_altas2(self):
          VentanaOperacion()

    def mostrar_consultas(self):
          VentanaOperacion2()

    def mostrar_bajas(self):
          VentanaOperacion3()

    def mostrar_cuenta(self):
        VentanaOperacion4()

class VentanaOperacion:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("Altas")
        self.ventana.geometry("500x600+390+70")
        altas_2(self.ventana)
        self.ventana.mainloop()

class VentanaOperacion2:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("Cambios")
        self.ventana.geometry("1030x700+125+0")
        Actual(self.ventana)
        self.ventana.mainloop()

class VentanaOperacion3:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("Bajas")
        self.ventana.geometry("1030x700+125+0")
        Borrar(self.ventana)
        self.ventana.mainloop()

class VentanaOperacion4:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("IDside")
        self.ventana.geometry("500x180+390+200")
        Cuenta(self.ventana)
        self.ventana.mainloop()

if __name__ == "__main__":
    Ventana = Tk()
    app = crud(Ventana)
    Ventana.mainloop()