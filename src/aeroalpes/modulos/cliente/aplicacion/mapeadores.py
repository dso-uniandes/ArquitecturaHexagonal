from datetime import datetime

from aeroalpes.modulos.cliente.aplicacion.dto import ClienteNaturalDTO, MetodoPagoDTO
from aeroalpes.modulos.cliente.dominio.entidades import ClienteNatural
from aeroalpes.modulos.cliente.dominio.objetos_valor import (
    Cedula,
    Email,
    MetodosPago,
    Nombre,
    TipoMetodoPago,
    TokenSeguridad,
)
from aeroalpes.seedwork.aplicacion.dto import Mapeador as AppMap
from aeroalpes.seedwork.dominio.objetos_valor import Ciudad, Codigo, Pais
from aeroalpes.seedwork.dominio.repositorios import Mapeador as RepMap


class MapeadorClienteNaturalDTOJson(AppMap):
    def externo_a_dto(self, externo: dict) -> ClienteNaturalDTO:
        ciudad = externo.get("ciudad", {})
        pais = ciudad.get("pais", {})

        metodos_pago = [
            MetodoPagoDTO(
                tipo=metodo.get("tipo", ""),
                nombre=metodo.get("nombre", ""),
                token_seguridad=metodo.get("token_seguridad", ""),
                datos_ofuscados=metodo.get("datos_ofuscados", ""),
            )
            for metodo in externo.get("metodos_pago", [])
        ]

        return ClienteNaturalDTO(
            nombres=externo.get("nombres", ""),
            apellidos=externo.get("apellidos", ""),
            email_address=externo.get("email_address", ""),
            email_dominio=externo.get("email_dominio", ""),
            es_empresarial=externo.get("es_empresarial", False),
            cedula_numero=externo.get("cedula_numero", 0),
            ciudad_codigo=ciudad.get("codigo", ""),
            ciudad_nombre=ciudad.get("nombre", ""),
            pais_codigo=pais.get("codigo", ""),
            pais_nombre=pais.get("nombre", ""),
            fecha_nacimiento=externo.get("fecha_nacimiento", ""),
            metodos_pago=metodos_pago,
        )

    def metodo_pago_externo_a_dto(self, externo: dict) -> MetodoPagoDTO:
        return MetodoPagoDTO(
            tipo=externo.get("tipo", ""),
            nombre=externo.get("nombre", ""),
            token_seguridad=externo.get("token_seguridad", ""),
            datos_ofuscados=externo.get("datos_ofuscados", ""),
        )

    def dto_a_externo(self, dto: ClienteNaturalDTO) -> dict:
        return {
            "id": dto.id,
            "nombres": dto.nombres,
            "apellidos": dto.apellidos,
            "email_address": dto.email_address,
            "email_dominio": dto.email_dominio,
            "es_empresarial": dto.es_empresarial,
            "cedula_numero": dto.cedula_numero,
            "ciudad": {
                "codigo": dto.ciudad_codigo,
                "nombre": dto.ciudad_nombre,
                "pais": {
                    "codigo": dto.pais_codigo,
                    "nombre": dto.pais_nombre,
                },
            },
            "fecha_nacimiento": dto.fecha_nacimiento,
            "fecha_creacion": dto.fecha_creacion,
            "fecha_actualizacion": dto.fecha_actualizacion,
            "metodos_pago": [
                {
                    "tipo": metodo.tipo,
                    "nombre": metodo.nombre,
                    "token_seguridad": metodo.token_seguridad,
                    "datos_ofuscados": metodo.datos_ofuscados,
                }
                for metodo in dto.metodos_pago
            ],
        }


class MapeadorClienteNatural(RepMap):
    _FORMATO_FECHA = "%Y-%m-%d"

    def obtener_tipo(self) -> type:
        return ClienteNatural

    def entidad_a_dto(self, entidad: ClienteNatural) -> ClienteNaturalDTO:
        return ClienteNaturalDTO(
            id=str(entidad.id),
            nombres=entidad.nombre.nombres,
            apellidos=entidad.nombre.apellidos,
            email_address=entidad.email.address,
            email_dominio=entidad.email.dominio,
            es_empresarial=entidad.email.es_empresarial,
            cedula_numero=entidad.cedula.numero,
            ciudad_codigo=entidad.cedula.ciudad.codigo.codigo,
            ciudad_nombre=entidad.cedula.ciudad.nombre,
            pais_codigo=entidad.cedula.ciudad.pais.codigo.codigo,
            pais_nombre=entidad.cedula.ciudad.pais.nombre,
            fecha_nacimiento=entidad.fecha_nacimiento.strftime(self._FORMATO_FECHA),
            fecha_creacion=entidad.fecha_creacion.strftime(self._FORMATO_FECHA),
            fecha_actualizacion=entidad.fecha_actualizacion.strftime(
                self._FORMATO_FECHA
            ),
            metodos_pago=[
                self._metodo_pago_a_dto(metodo) for metodo in entidad.metodos_pago
            ],
        )

    def dto_a_entidad(self, dto: ClienteNaturalDTO) -> ClienteNatural:
        pais = Pais(codigo=Codigo(dto.pais_codigo), nombre=dto.pais_nombre)
        ciudad = Ciudad(
            pais=pais, codigo=Codigo(dto.ciudad_codigo), nombre=dto.ciudad_nombre
        )

        fecha_nacimiento = (
            datetime.strptime(dto.fecha_nacimiento, self._FORMATO_FECHA)
            if dto.fecha_nacimiento
            else datetime.now()
        )

        return ClienteNatural(
            nombre=Nombre(nombres=dto.nombres, apellidos=dto.apellidos),
            email=Email(
                address=dto.email_address,
                dominio=dto.email_dominio,
                es_empresarial=dto.es_empresarial,
            ),
            cedula=Cedula(numero=dto.cedula_numero, ciudad=ciudad),
            fecha_nacimiento=fecha_nacimiento,
            metodos_pago=[
                self.dto_a_metodo_pago(metodo_dto) for metodo_dto in dto.metodos_pago
            ],
        )

    def dto_a_metodo_pago(self, dto: MetodoPagoDTO) -> MetodosPago:
        tipo = (
            TipoMetodoPago[dto.tipo]
            if dto.tipo in TipoMetodoPago.__members__
            else TipoMetodoPago(dto.tipo)
        )

        return MetodosPago(
            tipo=tipo,
            nombre=dto.nombre,
            token_seguridad=TokenSeguridad(valor=dto.token_seguridad),
            datos_ofuscados=dto.datos_ofuscados,
        )

    def _metodo_pago_a_dto(self, metodo: MetodosPago) -> MetodoPagoDTO:
        return MetodoPagoDTO(
            tipo=metodo.tipo.name,
            nombre=metodo.nombre,
            token_seguridad=metodo.token_seguridad.valor,
            datos_ofuscados=metodo.datos_ofuscados,
        )
