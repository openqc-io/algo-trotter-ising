"""Auto-generated template for trotter-ising.

Migrated to four-axis model. QASM inlined so the sandbox (no file/network
access) can execute it without reading circuit.qasm at runtime.
"""


_QASM = "OPENQASM 2.0;\ninclude \"qelib1.inc\";\n// First-order Trotter step: H = -J*ZZ - h*X, J=1, h=0.5, dt=0.1\nqreg q[4];\ncreg c[4];\n// Initial state: |++++>\nh q[0]; h q[1]; h q[2]; h q[3];\n// ZZ coupling terms: exp(i*J*dt*ZZ) via CNOT-Rz-CNOT  (2*J*dt = 0.2)\ncx q[0],q[1]; rz(0.2) q[1]; cx q[0],q[1];\ncx q[1],q[2]; rz(0.2) q[2]; cx q[1],q[2];\ncx q[2],q[3]; rz(0.2) q[3]; cx q[2],q[3];\n// Transverse field: exp(i*h*dt*X) = Rx(2*h*dt) = Rx(0.1)\nrx(0.1) q[0]; rx(0.1) q[1]; rx(0.1) q[2]; rx(0.1) q[3];\nmeasure q[0] -> c[0];\nmeasure q[1] -> c[1];\nmeasure q[2] -> c[2];\nmeasure q[3] -> c[3];\n"


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        return {
            "type": "circuit",
            "qasm_code": _QASM,
        }

    def interpret(self, raw_result, input_data):
        counts = raw_result.get("counts", {})
        total = sum(counts.values()) or 1
        probabilities = {state: c / total for state, c in counts.items()}
        return {
            "counts": counts,
            "probabilities": probabilities,
            "total_shots": total,
        }
