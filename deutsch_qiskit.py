"""Oraculo de Deutsch + estado de Bell.  Verificado con Qiskit 2.5.
   pip install qiskit ; python3 deutsch_qiskit.py
"""
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler


def oraculo(qc, tipo):
    """U_f : |x>|y>  ->  |x>|y XOR f(x)>.   q0 = x (control), q1 = y (target)."""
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
    qc.x(0); qc.x(1)                # preprocesado (convencion de la clase)
    qc.h(0); qc.h(1)
    oraculo(qc, tipo)               # UNA sola consulta
    qc.h(0)                         # posprocesado
    qc.measure(0, 0)                # se mide solo q0
    return qc


if __name__ == "__main__":
    sampler = StatevectorSampler()

    print(deutsch("identidad").draw())
    print()

    for tipo in ["const-0", "const-1", "identidad", "negacion"]:
        cuentas = sampler.run([deutsch(tipo)], shots=1024).result()[0].data.c.get_counts()
        bit = max(cuentas, key=cuentas.get)
        print(f"{tipo:10s} -> midio {bit}  =>  "
              f"{'CONSTANTE' if bit == '1' else 'VARIABLE'}   {cuentas}")

    bell = QuantumCircuit(2, 2)
    bell.h(0); bell.cx(0, 1); bell.measure([0, 1], [0, 1])
    cuentas = sampler.run([bell], shots=1024).result()[0].data.c.get_counts()
    print("\nBell:", cuentas, "  (nunca 01 ni 10)")
