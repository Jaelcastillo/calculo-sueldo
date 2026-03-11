# Calculadora de Sueldo Neto - República Dominicana



## Descripción

Este programa calcula el **sueldo neto** de un empleado en **República Dominicana** considerando todos los aspectos legales y laborales del sistema dominicano. Realiza cálculos precisos de descuentos obligatorios y beneficios adicionales.

### Características principales

- Calculo de descuentos de **Seguridad Social (TSS)** - 3.04%
- Calculo del **Impuesto Sobre la Renta (ISR)** según escala DGII
- Calculo de **bonificación** por años en la empresa
- Inclusión de **doble sueldo** (cuando aplica)
- Descuentos adicionales personalizados
- Interfaz interactiva por consola

## Datos que solicita el programa

| Dato | Descripción |
|------|-------------|
| Nombre del empleado | Identificación del trabajador |
| Sueldo bruto mensual | Salario base antes de descuentos |
| Otros descuentos | Descuentos adicionales voluntarios |
| Doble sueldo | Si aplica este mes (Sí/No) |
| Bonificación | Si aplica este mes (Sí/No) |
| Años en la empresa | Para calcular el porcentaje de bonificación |

## Calculos realizados

### Seguridad Social (TSS)
- **Tasa aplicada:** 3.04% del sueldo bruto mensual
- Corresponde al aporte del empleado al sistema de seguridad social dominicano

### Impuesto Sobre la Renta (ISR)
Calculado según la **escala anual de la DGII** y convertido a valor mensual:

| Rango Anual (RDS) | Tasa | Calculo |
|-------------------|------|---------|
| Hasta 416,220 | 0% | Exento |
| 416,220.01 - 624,329 | 15% | 15% del excedente |
| 624,329.01 - 867,123 | 20% | 31,216 + 20% del excedente |
| Mas de 867,123 | 25% | 79,776 + 25% del excedente |

### Bonificación por antigüedad

| Años en la empresa | Porcentaje |
|-------------------|------------|
| Menos de 3 años | 5% del sueldo |
| 3 a 4 años | 8% del sueldo |
| 5 años o mas | 10% del sueldo |

### Doble Sueldo
- Si aplica, se suma un **salario adicional** al total final

## Resultados que muestra el programa
