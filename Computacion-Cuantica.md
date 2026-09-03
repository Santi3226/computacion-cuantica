# Computación Cuántica

## De qué se trata la clase

- **Meta concreta:** resolver el **oráculo de Deutsch**, el problema más simple donde una computadora cuántica le gana a una clásica de forma demostrable.
- **Extras:** entrelazamiento, teleportación cuántica y una demo final sobre hardware real con Q# y el Quantum Development Kit.
- **Lo que NO dice:** que una computadora cuántica "prueba todas las respuestas en paralelo". Esa frase es falsa y es justamente lo que la clase viene a corregir.

---

## Idea central: computar es multiplicar matrices

Todo el aparato se apoya en una traducción de la computación a álgebra lineal.

|                   | Clásico                       | Cuántico                      |
| ----------------- | ----------------------------- | ----------------------------- |
| Estado            | bit (0 o 1)                   | vector de amplitudes          |
| Compuerta         | operador booleano (AND, NOT…) | matriz (unitaria)             |
| Ejecutar          | evaluar la tabla de verdad    | multiplicar matriz × vector   |
| Leer el resultado | mirar el bit                  | **medir** (el estado colapsa) |

### Representar bits clásicos como vectores

Se usa la **notación de Dirac** (_ket_): un estado se escribe entre `|` y `⟩`. Un bit clásico (cbit) es un vector columna de 2 componentes con un 1 en la posición del valor:

```
|0⟩ = [ 1 ]        |1⟩ = [ 0 ]
      [ 0 ]              [ 1 ]
```

La compuerta **NOT** pasa a ser la matriz **X**, y aplicarla es multiplicar:

```
X = [ 0  1 ]      X|0⟩ = [ 0 1 ] [ 1 ]  =  [ 0 ]  = |1⟩
    [ 1  0 ]             [ 1 0 ] [ 0 ]     [ 1 ]
```

### Varios bits: producto tensorial (Kronecker)

Para juntar bits se usa el **producto tensorial ⊗**: se multiplica cada componente del primer vector por todo el segundo vector. El resultado enumera **todas** las combinaciones posibles.

```
|01⟩ = |0⟩ ⊗ |1⟩ = [ 1 ] ⊗ [ 0 ] = [ 0 ]   ← |00⟩
                   [ 0 ]   [ 1 ]   [ 1 ]   ← |01⟩
                                   [ 0 ]   ← |10⟩
                                   [ 0 ]   ← |11⟩
```

**Consecuencia clave:** `n` bits necesitan un vector de **2^n** componentes. Con 50 qubits el vector tiene más de 10^15 amplitudes: por eso simular un sistema cuántico en una máquina clásica se vuelve inviable, y por eso una máquina cuántica podría ser útil.

---

## Reversibilidad: la primera restricción fuerte

Las compuertas cuánticas son **reversibles**: siempre se puede reconstruir la entrada a partir de la salida. En términos de la clase: _las operaciones que permutan son reversibles; las que borran y sobreescriben, no_.

- **Reversibles:** identidad y negación (permutan 0 y 1).
- **No reversibles:** las funciones constantes (mandan todo a 0 o todo a 1, se pierde información) y la AND clásica (2 bits de entrada, 1 de salida).

**El truco estándar:** en lugar de calcular `y = f(x)` y descartar `x`, se conserva la entrada y se acumula el resultado con un XOR sobre un segundo registro:

```
U_f : |x⟩|y⟩  ⟶  |x⟩ |y ⊕ f(x)⟩       (⊕ = XOR)
```

Esta es la forma canónica del **oráculo**: una caja negra que implementa cualquier `f` de manera reversible. Aplicarla dos veces devuelve el estado original.

### CNOT: la compuerta condicional

Actúa sobre 2 bits, uno de **control** y uno de **target**. Si el control vale 1, invierte el target; si vale 0, no hace nada. **El control nunca cambia.** Es exactamente `U_f` para `f(x) = x`.

```
        [ 1 0 0 0 ]      |00⟩ ⟶ |00⟩
CNOT =  [ 0 1 0 0 ]      |01⟩ ⟶ |01⟩
        [ 0 0 0 1 ]      |10⟩ ⟶ |11⟩
        [ 0 0 1 0 ]      |11⟩ ⟶ |10⟩
```

---

## Del cbit al qubit

La clase lo plantea como una ampliación mínima: **los cbits son un caso particular de los qubits**. Un qubit es un vector de 2 componentes, pero las amplitudes pueden ser **números complejos**, con una única restricción de normalización.

```
|ψ⟩ = [ a ]     con a, b ∈ ℂ    y    |a|² + |b|² = 1
      [ b ]
```

- **Superposición:** cuando el qubit está en un estado distinto de `|0⟩` y `|1⟩`, se dice que está en superposición. No es "0 y 1 al mismo tiempo": es una **combinación lineal con amplitudes**.
- **Medición:** al medir, el estado **colapsa** a 0 con probabilidad `|a|²` y a 1 con probabilidad `|b|²`. Después de medir el estado queda en `|0⟩` o `|1⟩`, y se perdió la información de las amplitudes.
- **Advertencia del ponente:** la medición _obliga_ al qubit a colapsar; **no es que ya fuera secretamente 0 o 1**. No es ignorancia sobre un valor oculto (los tests de Bell lo descartan experimentalmente).
- En toda la clase alcanza con usar amplitudes **reales** (incluidas las negativas), que es donde está lo interesante.

---

## Hadamard: dónde aparece la ventaja cuántica

La compuerta **H** transforma un estado base en una superposición equiprobable:

```
        1  [ 1   1 ]              1  [ 1 ]              1  [  1 ]
H =  ───── [ 1  -1 ]      H|0⟩ = ───── [ 1 ]    H|1⟩ = ───── [ -1 ]
       √2                          √2                    √2
```

Medir `H|0⟩` da 0 o 1 con 50% cada uno: hasta acá es una moneda. **La diferencia está en que H es su propia inversa:**

```
H · H = I        ⟹     H(H|0⟩) = |0⟩     (determinista, sin medir)
```

- **Una moneda no se "des-lanza".** Una vez que tiraste una moneda clásica, no hay operación que recupere el estado anterior. En el mundo cuántico, si **no medís**, la superposición sigue siendo un estado bien definido y se puede revertir.
- **Interferencia:** el mecanismo es el signo. `H|0⟩` y `H|1⟩` se ven idénticos al medir, pero difieren en el signo de la segunda amplitud. Al volver a aplicar H, los términos **se cancelan (interferencia destructiva) o se suman (constructiva)** y el resultado vuelve a ser determinista.
- **Esta es toda la receta de un algoritmo cuántico:** abrir superposición → calcular con el oráculo → hacer interferir para que las respuestas incorrectas se cancelen → medir.

### Fase y matrices unitarias

La compuerta **Z** deja `|0⟩` quieto y le cambia el signo a `|1⟩` (un cambio de **fase**). La clase muestra la identidad `H X H = Z`, útil para ver que una compuerta se puede reescribir en otra base.

```
Z = [ 1   0 ]        H X H = Z        (verificado numéricamente)
    [ 0  -1 ]
```

Una compuerta cuántica válida es cualquier matriz **unitaria**: `U† U = I` (U† es la transpuesta conjugada). Ser unitaria implica **preservar la norma** —las probabilidades siguen sumando 1— y ser **reversible** —la inversa es U†—.

### Compuertas básicas: mini-referencia

| Compuerta         | Matriz              | Efecto                          | Qiskit            |
| ----------------- | ------------------- | ------------------------------- | ----------------- |
| **I** (identidad) | `[1 0; 0 1]`        | no hace nada                    | `qc.id(0)`        |
| **X** (NOT)       | `[0 1; 1 0]`        | invierte el bit: 0 ↔ 1          | `qc.x(0)`         |
| **Z** (fase)      | `[1 0; 0 -1]`       | cambia el signo del término 1   | `qc.z(0)`         |
| **H** (Hadamard)  | `(1/√2)[1 1; 1 -1]` | crea / deshace superposición    | `qc.h(0)`         |
| **CNOT**          | 4×4 (ver arriba)    | NOT condicionado por el control | `qc.cx(0,1)`      |
| **Medición**      | — (no es unitaria)  | colapsa a un bit clásico        | `qc.measure(0,0)` |

---

## El oráculo de Deutsch

**Problema:** te dan una caja negra que implementa una función de bit. Hay solo 4 funciones posibles. Saber _cuál es_ la funcion requiere en computacion normal y quantum dos intentos, en cambio, **saber si la funcion es constante o variable**.

| Función     | f(0) | f(1) | Tipo      | Oráculo U_f           |
| ----------- | ---- | ---- | --------- | --------------------- |
| Constante-0 | 0    | 0    | constante | nada                  |
| Constante-1 | 1    | 1    | constante | X en el target        |
| Identidad   | 0    | 1    | variable  | CNOT                  |
| Negación    | 1    | 0    | variable  | CNOT + X en el target |

- **Costo clásico:** **2 consultas.** Hay que evaluar f(0) y f(1) y compararlas; con una sola es imposible.
- **Costo cuántico:** **1 consulta**, con resultado determinista (no probabilístico).

El problema fundamental es descubrir el tipo de funcion de las constantes, debido a ser no-reversibles. Los qbits nos permiten agregar un registro extra a la salida como `Input: |0⟩ |x⟩ → Output: |f(x)⟩ |x⟩`, que es reversible y permite hacer la consulta en superposición.

![alt text](image.png)

### El circuito

![alt text](image-1.png)

1. **Preprocesado:** X en los dos qubits y luego H en los dos. Quedan ambos en superposición, el target con amplitud negativa.
2. **Consulta:** una única aplicación de `U_f`.
3. **Posprocesado:** H sobre q0 para hacer interferir las dos ramas.
4. **Medición** de q0: **1 ⟹ f es constante**, **0 ⟹ f es variable**.

Tiene sentido generar una puerta de Hadamard antes de la consulta para generar un valor reversible, y otra después para hacer interferir las ramas y volver a un valor determinista.

**Por qué funciona:** el target queda en el estado `(|0⟩−|1⟩)/√2`, que es autoestado del XOR. Al aplicar el oráculo, el resultado de `f` no aparece como un bit sino como un **signo** sobre la rama correspondiente de q0 (_phase kickback_). Si `f` es constante, las dos ramas reciben el mismo signo y el H final las recombina en un estado base; si es variable, reciben signos opuestos y el H final las recombina en el otro. La información que se obtiene es **global** (`f(0) ⊕ f(1)`), no el valor de f en un punto.

> **Sobre la convención.** En la clase se aplica X a **los dos** qubits y entonces **constante → 1**. En muchos libros se prepara `|0⟩|1⟩` (X solo en el target) y la lectura queda invertida: **constante → 0**. Es el mismo algoritmo; conviene verificar el mapeo con un simulador antes de confiar en la lectura. Si se omite la X del target, el algoritmo **no funciona**: las cuatro funciones devuelven el mismo resultado.

---

## Entrelazamiento

Un estado de 2 qubits es un **estado producto** si se puede factorizar como `|a⟩ ⊗ |b⟩`. Cuando **no se puede factorizar**, los qubits están **entrelazados**: por separado no tienen sentido, como un sistema de ecuaciones sin resolucion; sin embargo juntos pueden colapsar en un valor (por eso entrelazados). Como los qbits enlazados estan sincronizados, al medir uno colapsa el otro de forma correlacionada, sin importar la distancia (un qbit en un satelite va a medir lo mismo que en la Tierra). El ejemplo más simple es el **estado de Bell**:

```
          1  [ 1 ]            |00⟩ + |11⟩
|Φ+⟩ = ───── [ 0 ]      =     ───────────      (estado de Bell)
         √2  [ 0 ]                √2
             [ 1 ]
```

No existen |a⟩,|b⟩ tales que |a⟩⊗|b⟩ = |Φ+⟩

- **Cómo se construye:** H en el primer qubit y después CNOT. Dos compuertas.
- **Qué se observa:** al medir sale `00` o `11` con 50% cada uno, **nunca** `01` ni `10`. Medir uno colapsa el otro de forma correlacionada, sin importar la distancia.
- **No sirve para transmitir información:** cada medición individual sigue viéndose como una moneda al aire. La correlación recién aparece al comparar los dos resultados, y para compararlos hace falta un **canal clásico**.
- **Tests de Bell:** los experimentos muestran correlaciones más fuertes que las que admite cualquier modelo de variables ocultas locales. No es que el valor "ya estaba escrito".

### No clonación y teleportación

El **teorema de no clonación** dice que no existe una unitaria que copie un estado cuántico arbitrario. La **teleportación cuántica** es la forma de esquivarlo: transfiere el estado exacto de un qubit usando un par entrelazado compartido previamente **más 2 bits clásicos**. El estado original se destruye en el proceso (es una transferencia, no una copia) y sigue haciendo falta el canal clásico: no hay comunicación más rápida que la luz.

![alt text](image-2.png)

---

## Por qué (a veces) gana la cuántica

- **No es paralelismo:** no se evalúan todas las entradas y se elige la mejor. Se prepara una superposición, se deja que las amplitudes de las respuestas incorrectas **se cancelen entre sí**, y se mide lo que sobrevive. Diseñar un algoritmo cuántico es diseñar esa cancelación.
- **Deutsch–Jozsa:** la generalización a n bits. Clásico: hasta `2^(n-1) + 1` consultas; cuántico: **1**. Es el siguiente paso natural después de Deutsch.
- **Grover:** búsqueda no estructurada en **√N** en lugar de N (mejora cuadrática, no exponencial).
- **Shor:** factorización en tiempo polinómico, el que rompería RSA.
- **La advertencia final del ponente:** queda escepticismo sobre la implementación física; el **ruido podría crecer exponencialmente** con la cantidad de qubits físicos, y de ahí la importancia de la corrección de errores cuánticos.

---

## Empezar a programar: primeros algoritmos con Qiskit

La demo de la clase usa Q# y el Microsoft Quantum Development Kit; acá va el equivalente en **Qiskit** (Python), que trae simulador local y no necesita hardware. Todo el código de esta sección fue **ejecutado y verificado** con Qiskit 2.5.

```bash
pip install qiskit
```

### 1. Primer circuito: estado de Bell

```python
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

qc = QuantumCircuit(2, 2)      # 2 qubits, 2 bits clásicos
qc.h(0)                        # superposición en q0
qc.cx(0, 1)                    # CNOT: control q0, target q1
qc.measure([0, 1], [0, 1])

res = StatevectorSampler().run([qc], shots=1024).result()
print(res[0].data.c.get_counts())
# {'00': 524, '11': 500}   <- nunca 01 ni 10: están entrelazados
```

### 2. El oráculo de Deutsch completo

```python
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

def oraculo(qc, tipo):
    """U_f : |x>|y> -> |x>|y XOR f(x)>.   q0 = x (control), q1 = y (target)"""
    if tipo == "const-0":
        pass                        # f(x) = 0  -> no hace nada
    elif tipo == "const-1":
        qc.x(1)                     # f(x) = 1
    elif tipo == "identidad":
        qc.cx(0, 1)                 # f(x) = x
    elif tipo == "negacion":
        qc.cx(0, 1); qc.x(1)        # f(x) = NOT x

def deutsch(tipo):
    qc = QuantumCircuit(2, 1)
    qc.x(0); qc.x(1)                # preprocesado
    qc.h(0); qc.h(1)
    oraculo(qc, tipo)               # UNA sola consulta
    qc.h(0)                         # posprocesado
    qc.measure(0, 0)                # se mide solo q0
    return qc

sampler = StatevectorSampler()
for tipo in ["const-0", "const-1", "identidad", "negacion"]:
    cuentas = sampler.run([deutsch(tipo)], shots=1024).result()[0].data.c.get_counts()
    bit = max(cuentas, key=cuentas.get)
    print(f"{tipo:10s} -> {bit}  =>  {'CONSTANTE' if bit == '1' else 'VARIABLE'}")
```

Salida real:

```
const-0    -> 1  =>  CONSTANTE
const-1    -> 1  =>  CONSTANTE
identidad  -> 0  =>  VARIABLE
negacion   -> 0  =>  VARIABLE
```

Los cuatro casos dan el resultado correcto con **1024 de 1024 shots**: el algoritmo es determinista, la repetición solo sirve para convencerse.

### Detalles prácticos que hacen tropezar

- **Orden de los bits:** Qiskit usa little-endian, q0 es el bit **más a la derecha** del string. El estado `|q1 q0⟩` se imprime como `"q1q0"`. Medir a un registro clásico de 1 bit evita el problema.
- **Ver el estado sin medir:** `from qiskit.quantum_info import Statevector; Statevector(qc)` —con el circuito **sin** mediciones— muestra las amplitudes y sus signos. Es la mejor forma de entender qué hace cada compuerta.
- **Dibujar el circuito:** `print(qc.draw())`.
- **Comprobar la matriz de un circuito:** `from qiskit.quantum_info import Operator; Operator(qc).data` devuelve la unitaria como array de NumPy.
- **Deshacer un bloque:** `qc.compose(otro.inverse(), inplace=True)`; sirve para comprobar reversibilidad.

### Ejercicios para arrancar, en orden

- [ ] Verificar con `Statevector` que `H·H = I` y que `H X H = Z`.
- [ ] Construir los 4 estados de Bell y ver sus correlaciones al medir.
- [ ] Reescribir el oráculo de Deutsch en la convención de los libros (X solo en el target) y comprobar que la lectura se invierte.
- [ ] Implementar **Deutsch–Jozsa** para n = 3 con un oráculo constante y uno balanceado.
- [ ] Implementar **Grover** para 2 qubits (4 elementos): una sola iteración encuentra el elemento marcado con certeza.
- [ ] Extra: implementar el mismo tester de Deutsch en **Q#**, que es el ejercicio que propone el ponente al final de la charla.

---

## Errores conceptuales frecuentes

- **"Un qubit es 0 y 1 a la vez".** Es una combinación lineal con amplitudes; lo que importa son las amplitudes y sus signos, no una supuesta simultaneidad.
- **"Prueba todas las respuestas en paralelo".** Si fuera así, medir devolvería una respuesta al azar. La ganancia viene de la **interferencia**, que cancela lo que no sirve.
- **"La superposición es solo desconocimiento".** Los tests de Bell descartan las variables ocultas locales; no es una probabilidad clásica disfrazada.
- **"El entrelazamiento transmite información instantáneamente".** No: hace falta un canal clásico para aprovechar la correlación.
- **"Se puede copiar un estado y medirlo muchas veces".** Lo prohíbe el teorema de no clonación.
- **"Una computadora cuántica es una clásica más rápida".** Solo gana en problemas con estructura explotable (Shor, Grover, Deutsch–Jozsa); para la mayoría de las tareas no aporta nada.

---

## Para seguir

- **Slides originales del ponente:** https://ahelwer.ca/files/qc-for-cs.pdf (CC BY-SA 4.0), con todas las matrices desarrolladas.
- **Libro que recomienda la charla:** _Quantum Computing for Computer Scientists_, Yanofsky & Mannucci — mismo enfoque, desde el álgebra lineal.
- **Referencia canónica:** Nielsen & Chuang, _Quantum Computation and Quantum Information_.
- **Documentación de Qiskit** y del Microsoft Quantum Development Kit (Q#), que incluye simulador.
- **Próximos temas de la charla:** Deutsch–Jozsa, Shor, Grover, criptografía cuántica y corrección de errores.

---

## Notas propias

<!-- Espacio para agregar dudas, ejemplos y resultados de los ejercicios. -->
