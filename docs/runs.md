# Run files and checkpoints

## Configurable alignment runs

`trace align` writes the alignment, `run_manifest.json`, explanations and checkpoints beneath its output directory. Inspect the run or export its evidence as JSONL:

```sh
trace run info runs/demo
trace run export runs/demo --format jsonl --output evidence.jsonl
trace run clean runs/demo --dry-run
```

The last command previews cleanup. Retain checkpoints while a run may need restarting, and retain the ontology inputs and manifest if it will be opened in the [explanation interface](local-tool.md).

## Staged runs

| Stage | Files to retain | Restart behaviour |
| --- | --- | --- |
| Native scoring | `pairs.jsonl`, `sources.txt`, `anchors.json`, candidate and shard checkpoints, `identity.json`, `complete.json` and global `scope.json` | `trace score` verifies saved shards and resumes at a source boundary. |
| Elephant decisions | `plan.json`, `requests.jsonl`, probability cache, applied JSONL and its receipt | `trace decisions run` commits each completed response. Repeat with the same plan and cache. |
| Acceptance | Model bundle, fold checkpoints, `mappings.csv`, `alignment.rdf`, `completion.json` | `trace acceptance fit` reuses completed folds. Applying a fitted model produces the alignment. |
| Ranking | Model JSON, fold checkpoints, ordered TSV, `.scores.json`, `.receipt.json` and original queries | `trace rank fit` reuses compatible folds. The TSV and sidecars preserve query order and scores. |

Repeat the stage command with the same inputs and output path after interruption. If an input, model, configuration or implementation changes, start the affected stage in a new output directory. Earlier stages can be reused when their recorded inputs still match. Keep stage outputs and their manifests together when moving a run.

Native shards and the consolidated `pairs.jsonl` both contain pair evidence. The shards permit restart and the consolidated file feeds downstream stages. Full-alignment acceptance needs the complete candidate population and holds the scored edge table and feature matrix in memory. Size RAM for the largest ontology pair. For the smaller set of files needed to distribute an inspection bundle, see the [explanation interface guide](local-tool.md#share-a-bundle).
