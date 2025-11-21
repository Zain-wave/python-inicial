print("RESTAURANTE 'EL SABOR COLOMBIANO'")

precio_menu = 12000
precio_bebida = 3000
iva = 0.08

print(f"Menu del dia: ${precio_menu}")
print(f"Bebida: ${precio_bebida} (opcional)")

subtotal = precio_menu

bebida = input("Desea agregar bebida? (si/no): ").lower()
if bebida == "si" or bebida == "sí":
    subtotal += precio_bebida
    print("Bebida agregada")
else:
    print("Sin bebida")

print(f"Subtotal: ${subtotal}")

iva_calculado = subtotal * iva
total = subtotal + iva_calculado

print(f"IVA (8%): ${iva_calculado:.0f}")
print(f"TOTAL A PAGAR: ${total:.0f}")