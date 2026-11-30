# Installation

The matcher supports Python 3.10–3.12. Use Python 3.11 or 3.12 to install both the matcher and the TRACE-OM explanation interface in the same environment. Installing the `TRACE-OM` distribution provides the `trace` command and the `trace_om` Python package. The examples use a POSIX shell.

```sh
git clone https://github.com/liseda-lab/TRACE-OM.git
cd TRACE-OM
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install .
trace --help
```

If installing from a release wheel on disk, substitute `python -m pip install ./trace_om-2.0.0-py3-none-any.whl` for the source installation command.

## Try a small alignment

After installation, run this example from any writable directory. It uses bundled OWL files and string matching on CPU. The `-c` argument supplies a candidate pool and `-y` selects its configuration.

```sh
trace config example --output demo
trace align -s demo/mini_src.owl -t demo/mini_tgt.owl \
  -c demo/mini_test.cands.tsv -y demo/config.yaml -o runs/demo
trace run info runs/demo
```

Open the saved result in the [explanation interface](local-tool.md#open-the-example-alignment) or export it with `trace run export runs/demo --format jsonl --output evidence.jsonl`.

## Choose the components

| Component | Install from the checkout | Use |
| --- | --- | --- |
| Matcher and built-in evaluation | `python -m pip install .` | `trace align`, `trace score`, `trace acceptance`, `trace rank`, `trace eval` |
| TRACE-OM explanation interface | `python -m pip install -e '.[viz]'` | Build the frontend once, then run `trace-inspect serve`. See [local installation](local-tool.md#install-the-explanation-interface). |
| Bio-ML evaluator integration | `python -m pip install '.[bioml-eval]'` | Select the `bioml` evaluation backend. |
| Optional ontology reasoning | `python -m pip install '.[reasoning]'` | Use the configured reasoner adapters. The native matcher reads OWL directly. |
| Elephant-1 inference | [Install the decision runtime](decisions.md#install-the-gpu-runtime) in a second environment | Use the GPU environment for `trace decisions run` and the matcher environment for preparation and application. |

## Encoders and GPU support

On Apple Silicon, use a native arm64 Python interpreter. The Intel macOS wheels available under Rosetta do not satisfy the package’s PyTorch requirement. On Linux, choose a PyTorch build compatible with the host GPU and driver before installing the matcher. A CPU-only PyTorch build also supports encoder inference. The native profile retrieves with MiniLM and scores evidence with SapBERT and BGE. The first model-backed run downloads the configured revisions. For offline operation, populate the model cache in advance or configure local encoder directories. Set `HF_HOME` to select a writable cache with room for the weights.

The [matching workflow](pipeline.md) describes the model-backed stages. Viewing an existing inspection bundle requires neither weights nor a GPU.
