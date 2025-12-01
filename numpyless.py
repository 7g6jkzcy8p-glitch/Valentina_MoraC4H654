
# --- Alias de Tipos Nativos ---
Vector = list[float]
Matriz = list[list[float]]

# -------------------------------------------------------------------
# Sección 1: Creación de Arrays (⭐ Básico)
# -------------------------------------------------------------------

def zeros(shape: tuple[int, int]) -> Matriz:
    filas, columnas = shape
    if filas < 0 or columnas < 0:
        raise ValueError("Las dimensiones deben ser no negativas.")
    return [[0.0 for _ in range(columnas)] for _ in range(filas)]


def ones(shape: tuple[int, int]) -> Matriz:
    filas, columnas = shape
    if filas < 0 or columnas < 0:
        raise ValueError("Las dimensiones deben ser no negativas.")
    return [[1.0 for _ in range(columnas)] for _ in range(filas)]


def identity(n: int) -> Matriz:
    if n < 0:
        raise ValueError("El tamaño debe ser no negativo.")
    return [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]


# -------------------------------------------------------------------
# Sección 2: Información de Arrays (⭐ Básico)
# -------------------------------------------------------------------

def shape(A: Matriz) -> tuple[int, int]:
    filas = len(A)
    if filas == 0:
        return (0, 0)
    columnas = len(A[0])
    return (filas, columnas)


def transpose(A: Matriz) -> Matriz:
    filas, columnas = shape(A)
    if filas == 0 or columnas == 0:
        return []
    return [[A[i][j] for i in range(filas)] for j in range(columnas)]


# -------------------------------------------------------------------
# Sección 3: Operaciones con Vectores (⭐⭐ Intermedio)
# -------------------------------------------------------------------

def dot(v: Vector, w: Vector) -> float:
    if len(v) != len(w):
        raise ValueError("Los vectores deben tener la misma longitud.")
    total = 0.0
    for a, b in zip(v, w):
        total += a * b
    return float(total)


def add(v: Vector, w: Vector) -> Vector:
    if len(v) != len(w):
        raise ValueError("Los vectores deben tener la misma longitud.")
    return [float(a + b) for a, b in zip(v, w)]


def multiply(c: float, v: Vector) -> Vector:
    return [float(c * x) for x in v]


def norm(v: Vector) -> float:
    return sum(x * x for x in v) ** 0.5


# -------------------------------------------------------------------
# Sección 4: Operaciones con Matrices (⭐⭐ Intermedio)
# -------------------------------------------------------------------

def add_matrices(A: Matriz, B: Matriz) -> Matriz:
    filas_A, columnas_A = shape(A)
    filas_B, columnas_B = shape(B)
    if (filas_A, columnas_A) != (filas_B, columnas_B):
        raise ValueError("Las matrices deben tener la misma forma.")
    return [
        [float(a + b) for a, b in zip(fila_A, fila_B)]
        for fila_A, fila_B in zip(A, B)
    ]


def multiply_matrix(c: float, A: Matriz) -> Matriz:
    return [[float(c * x) for x in fila] for fila in A]


def matmul(A: Matriz, B: Matriz | Vector) -> Matriz | Vector:
    filas_A, columnas_A = shape(A)
    if isinstance(B, list) and (len(B) == 0 or not isinstance(B[0], list)):
        if columnas_A != len(B):
            raise ValueError("Dimensiones incompatibles para A @ v.")
        return [dot(A[i], B) for i in range(filas_A)]
    filas_B, columnas_B = shape(B)  # type: ignore[arg-type]
    if columnas_A != filas_B:
        raise ValueError("Dimensiones incompatibles para A @ B.")
    resultado: Matriz = []
    for i in range(filas_A):
        nueva_fila: Vector = []
        for j in range(columnas_B):
            suma = 0.0
            for k in range(columnas_A):
                suma += A[i][k] * B[k][j]  # type: ignore[index]
            nueva_fila.append(float(suma))
        resultado.append(nueva_fila)
    return resultado


# -------------------------------------------------------------------
# Sección 5: Álgebra Lineal (⭐⭐⭐ Avanzado)
# -------------------------------------------------------------------

def det(A: Matriz) -> float:
    n_filas, n_columnas = shape(A)
    if n_filas != n_columnas:
        raise ValueError("La matriz debe ser cuadrada.")
    n = n_filas
    if n == 0:
        return 1.0
    if n == 1:
        return float(A[0][0])
    if n == 2:
        return float(A[0][0] * A[1][1] - A[0][1] * A[1][0])
    det_total = 0.0
    for j in range(n):
        menor: Matriz = []
        for fila_idx in range(1, n):
            fila_menor = []
            for col_idx in range(n):
                if col_idx == j:
                    continue
                fila_menor.append(A[fila_idx][col_idx])
            menor.append(fila_menor)
        cofactor = ((-1) ** j) * A[0][j] * det(menor)
        det_total += cofactor
    return float(det_total)