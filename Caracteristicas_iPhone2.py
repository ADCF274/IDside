from tkinter import *
import pymysql
from Editor_cuenta import Cuenta

class Caracte_iPhone2:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.geometry("500x360+390+150")
        self.ventana.title("IDside")
        self.ventana.iconbitmap("Pruebas/icono IDside.ico")
        self.ventana.resizable(0,0)

        self.procesador_var = IntVar()
        self.actualizaciones_var = IntVar()
        self.almacenamiento_var = IntVar()
        self.bateria_var = IntVar()
        self.costo_var = IntVar()

        lbl_texto = Label(ventana, text="Selecciones las caracteristicas que necesita de este producto", font=("Helvetica Neue", 16, 'bold'))
        lbl_texto.place(x=25, y=20)

        procesador = Checkbutton(ventana, text="Velocidad de procesador", font=("Helvetica Neue", 15), variable= self.procesador_var)
        procesador.place(x=25, y=70)

        actualizaciones = Checkbutton(ventana, text="Actualizaciones continuas", font=("Helvetica Neue", 15), variable= self.actualizaciones_var)
        actualizaciones.place(x=270, y=70)

        almacenamiento = Checkbutton(ventana, text="Gigas de Almacenamiento", font=("Helvetica Neue", 15), variable= self.almacenamiento_var)
        almacenamiento.place(x=25, y=120)

        bateria = Checkbutton(ventana, text="Duración de bateria", font=("Helvetica Neue", 15), variable= self.bateria_var)
        bateria.place(x=270, y=120)

        costo = Checkbutton(ventana, text="Precio", font=("Helvetica Neue", 15), variable= self.costo_var)
        costo.place(x=25, y=170)

        # ...

        buscar = Button(ventana, text="Buscar", bg="blue", command=self.mostrar_lista)
        buscar.place(x=370, y=300, width=110, height= 40)

        def cancelar_cerrar():
          ventana.destroy()

        cancelar = Button(ventana, text="Cancelar", bg="white", command=cancelar_cerrar)
        cancelar.place(x=245, y=300, width=110, height= 40)

    def mostrar_lista(self):
        # Conectar a la base de datos y realizar la búsqueda
        bd = pymysql.connect(
          host = "localhost",
          user = "root",
          passwd = "",
          db = "proyecto"
        )

        cursor_sql = bd.cursor()
        condiciones = []
        if self.procesador_var.get():
          condiciones.append("(procesador LIKE 'Chip A14' OR procesador LIKE 'Chip A15' OR procesador LIKE 'Chip A16' OR procesador LIKE 'Chip A17 Pro')")
        if self.actualizaciones_var.get():
          condiciones.append("(actualización = 'iOS 17')")
        if self.almacenamiento_var.get():
          condiciones.append("(almacenamiento LIKE '%256GB%' OR almacenamiento LIKE '%512GB%' OR almacenamiento LIKE '%1TB%')")
        if self.bateria_var.get():
          condiciones.append("(batería LIKE '%20%' OR batería LIKE '%22%' OR batería LIKE '%23%' OR batería LIKE '%26%' OR batería LIKE '%28%' OR batería LIKE '%29%')")
        if self.costo_var.get():
          condiciones.append("(costo LIKE '$3,%' OR costo LIKE '$4,%' OR costo LIKE '$5,%' OR costo LIKE '$6,%' OR costo LIKE '$7,%' OR costo LIKE '$8,%' OR costo LIKE '$10,%' OR costo LIKE '$11,%' OR costo LIKE '$12%' OR costo LIKE '$14%')")

        consulta = "SELECT modelo FROM iPhone_1"
        if condiciones:
          consulta += " WHERE " + " AND ".join(condiciones)
        else:
          consulta = "SELECT modelo FROM iPhone_1"

        cursor_sql.execute(consulta)
        resultados = cursor_sql.fetchall()
        bd.close()

        # Crear una nueva ventana para mostrar los resultados
        self.ventana_resultados = Tk()
        self.ventana_resultados.title("IDside")
        self.ventana_resultados.geometry("1030x700+125+0")
        self.ventana_resultados.iconbitmap("Pruebas/icono IDside.ico")

        # Mostrar la cantidad de resultados
        cantidad_resultados = len(resultados)
        lbl_cantidad_resultados = Label(self.ventana_resultados, text=f"Resultados: {cantidad_resultados}", font=("Helvetica Neue", 15))
        lbl_cantidad_resultados.place(relx=0.555, rely=0.06)

        barra = Frame(self.ventana_resultados, bg="#A4A4A4")
        barra.place(relx=0, rely=0, relwidth=0.265, relheight=1)

        frame = Frame(self.ventana_resultados)
        frame.place(relx=0.265, rely=0.1, relwidth=0.68, relheight=1)

        lbl_principal = Label(self.ventana_resultados, text="Modelos", font=("Helvetica Neue", 25, 'bold'))
        lbl_principal.place(relx=0.555, rely=0.01)

        def cancelar_cerrar():
          self.ventana_resultados.destroy()

        atras = Button(self.ventana_resultados, text="Atras", command=cancelar_cerrar)
        atras.place(relx=0.3, rely=0.02)

        #Botones
        boton_cuenta = Button(self.ventana_resultados, text="Cuenta", bg="white", command=self.mostrar_cuenta)
        boton_cuenta.place(relx=0.03, rely=0.03, relwidth=0.2, relheight=0.1)

        #self.favoritos = []  # Lista de productos favoritos
        #self.var_favoritos = StringVar(barra)
        #self.var_favoritos.set('Ninguno')

        #self.favoritos_menu = OptionMenu(barra, self.var_favoritos, "" ,*self.favoritos)
        #self.favoritos_menu.config(width=10)
        #self.favoritos_menu.place(relx=0.1, rely=0.18)

        #boton_comparar = Button(self.ventana_resultados, text="Comparar", bg="white")
        #boton_comparar.place(relx=0.03, rely=0.26)

        for i, resultado in enumerate(resultados):
            boton = Button(frame, text=str(resultado), command=lambda resultado=resultado: self.mostrar_detalle(resultado))
            boton.pack()

        self.ventana_resultados.mainloop()

    #def agregar_favorito(self, producto):
        #if producto not in self.favoritos:
            #self.favoritos.append(producto)
            #self.favoritos_menu['menu'].add_command(label=producto, command=lambda p=producto: self.var_favoritos.set(p))

    def mostrar_detalle(self, resultado):
    # Conectar a la base de datos
      bd = pymysql.connect(
      host = "localhost",
      user = "root",
      passwd = "",
      db = "proyecto")

      cursor_sql = bd.cursor()

      # Recuperar la información de la tupla seleccionada
      consulta = "SELECT * FROM iPhone_1 WHERE modelo = %s"
      cursor_sql.execute(consulta, resultado)
      informacion = cursor_sql.fetchone()
      bd.close()

      # Crear una ventana para mostrar la información
      self.ventana_detalle = Tk()
      self.ventana_detalle.title("Detalle")
      self.ventana_detalle.geometry("500x600+390+70")

      # Mostrar la información de la tupla
      lbl_detalle = Label(self.ventana_detalle, text="Información del producto:", font= ("Helvetica Neue", 25, 'bold'))
      lbl_detalle.pack()

      lbl_espacio = Label(self.ventana_detalle, text="", font=("Helvetica Neue", 25, 'bold'))
      lbl_espacio.pack()

      lbl_modelo = Label(self.ventana_detalle, text="Modelo: " + str(informacion[0]), font=("Helvetica Neue", 14))
      lbl_modelo.pack()

      lbl_costo = Label(self.ventana_detalle, text="Costo: " + str(informacion[1]), font=("Helvetica Neue", 14))
      lbl_costo.pack()

      lbl_tamaño = Label(self.ventana_detalle, text="Tamaño: " + str(informacion[2]), font=("Helvetica Neue", 14))
      lbl_tamaño.pack()

      lbl_almacenamiento = Label(self.ventana_detalle, text="Almacenamiento: " + str(informacion[3]), font=("Helvetica Neue", 14))
      lbl_almacenamiento.pack()

      lbl_procesador = Label(self.ventana_detalle, text="Procesador: " + str(informacion[4]), font=("Helvetica Neue", 14))
      lbl_procesador.pack()

      lbl_bateria = Label(self.ventana_detalle, text="Batería: " + str(informacion[5]), font=("Helvetica Neue", 14))
      lbl_bateria.pack()

      lbl_actualizacion = Label(self.ventana_detalle, text="Actualización: " + str(informacion[6]), font=("Helvetica Neue", 14))
      lbl_actualizacion.pack()

      #boton_favoritos = Button(self.ventana_detalle, text="Favorito", command=lambda: self.agregar_favorito(str(informacion[0])))
      #boton_favoritos.place(x=205, y=310)

      #boton_comparar = Button(self.ventana_detalle, text="Comparar", bg="white")
      #boton_comparar.place(x= 205, y=350)

      def cancelar_cerrar():
          self.ventana_detalle.destroy()

      boton_atras = Button(self.ventana_detalle, text="Atras", bg="white", command=cancelar_cerrar)
      boton_atras.place(x=10, y=10)

      self.ventana_detalle.mainloop()

    def mostrar_cuenta(self):
        VentanaOperacion()

class VentanaOperacion:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title("IDside")
        self.ventana.geometry("500x180+390+200")
        Cuenta(self.ventana)
        self.ventana.mainloop()

if __name__ == "__main__":
    ventana = Tk()
    app = Caracte_iPhone2(ventana)
    ventana.mainloop()