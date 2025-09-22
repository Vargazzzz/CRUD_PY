# pip install mysql-connector-python
import mysql.connector


class cConexion:

    def conexionBaseDeDatos():
        try:

            conexion = mysql.connector.connect(user='root',
                                               password='javargas27',
                                               host='127.0.0.1',
                                               database='clientesBD',
                                               port='3306')
            print("Conexion correcta")

            return conexion

        except mysql.connector.Error as error:
            print("Error al concetarse a la base de datos {}".format(error))

            return conexion

    conexionBaseDeDatos()
