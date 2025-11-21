print("EMPRESA TECNOPLUS - EVALUACION")

while True:
    try:
        tecnica = float(input("Ingrese nota prueba tecnica (0.0-5.0): "))
        if tecnica < 0.0 or tecnica > 5.0:
            print("Error: La nota debe estar entre 0.0 y 5.0")
            continue
            
        logica = float(input("Ingrese nota prueba logica (0.0-5.0): "))
        if logica < 0.0 or logica > 5.0:
            print("Error: La nota debe estar entre 0.0 y 5.0")
            continue
            
        break
    except ValueError:
        print("Error: Ingrese un numero valido")

nota_final = (tecnica * 0.7) + (logica * 0.3)

print(f"Nota final: {nota_final:.1f}")

if nota_final >= 3:
    print("Resultado: Aprobado")
elif nota_final >= 2:
    print("Resultado: Revision")
else:
    print("Resultado: Reprobado")