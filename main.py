# Programa para calcular sueldo neto en República Dominicana

# Constantes
TSS = 0.0304  # 3.04% seguridad social


# Función para calcular ISR con tabla anual
def calcular_isr(sueldo_mensual):
    sueldo_anual = sueldo_mensual * 12

    if sueldo_anual <= 416220:
        isr_anual = 0
    elif sueldo_anual <= 624329:
        excedente = sueldo_anual - 416220
        isr_anual = excedente * 0.15
    elif sueldo_anual <= 867123:
        excedente = sueldo_anual - 624329
        isr_anual = 31216 + (excedente * 0.20)
    else:
        excedente = sueldo_anual - 867123
        isr_anual = 79776 + (excedente * 0.25)

    return isr_anual / 12


# Datos del usuario
nombre = input("Ingrese el nombre del empleado: ")
sueldo_bruto = float(input("Ingrese el sueldo bruto mensual: "))

if sueldo_bruto <= 0:
    print("El sueldo debe ser mayor que 0")
    exit()

otros_descuentos = float(input("Ingrese otros descuentos (0 si no hay): "))

doble = input("¿Aplica doble sueldo? (si/no): ").lower()
bono = input("¿Aplica bonificación este mes? (si/no): ").lower()


# Bonificación dependiendo de los años
if bono == "si":
    anos = int(input("¿Cuántos años tiene en la empresa?: "))

    if anos >= 5:
        bonificacion = sueldo_bruto * 0.10
    elif anos >= 3:
        bonificacion = sueldo_bruto * 0.08
    else:
        bonificacion = sueldo_bruto * 0.05
else:
    bonificacion = 0


# Descuentos
descuento_tss = sueldo_bruto * TSS
descuento_isr = calcular_isr(sueldo_bruto)


# Sueldo neto
sueldo_neto = sueldo_bruto - descuento_tss - descuento_isr - otros_descuentos + bonificacion


# Doble sueldo
if doble == "si":
    doble_sueldo = sueldo_bruto
else:
    doble_sueldo = 0


# Total final
total_final = sueldo_neto + doble_sueldo


print("\n----- RESULTADOS -----")
print("Empleado:", nombre)
print("Sueldo Bruto:", sueldo_bruto)
print("Descuento TSS:", descuento_tss)
print("Retención ISR:", descuento_isr)
print("Otros Descuentos:", otros_descuentos)
print("Bonificación:", bonificacion)
print("Sueldo Neto:", sueldo_neto)
print("Doble Sueldo:", doble_sueldo)
print("TOTAL FINAL A RECIBIR:", total_final)