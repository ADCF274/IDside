from tkinter import *  
from Principal import Principal
import tkinter as tk
from tkinter import PhotoImage

class Bienvenida:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.geometry("700x500+280+70")
        self.ventana.resizable(0, 0)
        self.ventana.iconbitmap("Pruebas/icono IDside.ico")

        lbl_bien = Label(ventana, text="Bienvenid@", font=("Helvetica Neue", 30, 'bold'))
        lbl_bien.place(x=270, y=20)

        img = PhotoImage(file="Pruebas/Logo IDside pequeño.png")
        imagen = Label(ventana, image=img, bg="white")
        imagen.image = img  # Guardar la referencia de la imagen para que no sea recolectada por el garbage collector
        imagen.place(x=200, y=80)

        lbl_text = Label(ventana, text="Sea Bienvenid@ a IDside, la aplicación de escritorio que le ayudará a tomar la mejor \n decisión en un producto de la compañía Apple",
                         font=("Helvetica Neue", 17))
        lbl_text.place(x=30, y=300)

        boton_continuar = Button(ventana, text="Continuar", bg="white", command=self.mostrar_principal)
        boton_continuar.place(x=300, y=400, width=110, height=40)

    def mostrar_principal(self):
        self.ventana.destroy()
        ventana_principal = Tk()
        VentanaOperacion(ventana_principal)

class VentanaOperacion:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("IDside")
        self.ventana.geometry("1030x700+125+0")
        Principal(self.ventana)
        self.ventana.mainloop()

if __name__ == "__main__":
    ventana = Tk()
    app = Bienvenida(ventana)
    ventana.mainloop()
