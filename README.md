# TRACE-OM

TRACE-OM aligns the classes of two ontologies and records the evidence behind each proposed correspondence. It compares labels, definitions, and the classes and properties around each candidate. When several candidates receive similar scores, a small open-weight language model, Elephant-1, can assess their equivalence from the same evidence.

TRACE-OM supports two matching tasks. **Full alignment** starts with two ontologies, retrieves candidate classes and selects a one-to-one set of correspondences. **Ranking** starts with a list of candidates for each source and returns that list in order of preference. The [explanation interface](docs/local-tool.md) opens a saved run in a browser so that a reviewer can inspect both classes, follow their hierarchies and examine the evidence behind a decision. A [hosted demo](https://exact-explain.lasige.di.fc.ul.pt/) is available for exploring prepared examples.

## Try a small alignment

Use Python 3.11 or 3.12 for the [local installation](docs/installation.md). The example generates two small ontologies and a candidate pool, then aligns them on CPU without downloading model weights.

```sh
git clone https://github.com/liseda-lab/TRACE-OM.git
cd TRACE-OM
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install .
trace config example --output demo
trace align -s demo/mini_src.owl -t demo/mini_tgt.owl \
  -c demo/mini_test.cands.tsv -y demo/config.yaml -o runs/demo
trace run info runs/demo
```

The run contains an alignment and its supporting evidence. To see why a pair was proposed, [open the example in the TRACE-OM explanation interface](docs/local-tool.md#open-the-example-alignment). To match your own ontologies with the encoders and selection models, follow the [matching workflow](docs/pipeline.md).

## Documentation

| Goal | Guide |
| --- | --- |
| Install the matcher, GPU dependencies or browser app | [Installation](docs/installation.md) |
| Retrieve candidates, score pairs and select mappings | [Matching workflow](docs/pipeline.md) · [Configuration and inputs](docs/configuration.md) |
| Run the equivalence model or reuse its saved judgements | [Elephant-1 decisions](docs/decisions.md) |
| Train a selection model | [Full alignment](docs/acceptance.md) · [Ranking](docs/ranking.md) |
| Evaluate other runs or resume an interrupted job | [Evaluation](docs/evaluation.md) · [Run files](docs/runs.md) |
| Explore or share an alignment | [Explanation interface](docs/local-tool.md) |
| Call TRACE-OM from Python or update a v1 configuration | [Python API](docs/api.md) · [Migration](MIGRATION.md) |

## Citation

For the matcher, Bio-ML 2026 experiments and the expert study of the explanation interface, cite the current submission:

> Pedro Giesteira Cotovio, Ernesto Jiménez-Ruiz and Cátia Pesquita. *Auditable Ontology Alignment for Clinical Data Integration*. Manuscript submitted to PVLDB, 2026.

TRACE-OM builds on EXACT-OM. The original public implementation and the changes that led to this repository are available in [EXACT-OM pull request #2](https://github.com/liseda-lab/Exact-OM/pull/2). For the original method and its expert validation, cite:

> Pedro Giesteira Cotovio, Susana Nunes, Ernesto Jiménez-Ruiz and Cátia Pesquita. *Interpretable Context-Aware Models Improve Expert Validation in Ontology Matching*. The Semantic Web (ESWC 2026), pp. 234–257. [DOI](https://doi.org/10.1007/978-3-032-25156-5_13)

TRACE-OM is distributed under the [Apache License 2.0](LICENSE). Ontologies and pretrained models have their own licenses.
