# AQ ENSCAPE AI BRIDGE — V2.0 PoC 01

Aqua Mina — Architecture A+B: SketchUp extension plus external Windows helper.

## PoC scope
This proof of concept only enumerates visible Windows window titles and PID candidates with the word **Enscape**. A match is **not** an Enscape SDK connection, nor proof that Enscape is rendering. The helper is read-only; it never injects code, changes Enscape settings, starts background polling, or changes SketchUp models.

### Run (Windows, Python 3.12+)
```powershell
python -m unittest discover -s bridge -v
python bridge/connection.py
```
Run once with Enscape closed and once while Enscape 4.8 is open; verify PID in Task Manager > Details. If the window is not listed, record the full window title and PID from Task Manager and treat the PoC as NOT PASSED.

### GitHub CI
The workflow `.github/workflows/bridge.yml` runs the five unit tests and non-invasive probe on Windows and Ubuntu. GitHub-hosted runners **do not have Enscape installed**; passing CI is not acceptance of live Enscape integration.

### Acceptance gate
1. No code injection, process writes, or SketchUp model edits.
2. False-positive handling and empty-window behavior proven by unit tests.
3. GitHub Windows and Ubuntu CI pass.
4. Physical SketchUp 2025 + Enscape 4.8 machine test confirms candidate title and PID, without freezing.

Only after acceptance start PoC 02 (live telemetry). Baseline V1.0 RC1 source remains a separate download pending full repository import; **do not interpret this repository branch as a complete SketchUp extension installer**.
