import psycopg2
from psycopg2 import extras
from fastapi import HTTPException
from fastapi.encoders import jsonable_encoder
from config.bd_config import get_db_connection
from utils.timezone_utils import get_fecha_actual
from models.reserva_model import Reserva

class ReservaController:

    def create_reserva(self, reserva: Reserva):
        conn = None
        cursor = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor(cursor_factory=extras.RealDictCursor)
            fecha_actual = get_fecha_actual()

            cursor.execute("""
                SELECT * FROM documento
                WHERE id_usuario = %s
            """, (reserva.id_usuario,))
            
            documento = cursor.fetchone()

            if not documento:
                raise HTTPException(
                    status_code=400,
                    detail="El usuario no tiene ningún documento registrado, no se puede crear la reserva."
                )

            query = """
                INSERT INTO reserva (
                    id_usuario,
                    date_start,
                    date_end,
                    estado,
                    date_created,
                    date_updated
                ) VALUES (%s, %s, %s, %s, %s, %s)
                RETURNING id_reserva
            """
            values = (
                reserva.id_usuario,
                reserva.date_start,
                reserva.date_end,
                reserva.estado,
                fecha_actual,
                fecha_actual
            )

            cursor.execute(query, values)
            new_id = cursor.fetchone()["id_reserva"]
            conn.commit()

            return {
                "success": True,
                "message": "Reserva creada correctamente.",
                "id_reserva": new_id
            }

        except psycopg2.Error as err:
            if conn:
                conn.rollback()
            raise HTTPException(
                status_code=500,
                detail=f"Error al crear la reserva: {err}"
            )

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    def get_reservas(self):
        conn = None
        cursor = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor(cursor_factory=extras.RealDictCursor)

            cursor.execute("SELECT * FROM reserva")
            data = cursor.fetchall()

            if not data:
                raise HTTPException(
                    status_code=404,
                    detail="No hay reservas registradas."
                )

            return {
                "success": True,
                "data": jsonable_encoder(data)
            }

        except psycopg2.Error as err:
            raise HTTPException(
                status_code=500,
                detail=f"Error al obtener reservas: {err}"
            )

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    def get_reserva_by_id(self, id_reserva: int):
        conn = None
        cursor = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor(cursor_factory=extras.RealDictCursor)

            cursor.execute("""
                SELECT * FROM reserva
                WHERE id_reserva = %s
            """, (id_reserva,))

            data = cursor.fetchone()

            if not data:
                raise HTTPException(
                    status_code=404,
                    detail="Reserva no encontrada."
                )

            return {
                "success": True,
                "data": jsonable_encoder(data)
            }

        except psycopg2.Error as err:
            raise HTTPException(
                status_code=500,
                detail=f"Error al obtener la reserva: {err}"
            )

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()