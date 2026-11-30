"""Entry points for the matcher and its earlier plugin namespace."""


def plugin_entries(discovered, group):
    """Prefer current registrations when both groups declare the same plugin."""
    entries = {}
    for namespace in (group, group.replace("trace_om.", "exact.", 1)):
        if hasattr(discovered, "select"):
            group_entries = discovered.select(group=namespace)
        else:  # Older importlib.metadata backports.
            group_entries = discovered.get(namespace, ())
        for entry in group_entries:
            entries.setdefault(entry.name, entry)
    return list(entries.values())
