from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

circuit = QuantumCircuit(2, 2)

circuit.h(0)
circuit.cx(0, 1)
circuit.measure(0, 0)
circuit.measure(1, 1)

print(circuit.draw())

simulator = AerSimulator()
result = simulator.run(circuit, shots=500).result()
counts = result.get_counts(circuit)
print(counts)

plot_histogram(counts)
plt.savefig("images/entanglement_histogram.png")