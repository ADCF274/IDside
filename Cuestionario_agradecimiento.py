from tkinter import *

class Thanks:
    def __init__ (self, ventana):
        self.ventana = ventana
        self.ventana.geometry("500x300+390+150")
        self.ventana.title("IDside")
        self.ventana.iconbitmap("Pruebas/icono IDside.ico")
        self.ventana.resizable(0,0)

        #titulo
        lbl_titulo = Label(ventana, text="Muchas Gracias", font=("Helvetica Neue", 30, 'bold'))
        lbl_titulo.pack()

        #imagen
        #img = PhotoImage(file="Pruebas/Logo IDside pequeño.png")
        #imagen = Label(ventana, image = img, bg="white")
        #imagen.image = img
        #imagen.place(x=90, y=100)

        #Emoji
        lbl_img = Label(ventana, text="👍", font=("Helvetica Neue", 100, 'bold'))
        lbl_img.pack()

        #Agradecimiento
        lbl_gracias = Label(ventana, text="IDside se lo agradece mucho", font=("Helvetica Neue", 30, 'bold'))
        lbl_gracias.pack()

if __name__ == "__main__":
    ventana = Tk()
    app = Thanks(ventana)
    ventana.mainloop()