from tkinter import *
import pymysql

class Comp :
    def __init__ (self, ventana):
        self.ventana = ventana
        self.ventana.geometry("1030x700+125+0")
        self.ventana.title("IDside")
        self.ventana.iconbitmap("Pruebas/icono IDside.ico")

        barra = Frame(ventana, bg="#A4A4A4")
        barra.place(relx=0, rely=0, relwidth=0.265, relheight=1)

        lbl_comparar = Label(ventana, text="Comparar", font=("Helvetica Neue", 25, 'bold'))
        lbl_comparar.place(relx=0.555, rely=0.01)

        def cancelar_cerrar():
          ventana.destroy()

        atras = Button(ventana, text="Atras", command=cancelar_cerrar)
        atras.place(relx=0.3, rely=0.02)

        global var1
        var1 = StringVar(ventana)
        var1.set('Ninguno')

        opciones = ['iPhone', 'iPad', 'MacBook', 'iMac']

        option = OptionMenu(ventana, var1,*opciones)
        option.config(width=10)
        option.place(relx=0.37, rely=0.17)

        #iPhone
        lbl_Apple = Label(ventana, text="Apple", font=("Helvetica Neue", 25, 'bold'))
        lbl_Apple.place(relx=0.4, rely=0.1)

        #self.img_iPhone_1 = PhotoImage(file="Proyecto/Copia de iPhone0.png")
        #imagen = Label(ventana, image = self.img_iPhone_1, bg="white")
        #imagen.image = self.img_iPhone_1
        #imagen.place(relx=0.375, rely=0.21)

        #Celular
        lbl_celular = Label(ventana, text="Otra marca", font=("Helvetica Neue", 25, 'bold'))
        lbl_celular.place(relx=0.71, rely=0.1)

        global var2
        var2 = StringVar(ventana)
        var2.set('Ninguno')

        opciones2 = ['Samsung celular', 'Samsung tableta', 'Samsung laptop', 'Computadora de escritorio Lenovo']

        option2 = OptionMenu(ventana, var2,*opciones2)
        option2.config(width=10)
        option2.place(relx=0.72, rely=0.17)

        #self.img_celular = PhotoImage(file="Proyecto/Copia de Celular.png")
        #imagen2 = Label(ventana, image = self.img_celular, bg="white")
        #imagen2.image = self.img_celular
        #imagen2.place(relx=0.72, rely=0.21)

        #Botones
        boton_cuenta = Button(ventana, text="Cuenta", bg="white")
        boton_cuenta.place(relx=0.03, rely=0.03, relwidth=0.2, relheight=0.1)

        #boton_favoritos = Button(ventana, text="Favoritos", bg="white")
        #boton_favoritos.place(relx=0.03, rely=0.18)

        boton_comparar = Button(ventana, text="Comparar", bg="white", command=self.realizar_consulta)
        boton_comparar.place(relx=0.03, rely=0.26)

    def realizar_consulta(self):
              global var1
              global var2
              bd = pymysql.connect(
                host = "localhost",
                user = "root",
                passwd = "",
                db = "proyecto")

              cursor_sql = bd.cursor()

              if var1.get()=='iPhone':
                  sql = "SELECT * FROM iPhone_1 WHERE modelo = 'iPhone 15 Pro'"

              elif var1.get()=='iPad':
                  sql = "SELECT * FROM iPad_0 WHERE modelo = 'iPad Pro de 13 (M4)'"

              elif var1.get()=='MacBook':
                  sql = "SELECT * FROM MacBook_0 WHERE modelo = 'MacBook Pro de 16 (M3 Pro o M3 Max)'"

              elif var1.get()=='iMac':
                  sql = "SELECT * FROM iMac_0 WHERE modelo = 'iMac (M3)'"

              cursor_sql.execute(sql)
              informacion = cursor_sql.fetchone()

              # Mostrar la información de la tupla
              lbl_modelo = Label(self.ventana, text="Nombre: " + str(informacion[0]))
              lbl_modelo.place(relx=0.3, rely=0.4)

              lbl_costo = Label(self.ventana, text="Costo: " + str(informacion[1]))
              lbl_costo.place(relx=0.3, rely=0.45)

              lbl_tamaño = Label(self.ventana, text="Tamaño: " + str(informacion[2]))
              lbl_tamaño.place(relx=0.3, rely=0.5)

              lbl_almacenamiento = Label(self.ventana, text="Almacenamiento: " + str(informacion[3]))
              lbl_almacenamiento.place(relx=0.3, rely=0.55)

              lbl_procesador = Label(self.ventana, text="Procesador: " + str(informacion[4]))
              lbl_procesador.place(relx=0.3, rely=0.6)

              lbl_bateria = Label(self.ventana, text="Batería: " + str(informacion[5]))
              lbl_bateria.place(relx=0.3, rely=0.65)

              lbl_actualizacion = Label(self.ventana, text="Actualización: " + str(informacion[6]))
              lbl_actualizacion.place(relx=0.3, rely=0.7)

              #Para otro modelo
              cursor_sql2 = bd.cursor()

              if var2.get()=='Samsung celular':
                  sql2 = "SELECT * FROM Otra_marca WHERE modelo = 'Samsung celular'"

              elif var2.get()=='Samsung tableta':
                  sql2 = "SELECT * FROM Otra_marca WHERE modelo = 'Samsung tableta'"

              elif var2.get()=='Samsung laptop':
                  sql2 = "SELECT * FROM Otra_marca WHERE modelo = 'Samsung laptop'"

              elif var2.get()=='Computadora de escritorio Lenovo':
                  sql2 = "SELECT * FROM Otra_marca WHERE modelo = 'Computadora de escritorio Lenovo'"

              cursor_sql2.execute(sql2)
              informacion2 = cursor_sql2.fetchone()
              bd.close()

              # Mostrar la información de la tupla
              lbl_modelo2 = Label(self.ventana, text="Nombre: " + str(informacion2[0]))
              lbl_modelo2.place(relx=0.65, rely=0.4)

              lbl_costo2 = Label(self.ventana, text="Costo: " + str(informacion2[1]))
              lbl_costo2.place(relx=0.65, rely=0.45)

              lbl_tamaño2 = Label(self.ventana, text="Tamaño: " + str(informacion2[2]))
              lbl_tamaño2.place(relx=0.65, rely=0.5)

              lbl_almacenamiento2 = Label(self.ventana, text="Almacenamiento: " + str(informacion2[3]))
              lbl_almacenamiento2.place(relx=0.65, rely=0.55)

              lbl_procesador2 = Label(self.ventana, text="Procesador: " + str(informacion2[4]))
              lbl_procesador2.place(relx=0.65, rely=0.6)

              lbl_bateria2 = Label(self.ventana, text="Batería: " + str(informacion2[5]))
              lbl_bateria2.place(relx=0.65, rely=0.65)

              lbl_actualizacion2 = Label(self.ventana, text="Actualización: " + str(informacion2[6]))
              lbl_actualizacion2.place(relx=0.65, rely=0.7)


if __name__ == "__main__":
    ventana = Tk()
    app = Comp(ventana)
    ventana.mainloop()