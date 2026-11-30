# Migration

## Moving from EXACT-OM to TRACE-OM

Install TRACE-OM from this repository. Replace the old `exact` command with `trace`, `exact-eval` with `trace-eval`, and `exact-inspect` with `trace-inspect`. In Python, import from `trace_om` and `trace_om_inspect`. You can also run the matcher with `python -m trace_om`.

Use `TRACE_*` for environment settings. Existing `EXACT_*` settings still work as fallbacks, including hosted-request limits. The explanation interface opens existing inspection bundles and reuses the previous local library if a new library has not been created. Saved-run and bundle format identifiers are retained so existing files can be read in place.

## Migrating a v1 configuration

The `trace align` command and `AlignmentRunner` use the configurable matching pipeline. The legacy `trace -s ... -t ... -o ...` invocation also dispatches to alignment. Shell scripts can use the process exit status to detect success.

1. Convert an unversioned configuration with `trace config migrate old.yaml -o v2.yaml` and review the report.
2. Run the converted configuration with `trace align` and a fresh output directory. Native OWL input no longer requires a JVM. Legacy JVM options are accepted with a warning.
3. Use `trace run info` to inspect the result, or [open it in the TRACE-OM explanation interface](docs/local-tool.md). The viewer uses the saved run and the ontology versions that produced it.

To adopt the staged matcher, begin with the bundled `native` or `local` profile and follow the [matching workflow](docs/pipeline.md). Train the selection model on the relevant task. Older fitted models have their own feature and implementation requirements. See [importing a fitted model](docs/acceptance.md#apply-a-previously-fitted-model) for supported formats.
