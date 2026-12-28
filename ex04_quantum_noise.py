from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

service = QiskitRuntimeService()

backend = service.least_busy(operational=True, simulator=False)
print(f"Running on backend: {backend.name} with {backend.num_qubits} qubits")

circuit = QuantumCircuit(2, 2)

circuit.h(0)
circuit.cx(0, 1)
circuit.measure(0, 0)
circuit.measure(1, 1)

print(circuit.draw())


isa_circuit = transpile(circuit, backend)
sampler = SamplerV2(mode=backend)
job = sampler.run([isa_circuit], shots=500)
result = job.result()
counts = result[0].data.c.get_counts()
print(counts)

plot_histogram(counts)
plt.savefig("images/quantum_noise_histogram.png")