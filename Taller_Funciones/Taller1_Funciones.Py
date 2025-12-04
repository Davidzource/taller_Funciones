# ============================================================================
# EJERCICIOS BÁSICOS
# ============================================================================

# a. Función sin parámetros ni retorno
def saludar():
    """Función sin parámetros ni retorno"""
    print("¡Hola! Bienvenido al sistema.")
    print("Esta función no recibe parámetros ni devuelve valores.")

# b. Función con parámetros pero sin retorno
def mostrar_suma(a, b):
    """Función con parámetros pero sin retorno"""
    resultado = a + b
    print(f"La suma de {a} y {b} es: {resultado}")

# c. Función calcular_iva con parámetro y retorno
def calcular_iva(valor_venta, tasa_iva=0.19):
    """Calcula el IVA de una venta"""
    iva = valor_venta * tasa_iva
    return iva

# d. Programa que calcula el IVA solicitando datos al usuario
def programa_calcular_iva():
    """Programa completo para calcular IVA"""
    print("\n" + "="*50)
    print("PROGRAMA PARA CALCULAR IVA")
    print("="*50)
    
    try:
        subtotal = float(input("Ingrese el subtotal de la compra: $"))
        iva = calcular_iva(subtotal)
        print(f"\nDetalle de la compra:")
        print(f"Subtotal: ${subtotal:,.2f}")
        print(f"IVA (19%): ${iva:,.2f}")
        print(f"Total: ${subtotal + iva:,.2f}")
        return iva
    except ValueError:
        print("Error: Debe ingresar un valor numérico válido.")
        return 0

# e. Función calcular_total con parámetros y retorno
def calcular_total(subtotal, iva):
    """Calcula el total a pagar sumando subtotal e IVA"""
    total = subtotal + iva
    return total

# Programa principal para el punto f
def programa_calcular_total():
    """Programa que muestra el total usando f-string"""
    print("\n" + "="*50)
    print("CALCULADORA DE TOTAL A PAGAR")
    print("="*50)
    
    try:
        subtotal = float(input("Ingrese el subtotal: $"))
        iva = calcular_iva(subtotal)
        total = calcular_total(subtotal, iva)
        
        # Mostrando con f-string como solicita el ejercicio
        print("\n" + "-"*40)
        print(f"Subtotal: \t${subtotal:>10,.2f}")
        print(f"IVA (19%): \t${iva:>10,.2f}")
        print(f"Total a pagar: \t${total:>10,.2f}")
        print("-"*40)
        return total
    except ValueError:
        print("Error: Debe ingresar valores numéricos válidos.")
        return 0

# ============================================================================
# EJERCICIOS DE LA LISTA (0-9)
# ============================================================================

# Ejercicio 0: Función que recibe tres números y devuelve la suma
def suma_tres_numeros(num1, num2, num3):
    """Suma tres números recibidos como parámetros"""
    return num1 + num2 + num3

# Ejercicio 1: Función que pide tres números al usuario y devuelve la suma
def suma_tres_numeros_usuario():
    """Solicita tres números al usuario y devuelve su suma"""
    print("\n" + "="*50)
    print("SUMA DE TRES NÚMEROS (ingreso por usuario)")
    print("="*50)
    
    try:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        num3 = float(input("Ingrese el tercer número: "))
        
        resultado = suma_tres_numeros(num1, num2, num3)
        print(f"\nLa suma de {num1}, {num2} y {num3} es: {resultado}")
        return resultado
    except ValueError:
        print("Error: Debe ingresar valores numéricos válidos.")
        return 0

# Ejercicio 2: Función que calcula gastos de pasajes de 6 días
def calcular_gastos_pasajes():
    """Calcula el total gastado en pasajes durante 6 días"""
    print("\n" + "="*50)
    print("CONTROL DE GASTOS DE PASAJES (6 DÍAS)")
    print("="*50)
    
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado"]
    gastos = []
    total = 0
    
    for i in range(6):
        try:
            gasto = float(input(f"Ingrese el gasto de pasajes para el {dias[i]}: $"))
            gastos.append(gasto)
            total += gasto
        except ValueError:
            print("Error: Ingrese un valor numérico válido. Se asignará 0.")
            gastos.append(0)
    
    # Mostrar resumen
    print("\n" + "-"*50)
    print("RESUMEN DE GASTOS DE PASAJES")
    print("-"*50)
    for i in range(6):
        print(f"{dias[i]}: \t${gastos[i]:,.2f}")
    print("-"*50)
    print(f"TOTAL GASTADO: \t${total:,.2f}")
    
    return total

# Ejercicio 3: Función que calcula total de venta
def calcular_total_venta(precio_unitario, cantidad_vendida):
    """Calcula el total de una venta"""
    return precio_unitario * cantidad_vendida

# Ejercicio 4: Función que calcula ganancia
def calcular_ganancia(costo_unitario, precio_venta, cantidad=1):
    """Calcula la ganancia de una venta"""
    ganancia_unitaria = precio_venta - costo_unitario
    return ganancia_unitaria * cantidad

# Ejercicio 5: Función que calcula nómina
def calcular_nomina(valor_hora, horas_trabajadas, deduccion_fondo, otras_deducciones, empleado_activo=True):
    """Calcula el total a pagar de una nómina"""
    if not empleado_activo:
        return 0
    
    salario_bruto = valor_hora * horas_trabajadas
    total_deducciones = deduccion_fondo + otras_deducciones
    salario_neto = salario_bruto - total_deducciones
    
    # Asegurar que no sea negativo
    return max(0, salario_neto)

# Ejercicio 6: Función que calcula precio con descuento
def calcular_precio_con_descuento(precio_original, porcentaje_descuento):
    """Calcula el precio final aplicando descuento"""
    descuento = precio_original * (porcentaje_descuento / 100)
    precio_final = precio_original - descuento
    return precio_final

# Ejercicio 6 adicional: Función para inventario
def calcular_saldo_inventario(saldo_inicial, cantidades_compradas, cantidades_vendidas, cantidades_baja):
    """Calcula el saldo final del inventario"""
    saldo_final = saldo_inicial + cantidades_compradas - cantidades_vendidas - cantidades_baja
    return max(0, saldo_final)  # No permitir saldo negativo

# ============================================================================
# FUNCIÓN PRINCIPAL PARA DEMOSTRAR TODAS LAS FUNCIONES
# ============================================================================

def ejecutar_taller():
    """Función principal que ejecuta todos los ejercicios del taller"""
    print("="*60)
    print("TALLER 1: FUNCIONES EN PYTHON")
    print("="*60)
    
    # Ejercicio a
    print("\n1. EJERCICIO A: Función sin parámetros ni retorno")
    saludar()
    
    # Ejercicio b
    print("\n2. EJERCICIO B: Función con parámetros pero sin retorno")
    mostrar_suma(10, 5)
    
    # Ejercicio c
    print("\n3. EJERCICIO C: Función calcular_iva")
    valor_venta = 100000
    iva_calculado = calcular_iva(valor_venta)
    print(f"Para una venta de ${valor_venta:,.0f}, el IVA es: ${iva_calculado:,.0f}")
    
    # Ejercicio d
    print("\n4. EJERCICIO D: Programa para calcular IVA")
    programa_calcular_iva()
    
    # Ejercicio f
    print("\n5. EJERCICIO F: Programa calcular_total con f-string")
    programa_calcular_total()
    
    # Ejercicio 0
    print("\n6. EJERCICIO 0: Suma de tres números")
    resultado_suma = suma_tres_numeros(5, 10, 15)
    print(f"Suma de 5, 10 y 15: {resultado_suma}")
    
    # Ejercicio 1
    print("\n7. EJERCICIO 1: Suma de tres números (ingreso usuario)")
    suma_tres_numeros_usuario()
    
    # Ejercicio 2
    print("\n8. EJERCICIO 2: Gastos de pasajes")
    # Comentado para no pedir entrada en cada demostración
    # calcular_gastos_pasajes()
    print("(Función disponible para uso cuando se necesite)")
    
    # Ejercicio 3
    print("\n9. EJERCICIO 3: Total de venta")
    total_venta = calcular_total_venta(2500, 10)
    print(f"10 unidades a $2,500 cada una: Total = ${total_venta:,.2f}")
    
    # Ejercicio 4
    print("\n10. EJERCICIO 4: Cálculo de ganancia")
    ganancia = calcular_ganancia(1500, 2500, 10)
    print(f"Costo: $1,500 | Precio venta: $2,500 | Cantidad: 10")
    print(f"Ganancia total: ${ganancia:,.2f}")
    
    # Ejercicio 5
    print("\n11. EJERCICIO 5: Cálculo de nómina")
    nomina = calcular_nomina(10000, 160, 80000, 50000, True)
    print(f"Valor hora: $10,000 | Horas: 160")
    print(f"Deducción fondo: $80,000 | Otras deducciones: $50,000")
    print(f"Salario neto: ${nomina:,.2f}")
    
    # Ejercicio 6 (descuento)
    print("\n12. EJERCICIO 6: Precio con descuento")
    precio_final = calcular_precio_con_descuento(100000, 15)
    print(f"Precio original: $100,000 | Descuento: 15%")
    print(f"Precio final: ${precio_final:,.2f}")
    
    # Ejercicio 6 (inventario)
    print("\n13. EJERCICIO 6 ADICIONAL: Saldo de inventario")
    saldo = calcular_saldo_inventario(100, 50, 30, 10)
    print(f"Saldo inicial: 100 | Compradas: 50 | Vendidas: 30 | Dadas de baja: 10")
    print(f"Saldo final: {saldo}")
    
    print("\n" + "="*60)
    print("¡TODAS LAS FUNCIONES HAN SIDO IMPLEMENTADAS CORRECTAMENTE!")
    print("="*60)

# ============================================================================
# MENÚ INTERACTIVO
# ============================================================================

def mostrar_menu():
    """Muestra un menú interactivo para probar las funciones"""
    while True:
        print("\n" + "="*60)
        print("MENÚ PRINCIPAL - TALLER DE FUNCIONES")
        print("="*60)
        print("1. Calcular IVA de una compra")
        print("2. Calcular total a pagar (subtotal + IVA)")
        print("3. Sumar tres números")
        print("4. Calcular gastos de pasajes (6 días)")
        print("5. Calcular total de venta")
        print("6. Calcular ganancia de venta")
        print("7. Calcular nómina")
        print("8. Calcular precio con descuento")
        print("9. Calcular saldo de inventario")
        print("0. Salir")
        print("="*60)
        
        opcion = input("Seleccione una opción (0-9): ")
        
        if opcion == "0":
            print("\n¡Gracias por usar el sistema!")
            break
        elif opcion == "1":
            programa_calcular_iva()
        elif opcion == "2":
            programa_calcular_total()
        elif opcion == "3":
            suma_tres_numeros_usuario()
        elif opcion == "4":
            calcular_gastos_pasajes()
        elif opcion == "5":
            try:
                precio = float(input("Ingrese precio unitario: $"))
                cantidad = int(input("Ingrese cantidad vendida: "))
                total = calcular_total_venta(precio, cantidad)
                print(f"Total de venta: ${total:,.2f}")
            except ValueError:
                print("Error: Ingrese valores válidos.")
        elif opcion == "6":
            try:
                costo = float(input("Ingrese costo unitario: $"))
                precio_venta = float(input("Ingrese precio de venta: $"))
                cantidad = int(input("Ingrese cantidad vendida: "))
                ganancia = calcular_ganancia(costo, precio_venta, cantidad)
                print(f"Ganancia total: ${ganancia:,.2f}")
            except ValueError:
                print("Error: Ingrese valores válidos.")
        elif opcion == "7":
            try:
                valor_hora = float(input("Ingrese valor por hora: $"))
                horas = float(input("Ingrese horas trabajadas: "))
                ded_fondo = float(input("Ingrese deducción fondo empleados: $"))
                otras_ded = float(input("Ingrese otras deducciones: $"))
                activo = input("¿Empleado activo? (s/n): ").lower() == 's'
                nomina = calcular_nomina(valor_hora, horas, ded_fondo, otras_ded, activo)
                print(f"Salario neto: ${nomina:,.2f}")
            except ValueError:
                print("Error: Ingrese valores válidos.")
        elif opcion == "8":
            try:
                precio = float(input("Ingrese precio original: $"))
                descuento = float(input("Ingrese porcentaje de descuento: "))
                precio_final = calcular_precio_con_descuento(precio, descuento)
                print(f"Precio con descuento: ${precio_final:,.2f}")
            except ValueError:
                print("Error: Ingrese valores válidos.")
        elif opcion == "9":
            try:
                saldo_inicial = int(input("Ingrese saldo inicial: "))
                compradas = int(input("Ingrese cantidades compradas: "))
                vendidas = int(input("Ingrese cantidades vendidas: "))
                baja = int(input("Ingrese cantidades dadas de baja: "))
                saldo_final = calcular_saldo_inventario(saldo_inicial, compradas, vendidas, baja)
                print(f"Saldo final de inventario: {saldo_final}")
            except ValueError:
                print("Error: Ingrese valores enteros válidos.")
        else:
            print("Opción inválida. Intente nuevamente.")

# EJECUCIÓN

if __name__ == "__main__":
    # Ejecutar demostración completa de todas las funciones
    ejecutar_taller()
    
    # Preguntar si desea usar el menú interactivo
    respuesta = input("\n¿Desea usar el menú interactivo para probar funciones? (s/n): ")
    if respuesta.lower() == 's':
        mostrar_menu()