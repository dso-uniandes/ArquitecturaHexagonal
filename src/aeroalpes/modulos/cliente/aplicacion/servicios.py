from uuid import UUID

from aeroalpes.modulos.cliente.dominio.entidades import ClienteNatural
from aeroalpes.modulos.cliente.dominio.fabricas import FabricaCliente
from aeroalpes.modulos.cliente.dominio.reglas import EmailUnico
from aeroalpes.modulos.cliente.dominio.repositorios import RepositorioClientesNaturales
from aeroalpes.modulos.cliente.infraestructura.fabricas import FabricaRepositorio
from aeroalpes.seedwork.aplicacion.servicios import Servicio

from .dto import ClienteNaturalDTO, MetodoPagoDTO
from .mapeadores import MapeadorClienteNatural


class ServicioCliente(Servicio):

    def __init__(self):
        self._fabrica_repositorio: FabricaRepositorio = FabricaRepositorio()
        self._fabrica_cliente: FabricaCliente = FabricaCliente()

    @property
    def fabrica_repositorio(self):
        return self._fabrica_repositorio

    @property
    def fabrica_cliente(self):
        return self._fabrica_cliente

    def registrar_usuario(self, cliente_dto: ClienteNaturalDTO) -> ClienteNaturalDTO:
        repositorio = self.fabrica_repositorio.crear_objeto(RepositorioClientesNaturales)

        cliente_existente = repositorio.obtener_por_email(
            cliente_dto.email_address, cliente_dto.email_dominio
        )
        self.fabrica_cliente.validar_regla(EmailUnico(cliente_existente))

        cliente: ClienteNatural = self.fabrica_cliente.crear_objeto(
            cliente_dto, MapeadorClienteNatural()
        )
        repositorio.agregar(cliente)

        return self.fabrica_cliente.crear_objeto(cliente, MapeadorClienteNatural())

    def obtener_cliente_por_id(self, id) -> ClienteNaturalDTO:
        repositorio = self.fabrica_repositorio.crear_objeto(RepositorioClientesNaturales)
        cliente = repositorio.obtener_por_id(UUID(str(id)))
        return self.fabrica_cliente.crear_objeto(cliente, MapeadorClienteNatural())

    def agregar_metodo_pago(
        self, cliente_id, metodo_pago_dto: MetodoPagoDTO
    ) -> ClienteNaturalDTO:
        repositorio = self.fabrica_repositorio.crear_objeto(RepositorioClientesNaturales)
        cliente = repositorio.obtener_por_id(UUID(str(cliente_id)))

        metodo_pago = MapeadorClienteNatural().dto_a_metodo_pago(metodo_pago_dto)
        cliente.agregar_metodo_pago(metodo_pago)

        repositorio.actualizar(cliente)
        return self.fabrica_cliente.crear_objeto(cliente, MapeadorClienteNatural())

    def modificar_metodo_pago(
        self, cliente_id, token: str, nuevo_nombre: str
    ) -> ClienteNaturalDTO:
        repositorio = self.fabrica_repositorio.crear_objeto(RepositorioClientesNaturales)
        cliente = repositorio.obtener_por_id(UUID(str(cliente_id)))
        cliente.modificar_nombre_metodo_pago(token, nuevo_nombre)
        repositorio.actualizar(cliente)
        return self.fabrica_cliente.crear_objeto(cliente, MapeadorClienteNatural())

    def eliminar_metodo_pago(self, cliente_id, token: str) -> ClienteNaturalDTO:
        repositorio = self.fabrica_repositorio.crear_objeto(RepositorioClientesNaturales)
        cliente = repositorio.obtener_por_id(UUID(str(cliente_id)))
        cliente.eliminar_metodo_pago(token)
        repositorio.actualizar(cliente)
        return self.fabrica_cliente.crear_objeto(cliente, MapeadorClienteNatural())
