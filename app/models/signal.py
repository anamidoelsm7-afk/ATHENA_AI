from dataclasses import dataclass


@dataclass
class Signal:
    symbol: str
    action: str
    confidence: float
    reason: str
