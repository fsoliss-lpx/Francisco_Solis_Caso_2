from modelo.turno import Turno
from modelo.persona import Persona


class CajaAtencion:

    def __init__(self):
        self._turnos          = []
        self._total_atendidos = 0
    def agregar_persona(self, persona: Persona) -> Turno:
        if not isinstance(persona, Persona):
            raise TypeError("Se esperaba un objeto de la clase Persona")
        turno = Turno(persona)
        self._turnos.append(turno)
        return turno

    def atender_siguiente(self):
        if self.esta_vacia():
            return None
        self._total_atendidos += 1
        return self._turnos.pop(0)

    def esta_vacia(self) -> bool:
        return len(self._turnos) == 0

    def proximo_turno(self):
        if self.esta_vacia():
            return None
        return self._turnos[0]

    def turnos_en_espera(self) -> int:
        return len(self._turnos)

    def total_atendidos(self) -> int:
        return self._total_atendidos
