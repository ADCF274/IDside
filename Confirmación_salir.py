from tkinter import * 

class Salir:
    def __init__ (self, ventana):
        self.ventana = ventana
        self.ventana.geometry("300x200+490+250")
        self.ventana.iconbitmap("Pruebas/icono IDside.ico")
        self.ventana.resizable(0,0)

        lbl_confirm = Label(ventana, text="Cerrar Sesión", font=("Helvetica Neue", 20, 'bold'))
        lbl_confirm.place(x=80, y=10)

        lbl_aviso = Label(ventana, text="Esta segur@ de cerrar sesión de IDside")
        lbl_aviso.place(x=27, y=70)

        lbl_aviso2 = Label(ventana, text="Una vez hecho ya no se puede deshacer")
        lbl_aviso2.place(x=23, y=90)

        def cancelar_cerrar():
          ventana.destroy()

        cancelar = Button(ventana, text="Cancelar", bg="white", fg="blue", command=cancelar_cerrar)
        cancelar.place(x=30, y=150)

        salir = Button(ventana, text="Cerrar Sesión", bg="white", fg="red")
        salir.place(x=150, y=150)

if __name__ == "__main__":
    ventana = Tk()
    app = Salir(ventana)
    ventana.mainloop()