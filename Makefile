.PHONY: setup up credentials check ssh halt destroy

setup: up credentials check

up:
	vagrant up

credentials:
	vagrant ssh -- -t 'cd /vagrant && source "$$HOME/.venv-quantum/bin/activate" && python scripts/setup_ibm.py'

check:
	vagrant ssh -c 'cd /vagrant && source "$$HOME/.venv-quantum/bin/activate" && python -c "from qiskit_ibm_runtime import QiskitRuntimeService; service = QiskitRuntimeService(name=\"ft-quantum\"); print([backend.name for backend in service.backends()])"'

ssh:
	vagrant ssh -- -t 'cd /vagrant && exec bash -l'

halt:
	vagrant halt

destroy:
	vagrant destroy -f
