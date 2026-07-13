import sqlite3

def conectar_bd():
    conexion = sqlite3.connect('day-002.db')
    return conexion