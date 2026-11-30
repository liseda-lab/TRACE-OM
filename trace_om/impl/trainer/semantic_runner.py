"""Compatibility module for the decomposed semantic alignment runner."""

from trace_om.core.entities.configs.dataset import DatasetMask
from trace_om.impl.trainer.runner import SemanticAlignmentRunner

__all__ = ["DatasetMask", "SemanticAlignmentRunner"]
