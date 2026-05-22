from modelo.persona import Persona
from modelo.turno import Turno
from modelo.caja_atencion import CajaAtencion


def main():

    caja = CajaAtencion()

    personas = [
        Persona("Francisco Solis",  "0707268695"),
        Persona("Mario velez",      "0902223344"),
        Persona("Fernanda Reyes",   "0903334455"),
        Persona("Sofía Martínez",   "0904445566"),
    ]

    print("\nRegistro de personas\n")
    for persona in personas:
        turno = caja.agregar_persona(persona)
        print(f"  >> Ticket asignado: {turno}")

    print(f"\n  Turnos en espera:            {caja.turnos_en_espera()}")
    print(f"  Próximo en ser atendido:     {caja.proximo_turno()}")

  
    print()
    print("   ATENCIÓN EN VENTANILLA")
    
    print("\nAtendiendo a las primeras 2 personas \n")
    for _ in range(2):
        turno = caja.atender_siguiente()
        print(f"  [VENTANILLA] {turno} ha sido atendido/a.")

    print(f"\n  Turnos en espera:            {caja.turnos_en_espera()}")
    print(f"  Próximo en ser atendido:     {caja.proximo_turno()}")
    print(f"  Total atendidos:             {caja.total_atendidos()}")
   
    print()
    print("\nAtendiendo turnos restantes\n")
    while not caja.esta_vacia():
        turno = caja.atender_siguiente()
        print(f"  [VENTANILLA] {turno} ha sido atendido/a.")

    print(f"\n  Total atendidos esta sesión: {caja.total_atendidos()}")
    print("\n  Todos los turnos han sido atendidos.")
  
    print()

    print(" EN caso que la cola este vacia")
  
    print(f"\n  esta_vacia():                {caja.esta_vacia()}")
    print(f"  atender_siguiente():         {caja.atender_siguiente()}")
    print(f"  proximo_turno():             {caja.proximo_turno()}")
    print(f"  turnos_en_espera():          {caja.turnos_en_espera()}")
    print(f"  total_atendidos():           {caja.total_atendidos()}")

    print()
    print("  Reinicio")
    
    Turno.reiniciar_contador()
    caja2 = CajaAtencion()

    nuevas = [
        Persona("Rosa Intriago",  "0905556677"),
        Persona("Marco Leon",     "0906667788"),
    ]

    print("\n Creamos 2 personas y se reinicia los turnos\n")
    for persona in nuevas:
        turno = caja2.agregar_persona(persona)
        print(f"  >> Ticket asignado: {turno}")

    print()


main()