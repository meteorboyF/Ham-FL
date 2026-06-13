from __future__ import annotations


def create_model(name: str = "efficientnet_b0", num_classes: int = 8):
    if name != "efficientnet_b0":
        raise ValueError(f"Unsupported model: {name}")
    try:
        import torch.nn as nn
        from torchvision.models import efficientnet_b0
    except Exception as exc:
        raise NotImplementedError("EfficientNet-B0 requires torch and torchvision to be installed.") from exc

    model = efficientnet_b0(weights=None)
    in_features = model.classifier[1].in_features
    model.classifier[1] = nn.Linear(in_features, num_classes)
    return model
