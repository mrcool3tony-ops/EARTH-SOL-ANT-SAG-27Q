from qiskit import QuantumCircuit, transpile
from qiskit.providers.fake_provider import GenericBackendV2
import time

def run_27q_heavy_hex_benchmark():
    print("[EARTH-SOL-ANT-SAG] Initializing 27-Qubit Heavy-Hex Benchmark...")
    start_time = time.time()

    # 1. Create a 27-qubit GHZ / Entanglement state circuit
    num_qubits = 27
    qc = QuantumCircuit(num_qubits)
    qc.h(0)
    for i in range(num_qubits - 1):
        qc.cx(i, i + 1)
    qc.measure_all()

    # 2. Simulate 27-qubit Falcon-class backend topology
    backend = GenericBackendV2(num_qubits=num_qubits)
    transpiled_qc = transpile(qc, backend=backend, optimization_level=3)

    # 3. Execute local edge verification
    job = backend.run(transpiled_qc, shots=1024)
    result = job.result()
    counts = result.get_counts()

    elapsed = time.time() - start_time
    print(f"[NODE RIZAL-01] Execution Complete in {elapsed:.3f}s")
    print(f"[STATUS] Circuit Depth: {transpiled_qc.depth()} | Shots: 1024")
    print(f"[SAMPLE COUNTS] Top states: {dict(list(counts.items())[:4])}")

if __name__ == "__main__":
    run_27q_heavy_hex_benchmark()
