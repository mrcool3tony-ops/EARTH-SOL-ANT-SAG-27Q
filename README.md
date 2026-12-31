# EARTH-SOL-ANT-SAG // 27-Qubit & 127-Qubit Edge Architecture Benchmark

![Status](https://shields.io)
![Node](https://shields.io)
![Qubits](https://shields.io)
![Backend](https://shields.io)

## Overview
This repository preserves the technical implementation, circuit logic, and **27-qubit to 127-qubit execution benchmarks** conducted under the **Antipolo Core Nexus (`EARTH-SOL-ANT-SAG`)** research track.

## Verified Benchmark Metrics (Node Rizal-01)

| Benchmark Script | Topology Scale | Circuit Depth | Shots | Execution Time | Measurement Distribution |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `benchmark_27q.py` | **27 Qubits** (Falcon-class) | `28` | `1024` | **`0.094s`** | `514` (`0^27`) / `510` (`1^27`) |
| `benchmark_127q.py` | **127 Qubits** (Eagle-class) | `128` | `1024` | **`0.247s`** | `503` (`0^127`) / `521` (`1^127`) |

## Author & Attribution
* **Architect:** Antonio Sagansay (`Antipolo Core Nexus // Node Rizal-01`)
* **Ecosystem:** SANN Edge Cloud (`EARTH-SOL-ANT-SAG` Series)
