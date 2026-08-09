"""Mapeadores para la capa de infrastructura del dominio de cliente

En este archivo usted encontrará los diferentes mapeadores
encargados de la transformación entre formatos de dominio y DTOs

"""

import uuid

from aeroalpes.modulos.cliente.dominio.entidades import ClienteNatural
from aeroalpes.modulos.cliente.dominio.objetos_valor import (
    Cedula,
    Email,
    MetodosPago,
    Nombre,
    TipoMetodoPago,
    TokenSeguridad,
)
from aeroalpes.seedwork.dominio.objetos_valor import Ciudad, Codigo, Pais
from aeroalpes.seedwork.dominio.repositorios import Mapeador

from .dto import ClienteNatural as ClienteNaturalDTO
from .dto import MetodoPago as MetodoPagoDTO


class MapeadorClienteNatural(Mapeador):

    def obtener_tipo(self) -> type:
        return ClienteNatural

    def entidad_a_dto(self, entidad: ClienteNatural) -> ClienteNaturalDTO:
        cliente_dto = ClienteNaturalDTO()
        cliente_dto.id = str(entidad.id)
        cliente_dto.nombres = entidad.nombre.nombres
        cliente_dto.apellidos = entidad.nombre.apellidos
        cliente_dto.email_address = entidad.email.address
        cliente_dto.email_dominio = entidad.email.dominio
        cliente_dto.es_empresarial = entidad.email.es_empresarial
        cliente_dto.cedula_numero = entidad.cedula.numero
        cliente_dto.ciudad_codigo = entidad.cedula.ciudad.codigo.codigo
        cliente_dto.ciudad_nombre = entidad.cedula.ciudad.nombre
        cliente_dto.pais_codigo = entidad.cedula.ciudad.pais.codigo.codigo
        cliente_dto.pais_nombre = entidad.cedula.ciudad.pais.nombre
        cliente_dto.fecha_nacimiento = entidad.fecha_nacimiento
        cliente_dto.fecha_creacion = entidad.fecha_creacion
        cliente_dto.fecha_actualizacion = entidad.fecha_actualizacion
        cliente_dto.metodos_pago = [
            self._metodo_pago_a_dto(entidad.id, metodo)
            for metodo in entidad.metodos_pago
        ]

        return cliente_dto

    def dto_a_entidad(self, dto: ClienteNaturalDTO) -> ClienteNatural:
        pais = Pais(codigo=Codigo(dto.pais_codigo), nombre=dto.pais_nombre)
        ciudad = Ciudad(
            pais=pais, codigo=Codigo(dto.ciudad_codigo), nombre=dto.ciudad_nombre
        )

        cliente = ClienteNatural(
            nombre=Nombre(nombres=dto.nombres, apellidos=dto.apellidos),
            email=Email(
                address=dto.email_address,
                dominio=dto.email_dominio,
                es_empresarial=dto.es_empresarial,
            ),
            cedula=Cedula(numero=dto.cedula_numero, ciudad=ciudad),
            fecha_nacimiento=dto.fecha_nacimiento,
            fecha_creacion=dto.fecha_creacion,
            fecha_actualizacion=dto.fecha_actualizacion,
            metodos_pago=[
                self._dto_a_metodo_pago(metodo_dto) for metodo_dto in dto.metodos_pago
            ],
        )
        cliente._id = uuid.UUID(dto.id)

        return cliente

    def _metodo_pago_a_dto(
        self, cliente_id: uuid.UUID, metodo: MetodosPago
    ) -> MetodoPagoDTO:
        metodo_dto = MetodoPagoDTO()
        metodo_dto.cliente_id = str(cliente_id)
        metodo_dto.tipo = metodo.tipo.name
        metodo_dto.nombre = metodo.nombre
        metodo_dto.token_seguridad = metodo.token_seguridad.valor
        metodo_dto.datos_ofuscados = metodo.datos_ofuscados
        return metodo_dto

    def _dto_a_metodo_pago(self, metodo_dto: MetodoPagoDTO) -> MetodosPago:
        return MetodosPago(
            tipo=TipoMetodoPago[metodo_dto.tipo],
            nombre=metodo_dto.nombre,
            token_seguridad=TokenSeguridad(valor=metodo_dto.token_seguridad),
            datos_ofuscados=metodo_dto.datos_ofuscados,
        )
