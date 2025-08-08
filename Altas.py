from tkinter import *
from tkinter import filedialog
from PIL import Image
import pymysql
from tkinter import messagebox

ventana = Tk()
ventana.geometry("500x600+390+70")
ventana.title("IDside")
ventana.iconbitmap("Pruebas/icono IDside.ico")
ventana.resizable(0,0)

#Selección de la tabla
var = StringVar(ventana)
var.set('Seleccione el producto')

opciones = ['iPhone', 'iPad', 'MacBook', 'iMac']

option = OptionMenu(ventana, var,*opciones)
option.place(x=160, y=15, height=20)

def open_file_explorer():
    global file_path
    root = Tk()
    root.withdraw()  # Ocultar la ventana principal

    file_path = filedialog.askopenfilename(title="Seleccione un archivo",
                                           filetypes=(("Todos los archivos", "*.*"),))

    if file_path:
        print("Archivo seleccionado:", file_path)

    #elif file_path:
        # Leer la imagen seleccionada
        #image = Image.open(file_path)

        # Mostrar la imagen seleccionada
        #imagen = Label(ventana, text=file_path, bg="white")
        #imagen.image = photo  # Mantener una referencia a la imagen
        #imagen.pack()

        #imagen_seleccionada = file_path
        #imagen_bytes = bytearray(image.tobytes())
    #else:
        #print("No se seleccionó ningún archivo")

    #with open("file_path", 'rb') as f:
        #imagen_by = f.read()
        #imagen_bytes = bytes(imagen_by)
#Botones
def select_image():

    # Abrir un diálogo para seleccionar un archivo de imagen
    open_file_explorer
    if image_path:
        # Leer la imagen seleccionada
        image = Image.open(image_path)
        image.thumbnail((200, 200))  # Redimensionar la imagen
        photo = ImageTk.PhotoImage(image)

        # Mostrar la imagen seleccionada
        imagen = Label(ventana, image=photo, bg="white")
        imagen.image = photo  # Mantener una referencia a la imagen
        imagen.place(x=185, y=130)

        imagen_seleccionada = image_path
       

boton_imagen = Button(ventana, text="Seleccione una imagen", command=open_file_explorer)
boton_imagen.place(x=25, y=160)

def cancelar_cerrar():
   ventana.destroy()

boton_cancelar = Button(ventana, text="Cancelar", bg="white", command=cancelar_cerrar)
boton_cancelar.place(x=100, y=550)

boton_alta = Button(ventana, text="Dar de Alta", bg="white", command=lambda:insertar_lambda())
boton_alta.place(x= 300, y=550)

#Información
lbl_modelo = Label(ventana, text="Nombre del producto", font=("Helvetica Neue", 20, 'bold'))
lbl_modelo.place(x=145, y=60)
modelo = Entry(ventana)
modelo.place(x=155, y=100)

lbl_tamaño = Label(ventana, text="Tamaño", font=("Helvetica Neue", 20, 'bold'))
lbl_tamaño.place(x=270, y=140)
tamaño = Entry(ventana)
tamaño.place(x=270, y=170, width=100, height=30)

lbl_almacenamiento = Label(ventana, text="Almacenamiento", font=("Helvetica Neue", 20, 'bold'))
lbl_almacenamiento.place(x=25, y=210)
almacenamiento = Entry(ventana)
almacenamiento.place(x=25, y=250, width=170, height=30)

lbl_procesador = Label(ventana, text="Procesador", font=("Helvetica Neue", 20, 'bold'))
lbl_procesador.place(x=300, y=210)
procesador = Entry(ventana)
procesador.place(x=300, y=250, width=130, height=30)

lbl_bateria = Label(ventana, text="Bateria", font=("Helvetica Neue", 20, 'bold'))
lbl_bateria.place(x=25, y=300)
bateria = Entry(ventana)
bateria.place(x=25, y=330, width=170, height=30)

lbl_actualizacion = Label(ventana, text="Continuidad", font=("Helvetica Neue", 20, 'bold'))
lbl_actualizacion.place(x=300, y=300)
actualizacion = Entry(ventana)
actualizacion.place(x=300, y=330, width=170, height=30)

def insertar_lambda():
  if tamaño.get() == "":
    messagebox.showerror("Error", "El campo Tamaño no puede estar vacío")

  elif almacenamiento.get() == '':
    messagebox.showerror("Error", "El campo Almacenamiento Paterno no puede estar vacío")
      
  elif procesador.get() == '':
    messagebox.showerror("Error", "El campo Procesador no puede estar vacío")
           
  elif bateria.get() == '':
    messagebox.showerror("Error", "El campo Bateria no puede estar vacío")
        
  elif actualizacion.get() == '':
    messagebox.showerror("Error", "El campo Actualización no puede estar vacío")
  
  elif modelo.get() == '':
    messagebox.showerror("Error", "El campo Nombre del Producto no puede estar vacío")

  else:
    insertar()
    ventana.destroy()

def insertar():
  global file_path
  bd = pymysql.connect(
  host = "localhost",
  user = "root",
  passwd = "",
  db = "proyecto")

  cursor_sql = bd.cursor()  # Función para ejecutar los comandos de SQL

  #with open(imagen_seleccionada, 'rb') as f:
    #imagen_bytes = f.read()

  sql = "INSERT INTO iPhone_0 (Modelo, Imagen, Tamaño, Almacenamiento, Procesador, Bateria, Continuidad) VALUES ('{0}', '{1}', '{2}', '{3}', '{4}', '{5}', '{6}')"
  val = (modelo.get(), file_path, tamaño.get(), almacenamiento.get(), procesador.get(), bateria.get(), actualizacion.get())

  try:
    cursor_sql.execute(sql,val)
    bd.commit() # Guarda los datos de forma permanente en la BD
    messagebox.showinfo(message="Registro exitoso", title="AVISO")

  except:
    bd.rollback()
    messagebox.showerror(message="Error al dar de alta", title="ERROR")
    bd.close()

ventana.mainloop()