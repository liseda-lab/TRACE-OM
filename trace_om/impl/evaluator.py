"""Compatibility imports for the evaluator module moved in TRACE-OM."""

from .evaluators.builtin import BuiltinEvaluator

Evaluator = BuiltinEvaluator

__all__ = ["BuiltinEvaluator", "Evaluator"]
