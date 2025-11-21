import csv
# =================================================================
# Variables de control
# =================================================================
MAX_INTENTOS = 3
intentos_fallidos = 0
# INICIALIZACIÓN CORREGIDA: Debe ser False para que el bucle comience
acceso_concedido = False
nombre_usuario = ""

# PRIMERA solicitud de credenciales al usuario
print("--- Verificación Inicial ---")
usuario_ingresado = input("Ingrese su correo electrónico: ")
contrasena_ingresada = input("Ingrese su contraseña: ")

# Bucle principal para verificar credenciales con límite de intentos
# La condición ahora es: mientras haya intentos restantes Y el acceso NO haya sido concedido.
while intentos_fallidos < MAX_INTENTOS and not acceso_concedido:
    
    # Reiniciamos la bandera de encontrado/acceso para cada intento
    encontrado = False

    # Abrimos y leemos el archivo CSV DENTRO del bucle para la verificación
    try:
        with open("login.csv", "r", newline='') as archivo: 
            lector = csv.reader(archivo)
            
            # Buscamos la fila que coincide
            for fila in lector:
                # Verificamos si el correo (índice 1) Y la contraseña (índice 2) coinciden
                # Asumiendo que el formato de la fila es [ID, CORREO, CONTRASEÑA, ...]
                # NOTA: Se recomienda usar 'strip()' para evitar problemas con espacios accidentales
                if len(fila) >= 3 and fila[1].strip() == usuario_ingresado.strip() and fila[2].strip() == contrasena_ingresada.strip():
                    # LÓGICA CORREGIDA: Acceso concedido y capturamos el nombre
                    acceso_concedido = True
                    nombre_usuario = fila[1].strip() # Capturamos el nombre/correo
                    encontrado = True
                    # Salimos del bucle for (búsqueda en el archivo) inmediatamente
                    break 
    except FileNotFoundError:
        print("Error: El archivo 'login.csv' no se encontró.")
        # Podemos decidir romper el bucle o permitir reintentos, lo rompemos por simplicidad
        break 

    # --- Lógica de Manejo de Intentos ---
    
    if acceso_concedido:
        # Si el bucle 'for' encontró la coincidencia, salimos del 'while'
        break
    else:
        # Si NO se encontró la coincidencia en el archivo, es un intento fallido
        intentos_fallidos += 1
        
        if intentos_fallidos < MAX_INTENTOS:
            # Pedimos que ingrese de nuevo
            print(f" ⚠️ Error: Credenciales incorrectas. Intento {intentos_fallidos} de {MAX_INTENTOS}.")
            usuario_ingresado = input("Re-ingrese su correo electrónico: ")
            contrasena_ingresada = input("Re-ingrese su contraseña: ")
        # Si intentos_fallidos == MAX_INTENTOS, el bucle 'while' terminará en la siguiente iteración
    
# --- Resultado Final ---

if acceso_concedido:
    print(f"\n✅ BIENVENIDO/A {nombre_usuario}. Acceso Concedido.")
else:

    print(f"\n❌ MÁXIMO DE INTENTOS ALCANZADO ({MAX_INTENTOS}). Acceso denegado.")