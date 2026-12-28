from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

circuit = QuantumCircuit(1, 1)

circuit.h(0)
circuit.measure(0, 0)

print(circuit.draw())

simulator = AerSimulator()
result = simulator.run(circuit, shots=500).result()
counts = result.get_counts(circuit)
print(counts)

plot_histogram(counts)
plt.savefig("superposition_histogram.png")