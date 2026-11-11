"""Execute only the new modeling notebook in a fresh isolated kernel; never overwrite outputs."""
from pathlib import Path
import sys, time, json
import nbformat
from nbclient import NotebookClient
from jupyter_client.kernelspec import KernelSpecManager

root = Path(__file__).resolve().parent
if Path(sys.prefix).resolve() != (root / ".venv").resolve():
    raise SystemExit("Run with .venv/bin/python run_modeling.py")
notebook = root / "review_effort_modeling.ipynb"
nb = nbformat.read(notebook, as_version=4)
# Explicit local kernel spec ensures execution uses this environment without global registration.
kernel_dir = root / ".venv/share/jupyter/kernels/project-checkpoint"
kernel_dir.mkdir(parents=True, exist_ok=True)
(kernel_dir / "kernel.json").write_text(json.dumps({"argv": [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"], "display_name": "Project checkpoint (.venv)", "language": "python"}))
manager = KernelSpecManager(kernel_dirs=[str(kernel_dir.parent)])
client = NotebookClient(nb, timeout=900, kernel_name="project-checkpoint", resources={"metadata": {"path": str(root)}}, kernel_spec_manager=manager)
started = time.perf_counter()
error = None
try:
    client.execute()
except Exception as exc:
    error = exc
name = "review_effort_modeling_executed" if error is None else "review_effort_modeling_failed"
output = root / "results" / (name + ".ipynb")
version = 2
while output.exists():
    output = root / "results" / f"{name}_v{version}.ipynb"
    version += 1
nbformat.write(nb, output)
print(f"Saved {output.relative_to(root)}; wall time {time.perf_counter()-started:.2f}s")
if error is not None:
    raise error
