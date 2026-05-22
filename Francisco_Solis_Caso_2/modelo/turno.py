from modelo.persona import Persona
class Turno:
    
    _contador: int = 0

    def __init__(self, persona: Persona):
        Turno._contador += 1
        self._numero  = Turno._contador
        self._persona = persona
    @property
    def numero(self) -> int:
        return self._numero

    @property
    def persona(self) -> Persona:
        return self._persona

    
    @classmethod
    def reiniciar_contador(cls) -> None:
        cls._contador = 0
    def __str__(self) -> str:
        return f"Turno #{self._numero} — {self._persona}"