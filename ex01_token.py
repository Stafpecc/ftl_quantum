from qiskit_ibm_runtime import QiskitRuntimeService

service = QiskitRuntimeService()

print("Simulated quantum computers :")
for s in service.backends(simulator=True):
    print(f"    {s.name:<15} has {s.status().pending_jobs:<5} queues")
if len(service.backends(simulator=True)) == 0:
    print("    No simulators available")

print("\nReal quantum computers :")
for c in service.backends(simulator=False):
    print(f"    {c.name:<15} has {c.status().pending_jobs:>5} queues with {c.num_qubits} qubits")
if len(service.backends(simulator=False)) == 0:
    print("    No real quantum computers available")

