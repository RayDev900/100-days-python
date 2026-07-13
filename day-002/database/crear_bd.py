import conectar_bd from conexion

conexion = conectar_bd()
cursor = conexion.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        email TEXT NOT NULL,
        contraseña TEXT NOT NULL,
        cargo TEXT NULL
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        precio INTEGER NOT NULL,
        cantidad INTEGER NOT NULL
    )
""")

conexion.close()