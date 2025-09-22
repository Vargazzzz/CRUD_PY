from conexion import *


class cClientes:

    def mostrarClientes():

        try:
            connect = cConexion.conexionBaseDeDatos()
            cursor = connect.cursor()
            cursor.execute("select * from clientes;")
            resultados = cursor.fetchall()
            connect.commit()
            connect.close()
            return resultados
        except mysql.connector.Error as error:
            print("Error al consultar los registros{}".format(error))

    def insertarCliente(ci, nombre, apellido, genero):

        try:
            connect = cConexion.conexionBaseDeDatos()
            cursor = connect.cursor()
            sql = "insert into clientes (ci,nombre,apellido,genero) values (%s,%s,%s,%s);"
            valores = (ci, nombre, apellido, genero)
            cursor.execute(sql, valores)
            connect.commit()
            print(cursor.rowcount, "Registro insertado")
            cursor.close()

        except mysql.connector.Error as error:
            print("Error al insertar el registro {}".format(error))

    def actualizarCliente(id, ci, nombre, apellido, genero):

        try:
            connect = cConexion.conexionBaseDeDatos()
            cursor = connect.cursor()
            sql = "update clientes set ci=%s, nombre=%s, apellido=%s, genero=%s where id=%s;"
            valores = (ci, nombre, apellido, genero, id)
            cursor.execute(sql, valores)
            connect.commit()
            print(cursor.rowcount, "Registro Actualizado")
            cursor.close()

        except mysql.connector.Error as error:
            print("Error al actualizar el registro {}".format(error))

    def eliminarCliente(id):

        try:
            connect = cConexion.conexionBaseDeDatos()
            cursor = connect.cursor()
            sql = "DELETE FROM clientes WHERE id = %s;"
            valores = (id,)
            cursor.execute(sql, valores)
            connect.commit()
            print(cursor.rowcount, "Registro eliminado")
            cursor.close()
            connect.close()
        except mysql.connector.Error as error:
            print("Error al eliminar el registro: {}".format(error))
