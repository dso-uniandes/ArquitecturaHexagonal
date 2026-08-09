from dataclasses import dataclass, field

from aeroalpes.seedwork.aplicacion.dto import DTO


@dataclass(frozen=True)
class MetodoPagoDTO(DTO):
    tipo: str
    nombre: str
    token_seguridad: str
    datos_ofuscados: str


@dataclass(frozen=True)
class ClienteNaturalDTO(DTO):
    id: str = field(default_factory=str)
    nombres: str = field(default_factory=str)
    apellidos: str = field(default_factory=str)
    email_address: str = field(default_factory=str)
    email_dominio: str = field(default_factory=str)
    es_empresarial: bool = False
    cedula_numero: int = 0
    ciudad_codigo: str = field(default_factory=str)
    ciudad_nombre: str = field(default_factory=str)
    pais_codigo: str = field(default_factory=str)
    pais_nombre: str = field(default_factory=str)
    fecha_nacimiento: str = field(default_factory=str)
    fecha_creacion: str = field(default_factory=str)
    fecha_actualizacion: str = field(default_factory=str)
    metodos_pago: list[MetodoPagoDTO] = field(default_factory=list)
