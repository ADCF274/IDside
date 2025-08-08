from tkinter import *
import pymysql
from Cuestionario_agradecimiento import Thanks

class Cuestion:
    def __init__ (self, ventana):
        self.ventana = ventana
        self.ventana.geometry("500x600+390+70")
        self.ventana.title("IDside")
        self.ventana.iconbitmap("Pruebas/icono IDside.ico")
        self.ventana.resizable(0,0)

        # Crear un Canvas y un Scrollbar
        canvas = Canvas(ventana, width=480, height=580)
        canvas.pack(side="left", fill="both", expand=True)

        scrollbar = Scrollbar(ventana)
        scrollbar.pack(side="right", fill="y")

        # Configurar el Scrollbar para que controle el Canvas
        canvas.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=canvas.yview)

        # Crear un Frame dentro del Canvas
        frame = Frame(canvas)
        canvas.create_window((0, 0), window=frame, anchor='nw')

        bd = pymysql.connect(
          host = "localhost",
          user = "root",
          passwd = "",
          db = "proyecto")

        cursor = bd.cursor()

        def enviar_respuestas():
            pregunta1 = var_pregunta1.get()
            pregunta2 = var_pregunta2.get()
            pregunta3 = var_pregunta3.get()
            pregunta4 = var_pregunta4.get()
            pregunta5 = var_pregunta5.get()
            comentario = comentario_entry.get()

            query = "INSERT INTO FeedBack (Pregunta_1, Pregunta_2, Pregunta_3, Pregunta_4, Pregunta_5, Comentarios) VALUES (%s, %s, %s, %s, %s, %s)"
            values = (pregunta1, pregunta2, pregunta3, pregunta4, pregunta5, comentario)

            cursor.execute(query, values)
            bd.commit()
            bd.close()
            ventana.destroy()
            VentanaOperacion()

        # Agregar todos tus widgets dentro del Frame
        lbl_title = Label(frame, text="Cuestionario", font=("Helvetica Neue", 20, 'bold'))
        lbl_title.grid(row=0, column=0, columnspan=3, pady=10)

        def cancelar_cerrar():
          ventana.destroy()

        boton_atras = Button(frame, text="Atras", bg="white", command=cancelar_cerrar)
        boton_atras.grid(row=0, column=0, padx=10)

        #imagen
        #img_app = PhotoImage(file="Proyecto/Copia de Logo de IDside.png")
        #imagen = Label(frame, image = img_app, bg="white")
        #imagen.image = img_app
        #imagen.grid(row=1, column=0, columnspan=3, pady=10)

        #Pregunta 1
        lbl_p1 = Label(frame,text="¿Cómo le ha parecido la experiencia en la navegación de \n la aplicación IDside?", font=("Helvetica Neue", 18))
        lbl_p1.grid(row=2, column=0, columnspan=3, pady=10)

        var_pregunta1 = StringVar()

        boton_opt1 = Checkbutton(frame, text="Buena", variable=var_pregunta1, onvalue="Buena", offvalue="")
        boton_opt1.grid(row=3, column=0, padx=10)

        boton_opt2 = Checkbutton(frame, text="Media", variable=var_pregunta1, onvalue="Media", offvalue="")
        boton_opt2.grid(row=3, column=1, padx=10)

        boton_opt3 = Checkbutton(frame, text="Mala", variable=var_pregunta1, onvalue="Mala", offvalue="")
        boton_opt3.grid(row=3, column=2, padx=10)

        #Pregunta 2
        lbl_p2 = Label(frame,text="¿La aplicación de IDside le ayudó a tomar una \n mejor decisión para hacer su compra", font=("Helvetica Neue", 18))
        lbl_p2.grid(row=4, column=0, columnspan=3, pady=10)

        var_pregunta2 = StringVar()

        boton_opt1_0 = Checkbutton(frame, text="Si", variable=var_pregunta2, onvalue="Si", offvalue="")
        boton_opt1_0.grid(row=5, column=0, padx=10)

        boton_opt2_0 = Checkbutton(frame, text="Tal vez", variable=var_pregunta2, onvalue="Tal vez", offvalue="")
        boton_opt2_0.grid(row=5, column=1, padx=10)

        boton_opt3_0 = Checkbutton(frame, text="No", variable=var_pregunta2, onvalue="No", offvalue="")
        boton_opt3_0.grid(row=5, column=2, padx=10)

        #Pregunta 3
        lbl_p3 = Label(frame,text="¿Le ha gustado el diseño estetico de la aplicación IDside?", font=("Helvetica Neue", 18))
        lbl_p3.grid(row=6, column=0, columnspan=3, pady=10)

        var_pregunta3 = StringVar()

        boton_opt1_1 = Checkbutton(frame, text="Si", variable=var_pregunta3, onvalue="Si", offvalue="")
        boton_opt1_1.grid(row=7, column=0, padx=10)

        boton_opt_2_1 = Checkbutton(frame, text="Un poco", variable=var_pregunta3, onvalue="Un poco", offvalue="")
        boton_opt_2_1.grid(row=7, column=1, padx=10)

        boton_opt_3_1 = Checkbutton(frame, text="No", variable=var_pregunta3, onvalue="No", offvalue="")
        boton_opt_3_1.grid(row=7, column=2, padx=10)

        #Pregunta 4
        lbl_p4 = Label(frame,text="¿La información plasmada en los productos es suficiente?", font=("Helvetica Neue", 18))
        lbl_p4.grid(row=8, column=0, columnspan=3, pady=10)

        var_pregunta4 = StringVar()

        boton_opt1_2 = Checkbutton(frame, text="Si", variable=var_pregunta4, onvalue="Si", offvalue="")
        boton_opt1_2.grid(row=9, column=0, padx=10)

        boton_opt2_2 = Checkbutton(frame, text="Le falta", variable=var_pregunta4, onvalue="Le falta", offvalue="")
        boton_opt2_2.grid(row=9, column=1, padx=10)

        boton_opt3_2 = Checkbutton(frame, text="No", variable=var_pregunta4, onvalue="No", offvalue="")
        boton_opt3_2.grid(row=9, column=2, padx=10)

        #Pregunta 5
        lbl_p5 = Label(frame,text="¿Le recomendaría esta aplicación a sus conocidos?", font=("Helvetica Neue", 18))
        lbl_p5.grid(row=10, column=0, columnspan=3, pady=10)

        var_pregunta5 = StringVar()

        boton_opt1_3 = Checkbutton(frame, text="Si", variable=var_pregunta5, onvalue="Si", offvalue="")
        boton_opt1_3.grid(row=11, column=0, padx=10)

        boton_opt2_3 = Checkbutton(frame, text="Tal vez", variable=var_pregunta5, onvalue="Tal vez", offvalue="")
        boton_opt2_3.grid(row=11, column=1, padx=10)

        boton_opt3_3 = Checkbutton(frame, text="No", variable=var_pregunta5, onvalue="No", offvalue="")
        boton_opt3_3.grid(row=11, column=2, padx=10)

        #Comentario
        lbl_coment = Label(frame, text="Comentario", font=("Helvetica Neue", 18))
        lbl_coment.grid(row=12, column=0,padx=10)
        comentario_entry = Entry(frame)
        comentario_entry.grid(row=12, column=1, padx=10)

        #enviar
        enviar = Button(frame, text="Enviar", bg="white", command=enviar_respuestas)
        enviar.grid(row=14, column=2, padx=10)

        # Configurar el tamaño del Canvas para que se ajuste al contenido del Frame
        frame.update_idletasks()
        canvas.config(scrollregion=canvas.bbox("all"))

class VentanaOperacion:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("IDside")
        self.ventana.geometry("500x600+390+70")
        Thanks(self.ventana)
        self.ventana.mainloop()

if __name__ == "__main__":
    ventana = Tk()
    app = Cuestion(ventana)
    ventana.mainloop()