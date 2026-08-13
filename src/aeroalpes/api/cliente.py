import json

from flask import Response, request
from sqlalchemy.exc import NoResultFound

import aeroalpes.seedwork.presentacion.api as api
from aeroalpes.modulos.cliente.aplicacion.mapeadores import MapeadorClienteNaturalDTOJson
from aeroalpes.modulos.cliente.aplicacion.servicios import ServicioCliente
from aeroalpes.seedwork.dominio.excepciones import ExcepcionDominio

bp = api.crear_blueprint('cliente', '/cliente')


def _respuesta_error(excepcion, status: int) -> Response:
    return Response(
        json.dumps(dict(error=str(excepcion))),
        status=status,
        mimetype='application/json',
    )


@bp.route('/usuario', methods=('POST',))
def registrar_usuario():
    try:
        map_cliente = MapeadorClienteNaturalDTOJson()
        cliente_dto = map_cliente.externo_a_dto(request.json)

        servicio = ServicioCliente()
        dto_final = servicio.registrar_usuario(cliente_dto)

        return map_cliente.dto_a_externo(dto_final)
    except ExcepcionDominio as e:
        return _respuesta_error(e, 400)


@bp.route('/usuario/<id>', methods=('GET',))
def obtener_usuario(id):
    try:
        servicio = ServicioCliente()
        dto_final = servicio.obtener_cliente_por_id(id)
        return MapeadorClienteNaturalDTOJson().dto_a_externo(dto_final)
    except (ExcepcionDominio, NoResultFound, ValueError) as e:
        return _respuesta_error(e, 404)


@bp.route('/usuario/<id>/metodos-pago', methods=('POST',))
def agregar_metodo_pago(id):
    try:
        map_cliente = MapeadorClienteNaturalDTOJson()
        metodo_pago_dto = map_cliente.metodo_pago_externo_a_dto(request.json)

        servicio = ServicioCliente()
        dto_final = servicio.agregar_metodo_pago(id, metodo_pago_dto)

        return map_cliente.dto_a_externo(dto_final)
    except ExcepcionDominio as e:
        return _respuesta_error(e, 400)
    except (NoResultFound, ValueError) as e:
        return _respuesta_error(e, 404)


@bp.route('/usuario/<id>/metodos-pago/<token>', methods=('PUT',))
def modificar_metodo_pago(id, token):
    try:
        nuevo_nombre = (request.json or {}).get('nombre', '')

        servicio = ServicioCliente()
        dto_final = servicio.modificar_metodo_pago(id, token, nuevo_nombre)

        return MapeadorClienteNaturalDTOJson().dto_a_externo(dto_final)
    except ExcepcionDominio as e:
        return _respuesta_error(e, 400)
    except (NoResultFound, ValueError) as e:
        return _respuesta_error(e, 404)


@bp.route('/usuario/<id>/metodos-pago/<token>', methods=('DELETE',))
def eliminar_metodo_pago(id, token):
    try:
        servicio = ServicioCliente()
        dto_final = servicio.eliminar_metodo_pago(id, token)

        return MapeadorClienteNaturalDTOJson().dto_a_externo(dto_final)
    except ExcepcionDominio as e:
        return _respuesta_error(e, 400)
    except (NoResultFound, ValueError) as e:
        return _respuesta_error(e, 404)
