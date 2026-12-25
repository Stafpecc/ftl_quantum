from getpass import getpass

from qiskit_ibm_runtime import QiskitRuntimeService


def main():
    token = getpass("IBM API key: ").strip()
    if not token:
        raise SystemExit("Empty IBM API key")

    QiskitRuntimeService.save_account(
        token=token,
        instance="open-instance",
        name="ft-quantum",
        set_as_default=True,
        overwrite=True,
    )

    service = QiskitRuntimeService(name="ft-quantum")
    backends = service.backends()

    print("IBM credentials saved")
    print(f"Available backends: {len(backends)}")
    for backend in backends:
        status = backend.status()
        print(
            f"- {backend.name}: {backend.num_qubits} qubits, "
            f"pending jobs: {status.pending_jobs}"
        )


if __name__ == "__main__":
    main()
