from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

""" 
Tenemos una caja con una de las 4 operaciones de 1 bit
Funciones Variables:
  - Identidad: |0⟩ → |0⟩, |1⟩ → |1⟩ 
  - Negación: |0⟩ → |1⟩, |1⟩ → |0⟩
Funciones Constantes:
  - Constante 0: |0⟩ → |0⟩, |1⟩ → |0⟩
  - Constante 1: |0⟩ → |1⟩, |1⟩ → |1⟩

Como descubro que operacion esta dentro de la caja sin abrirla?  

En computacion normal, haces dos operaciones, mandas 0 y ves que sale y mandas 1 y ves que sale
En quantum, tambien haces dos operaciones. 

Como descubro si la funcion es variable o constante?

En computacion normal, volves a hacer dos operaciones.
En quantum esto se descubre en una operacion.
"""

