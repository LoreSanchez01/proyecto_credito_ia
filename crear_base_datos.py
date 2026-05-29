import sqlite3

conexion = sqlite3.connect("clientes_credito.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id_cliente INTEGER PRIMARY KEY,
    nombre TEXT,
    ciudad TEXT,
    tipo_cliente TEXT
)
""")

clientes = [
    (1, "Ana López", "Latacunga", "Nuevo"),
    (2, "Carlos Pérez", "Quito", "Recurrente"),
    (3, "María Torres", "Ambato", "Nuevo"),
    (4, "Luis Gómez", "La Maná", "Recurrente"),
    (5, "Rosa Medina", "Quevedo", "Nuevo"),
    (6, "Pedro Castillo", "Quito", "Nuevo"),
    (7, "Elena Vargas", "Latacunga", "Recurrente"),
    (8, "Jorge Díaz", "La Maná", "Nuevo"),
    (9, "Diana Ruiz", "Ambato", "Recurrente"),
    (10, "Miguel Vera", "Quevedo", "Nuevo"),
    (11, "Paola Sánchez", "Quito", "Recurrente"),
    (12, "Andrés Molina", "La Maná", "Nuevo"),
    (13, "Lucía Bravo", "Latacunga", "Nuevo"),
    (14, "Fernando León", "Ambato", "Recurrente"),
    (15, "Carmen Ortiz", "Quevedo", "Recurrente")
]

cursor.executemany("""
INSERT OR REPLACE INTO clientes 
(id_cliente, nombre, ciudad, tipo_cliente)
VALUES (?, ?, ?, ?)
""", clientes)

conexion.commit()
conexion.close()

print("Base de datos creada correctamente.")