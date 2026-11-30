"""Compatibility at the TRACE-OM installation and saved-run boundaries."""

import json
from importlib import metadata
from pathlib import Path

from trace_om.environment import getenv, prefixed_env, require_env
from trace_om.plugins import plugin_entries
from trace_om.runs import RunReader


def test_installed_names_and_python_trace_module():
    import trace
    import trace_om

    entries = {ep.name: ep.value for ep in metadata.distribution("TRACE-OM").entry_points}
    assert entries["trace"] == "trace_om.delivery.cli.main:main"
    assert entries["trace-eval"] == entries["bioml-eval"]
    assert entries["trace-inspect"] == "trace_om_inspect.cli:main"
    assert Path(trace.__file__).resolve() != Path(trace_om.__file__).resolve()
    assert hasattr(trace, "Trace")


def test_current_environment_takes_precedence_over_old_limits(monkeypatch):
    monkeypatch.setenv("EXACT_OPENROUTER_REQUEST_CAP", "0")
    monkeypatch.delenv("TRACE_OPENROUTER_REQUEST_CAP", raising=False)
    assert require_env("TRACE_OPENROUTER_REQUEST_CAP") == "0"
    assert prefixed_env("TRACE_OPENROUTER_")["TRACE_OPENROUTER_REQUEST_CAP"] == "0"
    monkeypatch.setenv("TRACE_OPENROUTER_REQUEST_CAP", "2")
    assert getenv("TRACE_OPENROUTER_REQUEST_CAP") == "2"
    assert prefixed_env("TRACE_OPENROUTER_")["TRACE_OPENROUTER_REQUEST_CAP"] == "2"


def test_predecessor_run_can_be_read_in_place(tmp_path):
    manifest = tmp_path / "run_manifest.json"
    manifest.write_text(json.dumps(dict(schema_version=1, layout_version=2,
                                        exact_version="2.0.0", sessions=[], artifacts=[])))
    (tmp_path / "exact.log").touch()
    original = manifest.read_bytes()
    run = RunReader.open(tmp_path)
    assert run.manifest()["trace_version"] == "2.0.0"
    assert run.layout.log_path.name == "exact.log"
    assert manifest.read_bytes() == original


def test_plugin_registration_prefers_trace_group():
    previous = metadata.EntryPoint(name="custom", value="previous:handler", group="exact.sources")
    current = metadata.EntryPoint(name="custom", value="current:handler", group="trace_om.sources")
    old_only = metadata.EntryPoint(name="rdf-custom", value="previous:rdf", group="exact.sources")
    registered = metadata.EntryPoints([previous, current, old_only])
    assert plugin_entries(registered, "trace_om.sources") == [current, old_only]


def test_existing_demo_and_local_library_settings(monkeypatch, tmp_path):
    import pytest

    pytest.importorskip("pydantic_settings")
    from trace_om_inspect.settings import InspectSettings

    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("EXACT_INSPECT_PROFILE", "public_demo")
    monkeypatch.delenv("TRACE_INSPECT_PROFILE", raising=False)
    monkeypatch.delenv("EXACT_INSPECT_LIBRARY_DIR", raising=False)
    monkeypatch.delenv("TRACE_INSPECT_LIBRARY_DIR", raising=False)
    old_library = tmp_path / ".exact-explain" / "library"
    old_library.mkdir(parents=True)
    assert InspectSettings().profile == "public_demo"
    assert InspectSettings().library_dir == old_library
    monkeypatch.setenv("TRACE_INSPECT_PROFILE", "local_app")
    assert InspectSettings().profile == "local_app"
    current = tmp_path / ".trace-om" / "library"
    current.mkdir(parents=True)
    assert InspectSettings().library_dir == current
