# Configuración inicial de memoria
memoria = {}
for i in range(10):
    memoria[i] = i + 1       # Vector A: 1, 2, ..., 10
    memoria[i + 10] = i + 11 # Vector B: 11, 12, ..., 20
    memoria[i + 20] = 0      # Resultado: inicializado en 0

# Función para imprimir memoria
def imprimir_memoria(mem, inicio, fin):
    for i in range(inicio, fin + 1):
        print(f"Dirección {i}: {mem[i]}")

# ========== ARQUITECTURA CISC ==========
def ejecutar_cisc(mem):
    ciclos = 0
    instrucciones = 0
    for i in range(10):
        # SUMMEM: carga A[i] y B[i], suma, guarda en resultado[i]
        a = mem[i]          # Leer A[i]
        b = mem[i + 10]     # Leer B[i]
        mem[i + 20] = a + b # Guardar resultado
        ciclos += 3
        instrucciones += 1
    return instrucciones, ciclos, mem

# ========== ARQUITECTURA RISC ==========
def ejecutar_risc(mem):
    ciclos = 0
    instrucciones = 0
    for i in range(10):
        # LOAD A
        a = mem[i]
        ciclos += 1
        instrucciones += 1

        # LOAD B
        b = mem[i + 10]
        ciclos += 1
        instrucciones += 1

        # ADD
        res = a + b
        ciclos += 1
        instrucciones += 1

        # STORE
        mem[i + 20] = res
        ciclos += 1
        instrucciones += 1

    return instrucciones, ciclos, mem

# Ejecutar y comparar
print("=== MEMORIA INICIAL ===")
imprimir_memoria(memoria, 0, 29)

# Para CISC: trabajar sobre una copia
memoria_cisc = memoria.copy()
inst_cisc, ciclos_cisc, mem_cisc = ejecutar_cisc(memoria_cisc)
print("\n=== DESPUÉS DE CISC ===")
imprimir_memoria(mem_cisc, 20, 29)

# Para RISC: trabajar sobre otra copia
memoria_risc = memoria.copy()
inst_risc, ciclos_risc, mem_risc = ejecutar_risc(memoria_risc)
print("\n=== DESPUÉS DE RISC ===")
imprimir_memoria(mem_risc, 20, 29)

print("\n=== COMPARACIÓN ===")
print(f"CISC: {inst_cisc} instrucciones, {ciclos_cisc} ciclos")
print(f"RISC: {inst_risc} instrucciones, {ciclos_risc} ciclos")