'''
    teleport_pod.py

    Teleport pod used to teleport to enclosed spaces. Because of this
    teleport pods cannot be randomly placed and are manually placed beforehand.
    Therefore teleport pods are nto considered a spawnable
'''
from assets.position.position2d import Position2D
from typing import List

class TeleportPods:
    def __init__(self) -> None:
        self._positions: List[Position2D] = []
        self._pods_limit: int = 2
        self._entity: str = 'T'
        self._teleported: bool = False
        self.maintain_limit()

    def maintain_limit(self) -> None:
        while len(self._positions) > self._pods_limit:
            self._positions.remove(self._positions[-1])

    def add_position(self, position: Position2D) -> None:
        if len(self._positions) == self._pods_limit:
            return
        
        self._positions.append(position)

    def size(self) -> int:
        return len(self._positions)

    def empty(self) -> bool:
        return len(self._positions) == 0

    def is_teleported(self) -> bool:
        return self._teleported

    def toggle_teleported(self) -> None:
        self._teleported = not self._teleported