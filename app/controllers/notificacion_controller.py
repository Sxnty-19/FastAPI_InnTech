import psycopg2
from psycopg2 import extras
from fastapi import HTTPException
from fastapi.encoders import jsonable_encoder
from config.bd_config import get_db_connection
from utils.timezone_utils import get_fecha_actual
from models.notificacion_model import Notificacion

class NotificacionController:

    def create_notificacion(self, notificacion: Notificacion):
        conn = None
        cursor = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            fecha_actual = get_fecha_actual()

            query = """
                INSERT INTO notificacion (
                    id_usuario,
                    id_habitacion,
                    descripcion,
                    estado,
                    date_created,
                    date_updated
                ) VALUES (%s, %s, %s, %s, %s, %s)
                RETURNING id_notificacion
            """
            values = (
                notificacion.id_usuario,
                notificacion.id_habitacion,
                notificacion.descripcion,
                notificacion.estado,
                fecha_actual,
                fecha_actual
            )

            cursor.execute(query, values)
            new_id = cursor.fetchone()[0]
            conn.commit()

            return {
                "success": True,
                "message": "Notificación creada correctamente.",
                "id_notificacion": new_id
            }

        except psycopg2.Error as err:
            if conn:
                conn.rollback()
            raise HTTPException(
                status_code=500,
                detail=f"Error al crear notificación: {err}"
            )

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    def get_notificaciones(self):
        conn = None
        cursor = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor(cursor_factory=extras.RealDictCursor)

            cursor.execute("SELECT * FROM notificacion")
            data = cursor.fetchall()

            if not data:
                raise HTTPException(
                    status_code=404,
                    detail="No hay notificaciones registradas."
                )

            return {
                "success": True,
                "data": jsonable_encoder(data)
            }

        except psycopg2.Error as err:
            raise HTTPException(
                status_code=500,
                detail=f"Error al obtener notificaciones: {err}"
            )

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    def get_notificacion_by_id(self, id_notificacion: int):
        conn = None
        cursor = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor(cursor_factory=extras.RealDictCursor)

            cursor.execute("""
                SELECT * FROM notificacion
                WHERE id_notificacion = %s
            """, (id_notificacion,))

            data = cursor.fetchone()

            if not data:
                raise HTTPException(
                    status_code=404,
                    detail="Notificación no encontrada."
                )

            return {
                "success": True,
                "data": jsonable_encoder(data)
            }

        except psycopg2.Error as err:
            raise HTTPException(
                status_code=500,
                detail=f"Error al obtener notificación: {err}"
            )

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()