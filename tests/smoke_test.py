"""Start a clean local engine and verify HTTP routes with standard-library Python."""
import json
from pathlib import Path
import socket
import subprocess
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
with socket.socket() as sock:
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
BASE = f"http://127.0.0.1:{port}"

def request(path, payload=None):
    body = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as response:
        assert response.status == 200, (path, response.status)
        return response.read()

def api(path, payload=None):
    return json.loads(request(path, payload))

with subprocess.Popen([str(ROOT / "build/vectra"), str(port)], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) as process:
    try:
        for _ in range(120):
            if process.poll() is not None:
                raise RuntimeError("Vectra exited before readiness")
            try:
                health = api("/status")
                break
            except (OSError, urllib.error.URLError):
                time.sleep(0.25)
        else:
            raise RuntimeError("Vectra never became ready")
        assert health["dims"] == 16
        assert health["vectorCount"] > 0
        assert health["simdActive"] is False
        assert len(api("/items")) > 0
        assert len(api("/clusters")) > 0
        assert len(api("/movies.json")) > 0
        assert b"<html" in request("/").lower()
        assert b"<html" in request("/movies.html").lower()
        for algorithm in ("bruteforce", "kdtree", "hnsw", "ivf"):
            result = api("/search", {"query": "binary search tree", "algo": algorithm, "metric": "cosine", "k": 3, "alpha": 0.5})
            assert "error" not in result, result
            assert 0 < len(result["results"]) <= 3, result
            assert result["algo"] == algorithm
            assert result["latencyUs"] >= 0
        bench = api("/bench?query=binary%20tree")
        for key in ("bruteForceUs", "kdTreeUs", "hnswUs", "ivfUs"):
            assert bench[key] > 0
        print("HTTP smoke tests passed: health, data, both dashboards, four search strategies and benchmark.")
    finally:
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()
