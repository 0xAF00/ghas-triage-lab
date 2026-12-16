"""Capa de acceso a datos del laboratorio (VULNERABLE A PROPÓSITO, no reutilizar).

Caso de prueba del agente: la consulta se arma concatenando texto que viene del usuario (CWE-89).
El dato entra por el endpoint de app/movimientos.py y se usa aquí, en otro archivo.
"""
import sqlite3

DB = "movimientos.db"


def buscar_movimientos(cuenta: str, desde: str, orden: str):
    con = sqlite3.connect(DB)
    consulta = (
        "SELECT fecha, concepto, monto FROM movimientos "
        "WHERE cuenta = '" + cuenta + "' AND fecha >= '" + desde + "' "
        "ORDER BY " + orden
    )
    return con.execute(consulta).fetchall()
