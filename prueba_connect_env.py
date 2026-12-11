"""Comprueba la conexion a una base de datos MySQL remota usando variables de .env

Establece una conexion mediante MySQL Connector/Python a partir de las
variables definidas en el archivo .env (DB_HOST, DB_NAME, DB_PORT, DB_USER, DB_PASSWORD)
consulta la version del servidor y el nombre de la base de datos
activa, y cierra los recursos de forma segura al finalizar

Requiere instalar:
    pip install mysql-connector-python python-dotenv

"""
import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

# Carga las variables de entorno desde el archivo .env
load_dotenv()

# Parametros de conexion obtenidos desde .env
user=os.getenv('DB_USER')
host=os.getenv('DB_HOST')
port=os.getenv('DB_PORT', '61031')
password=os.getenv('DB_PASSWORD')
database=os.getenv('DB_NOMBRE')

connection = None
cursor = None

try:
    if not all([user, host, port, password, database]):
        raise ValueError(
            'Faltan variables obligatorias en el archivo .env'
            '(DB_HOST, DB_NAME, DB_USER, DB_PASSWORD)'
        )

    # Solicitar una conexion al servidor con los parametros del .env
    connection = mysql.connector.connect(
    host=host,
    database=database,
    user=user,
    password=password,
    port=int(port)
    )

    # Ejecutar la consulta únicamente si la conexion está activa
    if connection.is_connected():
        db_info = connection.get_server_info()
        print('Connected to MySQL Server version' , db_info)

        cursor = connection.cursor()
        cursor.execute('SELECT DATABASE();')

        record = cursor.fetchone()
        print('connected to database: ', record)
except ValueError as ve:
    print('Configuration error:', ve)

except Error as e:
    print('Error while connecting to MySQL', e)

finally:
    if cursor is not None:
        cursor.close()
    if connection is not None and connection.is_connected():
        connection.close()
        print('MySQL connection is closed')
