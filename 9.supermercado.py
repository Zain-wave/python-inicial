print("SUPERMERCADO AHORROMAX")

precio_producto = 2000

cantidad = int(input("Ingrese cantidad de productos: "))

subtotal = cantidad * precio_producto
print(f"Subtotal: ${subtotal}")

descuento = 0
if cantidad >= 30:
    descuento = subtotal * 0.15
    print("Descuento aplicado: 15%")
elif cantidad >= 10:
    descuento = subtotal * 0.05
    print("Descuento aplicado: 5%")

total_descuento = subtotal - descuento
print(f"Total con descuento: ${total_descuento}")

envio = 0
if total_descuento < 50000:
    envio = 5000
    print("Costo de envio: $5000")

total_final = total_descuento + envio
print(f"TOTAL FINAL: ${total_final}")