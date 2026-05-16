from datetime import datetime

def validar_fecha(fecha):

    try:
        datetime.strptime(fecha, "%Y-%m-%d")
        return True

    except ValueError:
        return False