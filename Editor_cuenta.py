from tkinter import *

class Cuenta:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.geometry("500x180+390+200")
        self.ventana.title("IDside")
        self.ventana.iconbitmap("Pruebas/icono IDside.ico")
        self.ventana.resizable(0,0)

        lbl_cuenta = Label(ventana, text="👤  Cuenta", font=("Helvetica Neue", 30, 'bold'))
        lbl_cuenta.place(x=170, y=40)

        def cancelar_cerrar():
          ventana.destroy()

        boton_atras = Button(ventana, text="Atras", bg="white", command=cancelar_cerrar)
        boton_atras.place(x=20, y=20)

        #imagen
        #self.img = PhotoImage(file="Proyecto/Copia_de_Usuario.png")
        #imagen = Label(ventana, image=self.img)
        #imagen.image = self.img  # Guardar la referencia de la imagen para que no sea recolectada por el garbage collector
        #imagen.place(x=150, y=30)
        # ...

        boton_salir = Button(ventana, text="Cerrar Sesión", bg="white",fg="red", command= self.confirmacion)
        boton_salir.place(x=330, y=120, width=150, height=40)

    def confirmacion(self):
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

        salir = Button(ventana_salir, text="Cerrar Sesión", bg="white", fg="red", command=cancelar_cerrar)
        salir.place(x=150, y=150)

if __name__ == "__main__":
    ventana = Tk()
    app = Cuenta(ventana)
    ventana.mainloop()