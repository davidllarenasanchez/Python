from mi_paquete import operaciones, utilidades


resultado = operaciones.sumar(5, 3)
utilidades.imprimir_mensaje(f"El resultado de la suma es: {resultado}")

resultado = operaciones.restar(5, 3)
utilidades.imprimir_mensaje(f"El resultado de la resta es: {resultado}")

nombre = utilidades.obtener_nombre_usuario()
utilidades.imprimir_mensaje(f"Hola, {nombre}!")