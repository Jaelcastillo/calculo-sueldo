# ------------------------------------------------------------
# PROGRAMA: Cálculo de Sueldo Neto en República Dominicana
#
# Descripción:
# Este programa calcula el sueldo neto de un empleado tomando
# en cuenta varios factores del sistema laboral dominicano,
# como descuentos de seguridad social (TSS), impuesto sobre
# la renta (ISR), bonificación, doble sueldo y otros descuentos.
#
# El programa solicita al usuario información básica del empleado
# y luego realiza los cálculos necesarios para mostrar el total
# final que recibirá el trabajador.
#
# Datos que solicita el programa:
# - Nombre del empleado
# - Sueldo bruto mensual
# - Otros descuentos
# - Si aplica doble sueldo
# - Si aplica bonificación ese mes
# - Años que tiene el empleado en la empresa (si aplica bonificación)
#
# Cálculos realizados:
#
# 1. Seguridad Social (TSS)
# Se aplica un descuento del 3.04% del sueldo bruto mensual,
# correspondiente al aporte del empleado al sistema de
# seguridad social en la República Dominicana.
#
# 2. Impuesto Sobre la Renta (ISR)
# El ISR se calcula utilizando la escala anual establecida
# por la DGII y luego se convierte a un valor mensual.
#
# Escala anual:
# - Hasta RD$416,220 → Exento
# - RD$416,220.01 a RD$624,329 → 15% del excedente
# - RD$624,329.01 a RD$867,123 → RD$31,216 + 20% del excedente
# - Más de RD$867,123 → RD$79,776 + 25% del excedente
#
# 3. Bonificación
# Si el usuario indica que aplica bonificación ese mes,
# el programa pregunta cuántos años tiene el empleado en
# la empresa y calcula la bonificación según la antigüedad.
#
# Ejemplo utilizado en el programa:
# - Menos de 3 años → 5% del sueldo
# - 3 a 4 años → 8% del sueldo
# - 5 años o más → 10% del sueldo
#
# 4. Doble Sueldo
# Si el usuario indica que aplica doble sueldo, se suma
# un salario adicional al total final.
#
# Resultados que muestra el programa:
# - Sueldo bruto
# - Descuento TSS
# - Retención ISR
# - Otros descuentos
# - Bonificación (si aplica)
# - Sueldo neto
# - Doble sueldo (si aplica)
# - Total final a recibir
# ------------------------------------------------------------