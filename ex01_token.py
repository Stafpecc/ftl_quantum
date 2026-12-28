from qiskit_ibm_runtime import QiskitRuntimeService

service = QiskitRuntimeService()

print("Simulated quantum computers :")
for sc in service.backends(simulator=True):
    print(f"    {sc.name:<15} has {sc.status().pending_jobs:<5} queues")
if len(service.backends(simulator=True)) == 0:
    print("    No simulators available")

print("\nReal quantum computers :")
for rc in service.backends(simulator=False):
    print(f"    {rc.name:<15} has {rc.status().pending_jobs:>5} queues with {rc.num_qubits} qubits")
if len(service.backends(simulator=False)) == 0:
    print("    No real quantum computers available")

