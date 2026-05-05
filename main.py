from configuration.data_base import check_connection, engine, SessionLocal
from sqlalchemy import text


def main():
    print("=" * 45)
    print("Prueba de conexion - Base de datos AudiFile")
    print("=" * 45)

    conexion_ok = check_connection()

    if not conexion_ok:
        print("No se pudo establecer conexion.")
        return

    print("\nInformacion del servidor:")
    with engine.connect() as conn:
        version = conn.execute(text("SELECT version()")).scalar()
        db_name = conn.execute(text("SELECT current_database()")).scalar()
        usuario = conn.execute(text("SELECT current_user")).scalar()

        print(f"  Base de datos : {db_name}")
        print(f"  Usuario       : {usuario}")
        print(f"  PostgreSQL    : {version.split(',')[0]}")

    print("\nProbando sesion activa...")
    db = SessionLocal()
    try:
        resultado = db.execute(text("SELECT NOW()")).scalar()
        print(f"  Hora del servidor: {resultado}")
        print("\nTodo funciona correctamente.")
    except Exception as e:
        print(f"Error durante la sesion: {e}")
    finally:
        db.close()

    print("=" * 45)


if __name__ == "__main__":
    main()