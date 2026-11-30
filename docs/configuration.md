# Configuration and inputs

Generate a profile in the directory where the run will be configured:

```sh
trace config profile native -o native.yaml
trace config profile local -o local.yaml
trace config profile biokg -o biokg.yaml
trace config default -o defaults.yaml
```

| Profile | Inputs | Intended use |
| --- | --- | --- |
| `native` | Two RDF/XML ontologies and the owning class IRI prefixes | Retrieve candidates and compute pair evidence for full alignment |
| `local` | Two ontologies and a TSV of candidate lists | Score supplied candidates and fit a pairwise ranker |
| `biokg` | Configured knowledge-graph inputs | Run the configurable `trace align` workflow |

The YAML controls input adapters, candidate generation, evidence channels, models and outputs. The `native` and `local` profiles pin their encoders. Language-model equivalence decisions run as a [separate stage](decisions.md). Within `matching.channels`, disabling an enhanced variant can leave its baseline evidence channel active.

## Public Bio-ML task data

```sh
trace data list
trace data pull bioml/ncit-doid --root data
trace data verify bioml/ncit-doid --root data
```

The `bioml` alias selects the [pinned Bio-ML 2026 track](https://github.com/liseda-lab/TRACE-OM/blob/main/trace_om/tracks/builtin/bioml_hf.yaml). The command prints paths for the source, target, public references and unlabelled TEST pool. For this example, `data/bioml_hf/ncit-doid/` contains `source.owl`, `target.owl`, `refs/train.tsv`, `refs/valid.tsv` and `candidates/candidates.tsv`. Labelled ranking pools are in `extras/train_candidates.tsv` and `extras/valid_candidates.tsv`. NCIT–DOID uses public ontology files. For `snomed-fma` and `snomed-ncit`, place the licensed `SNOMED.owl` at `data/user_supplied/bioml_hf/SNOMED.owl` first. Retrieval verifies its checksum. See the [Bio-ML ontology inventory](https://bio-ml.oaei-ml.org/ontologies/).

## Other inputs

For full alignment, pass the owning class namespaces using `--source-prefix` and `--target-prefix`. Repeat a flag if an ontology owns multiple namespaces. Imported classes can contribute context. Owning namespaces determine which classes are eligible mapping endpoints. For ranking, pass the original candidate TSV with `--candidates`.

The configurable `trace align` command also supports OWL/RDF and CSV knowledge-graph adapters. Use `trace align --help` for `--input-format` and source/target adapter options. To migrate a v1 configuration, run `trace config migrate old.yaml -o migrated.yaml` and review the migration report.

### Properties and individuals

Set `matching.entity_kinds` in a configurable alignment YAML to the kinds to match. For example, to align object and data properties:

```yaml
config_version: 2
matching:
  entity_kinds: [object_property, data_property]
```

Run `trace align -s source.owl -t target.owl -y properties.yaml -o runs/properties` with that file. Use `individual` for named individuals and `class` for classes.

### CSV knowledge graphs

Use one graph directory per side. Its `kg.yaml` describes the triples files, their subject/predicate/object columns, optional labels, and any hierarchy relations. The repository includes a [small graph descriptor](https://github.com/liseda-lab/TRACE-OM/blob/main/tests/fixtures/kg_csv/kg.yaml). With both directories and a task candidate pool:

```sh
trace config profile biokg -o biokg.yaml
trace align -s source-kg -t target-kg -c candidates.tsv -y biokg.yaml -o runs/biokg
```

The BioKG profile preserves the supplied pool and writes typed TSV output. Configure the hierarchy relation names for each graph in the profile.
