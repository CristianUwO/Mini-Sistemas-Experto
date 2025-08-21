def sistema_experto_automotriz():
    """
    Mini sistema experto para diagnosticar fallas comunes en un automóvil.
    """
    print("*************************************************")
    print("*     Sistema de Diagnóstico de Fallas     *")
    print("*************************************************")
    print("Responde a las siguientes preguntas para encontrar la posible causa del problema.")

    arranca = input("¿El auto arranca? (si/no): ").lower()

    if arranca == 'no':
        luces = input("¿Las luces del tablero están encendidas? (si/no): ").lower()
        if luces == 'no':
            print("\n>> Diagnóstico: Posible causa: Batería descargada o terminales sucios/sueltos.")
        elif luces == 'si':
            print("\n>> Diagnóstico: Posible causa: Fallo en el motor de arranque (burro).")
        else:
            print("\nRespuesta no válida. Por favor, reinicia el diagnóstico.")

    elif arranca == 'si':
        print("\nEl auto arranca. Ahora describe el problema:")
        print("1. El auto se apaga al acelerar.")
        print("2. El auto emite humo visible por el escape.")

        problema = input("Elige una opción (1 o 2): ")

        if problema == '1':
            print("\n>> Diagnóstico: Posible causa: Problema en el suministro de combustible (filtro tapado, bomba de gasolina defectuosa).")
        elif problema == '2':
            color_humo = input("¿De qué color es el humo? (negro/blanco): ").lower()
            if color_humo == 'negro':
                print("\n>> Diagnóstico: Posible causa: Mezcla rica de combustible (exceso de gasolina), posiblemente por inyectores sucios o un sensor de oxígeno defectuoso.")
            elif color_humo == 'blanco':
                print("\n>> Diagnóstico: Posible causa: Falla en la junta de culata (el motor está quemando refrigerante). ¡Atención! Esta es una falla grave.")
            else:
                print("\nRespuesta no válida. Por favor, reinicia el diagnóstico.")
        else:
            print("\nOpción no válida. Por favor, reinicia el diagnóstico.")

    else:
        print("\nRespuesta no válida. Por favor, responde 'si' o 'no'.")

if __name__ == "__main__":
    sistema_experto_automotriz()