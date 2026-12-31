from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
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

    # 2. Execute on Qiskit Aer MPS Simulator (27-Qubit Scale)
    backend = AerSimulator(method="matrix_product_state")
    transpiled_qc = transpile(qc, backend=backend, optimization_level=3)
    job = backend.run(transpiled_qc, shots=1024)
    result = job.result()
    counts = result.get_counts()

    elapsed = time.time() - start_time
    print(f"[NODE RIZAL-01] Execution Complete in {elapsed:.3f}s")
    print(f"[STATUS] Qubits: {num_qubits} | Circuit Depth: {transpiled_qc.depth()} | Shots: 1024")
    print(f"[MEASUREMENT COUNTS] {counts}")

if __name__ == "__main__":
    run_27q_heavy_hex_benchmark()
