from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class FedBuffBuffer:
    buffer_size: int
    updates: list[Any] = field(default_factory=list)

    def add(self, update: Any) -> bool:
        self.updates.append(update)
        return len(self.updates) >= self.buffer_size

    def drain(self) -> list[Any]:
        drained = list(self.updates)
        self.updates.clear()
        return drained
