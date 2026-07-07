import yaml
import time
import json
import psutil
from pathlib import Path

from rpdq.rpdq_multi_hybrid import MultiHybridManager
from rpdq.rpdq_fallback import FallbackManager
from rpdq.rpdq_shamir import ShamirSecretSharing

RESULTS_DIR = Path("benchmarks/results")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

def load_config(path):
    with open(path, "r") as f:
        return yaml.safe_load(f)

def measure_memory():
    process = psutil.Process()
    return process.memory_info().rss // 1024  # KB

def run_experiment(config_path):
    config = load_config(config_path)
    results = []

    algorithms = (
        config["pqc_algorithms"]["tier1"]
        + config["pqc_algorithms"]["tier2"]
        + config["pqc_algorithms"]["tier3"]
    )

    hybrid = MultiHybridManager(algorithms)
    shamir = ShamirSecretSharing()

    for i in range(config["benchmark"]["iterations"]):
        mem_before = measure_memory()

        start = time.perf_counter()
        keys = hybrid.generate_keys()
        keygen_time = (time.perf_counter() - start) * 1000

        secret = int.from_bytes(b"RPDQ_SECRET", "big")
        shares = shamir.split_secret(
            secret,
            config["shamir"]["threshold"],
            config["shamir"]["shares"],
        )

        mem_after = measure_memory()

        results.append({
            "iteration": i,
            "keygen_time_ms": keygen_time,
            "memory_kb": mem_after - mem_before,
            "shares_generated": len(shares),
        })

    return results, config["environment"]["name"]

def main():
    for cfg in Path("benchmarks/experiments").glob("*.yaml"):
        data, env = run_experiment(cfg)
        output = RESULTS_DIR / f"results_{env}.json"
        with open(output, "w") as f:
            json.dump(data, f, indent=2)
        print(f"[OK] Résultats sauvegardés : {output}")

if __name__ == "__main__":
    main()
