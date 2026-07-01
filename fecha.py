from datetime import datetime


def obtener_fecha():

    hoy = datetime.now()

    dias = [
        "Lunes", "Martes", "Miércoles", "Jueves",
        "Viernes", "Sábado", "Domingo"
    ]

    meses = [
        "Enero", "Febrero", "Marzo", "Abril",
        "Mayo", "Junio", "Julio", "Agosto",
        "Septiembre", "Octubre", "Noviembre", "Diciembre"
    ]

    return (
        f"{dias[hoy.weekday()]}\n"
        f"{hoy.day} de {meses[hoy.month-1]} de {hoy.year}"
    )