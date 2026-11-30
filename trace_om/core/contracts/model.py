"""Torch model contract for registered scoring components."""

import torch

from trace_om.core.contracts import SelfRegisteringComponent
from trace_om.core.entities.registry import ComponentType

nn = torch.nn
Tensor = torch.Tensor


class IModel(nn.Module, SelfRegisteringComponent):
    """Base class for trainable and inference-only TRACE-OM models."""

    component_type = ComponentType.MODEL

    def __init__(self, **kwargs):
        """Initialize the underlying Torch module."""

        super(IModel, self).__init__()

    def forward(self, x: Tensor) -> Tensor:
        """Compute model output for ``x`` in concrete subclasses."""

        pass
