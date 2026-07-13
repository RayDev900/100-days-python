from database.conexion import conectar_bd

conexion = conectar_bd()
cursor = conexion.cursor()

class Usuario:
    def __init__(self, nombre, email, contraseña, cargo):
        self.nombre = nombre
        self.email = email
        self.cargo = cargo
        self.contraseña = contraseña

