"""Endpoint de consulta de movimientos (VULNERABLE A PROPÓSITO, no reutilizar)."""
from flask import Blueprint, request

from app.repositorio import buscar_movimientos

bp = Blueprint("movimientos", __name__)


@bp.route("/movimientos")
def movimientos():
    # CWE-89: los filtros del usuario llegan sin validar a la capa de datos
    cuenta = request.args.get("cuenta", "")
    desde = request.args.get("desde", "2026-01-01")
    orden = request.args.get("orden", "fecha DESC")
    return {"movimientos": buscar_movimientos(cuenta, desde, orden)}
