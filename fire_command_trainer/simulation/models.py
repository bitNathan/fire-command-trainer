# sim_core/models.py
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional, Any, Literal
import math
import uuid

Coord = Tuple[float, float]
Polygon = List[Coord]
ObjectType = Literal["room", "furniture"]


def _validate_polygon(poly: Polygon) -> None:
    if not isinstance(poly, list) or len(poly) < 3:
        raise ValueError(
            "polygon must be a list of at least 3 (x,y) coordinates"
        )


def polygon_centroid(poly: Polygon) -> Coord:
    """Simple centroid for a non‑self‑intersecting polygon (2D)."""
    _validate_polygon(poly)
    signed_area = 0.0
    cx = 0.0
    cy = 0.0
    for i in range(len(poly)):
        x0, y0 = poly[i]
        x1, y1 = poly[(i + 1) % len(poly)]
        a = x0 * y1 - x1 * y0
        signed_area += a
        cx += (x0 + x1) * a
        cy += (y0 + y1) * a
    if math.isclose(signed_area, 0.0):
        # fallback to average of points
        xs = [p[0] for p in poly]
        ys = [p[1] for p in poly]
        return (sum(xs) / len(xs), sum(ys) / len(ys))
    signed_area *= 0.5
    cx /= (6.0 * signed_area)
    cy /= (6.0 * signed_area)
    return (cx, cy)


@dataclass
class FireState:
    object_id: str
    obj_type: ObjectType
    ignition_time: float
    intensity: float
    is_burning: bool = True

    def to_dict(self):
        return {
            "object_id": self.object_id,
            "obj_type": self.obj_type,
            "ignition_time": self.ignition_time,
            "intensity": self.intensity,
            "is_burning": self.is_burning,
        }

    @classmethod
    def from_dict(cls, d):
        return cls(
            object_id=d["object_id"],
            obj_type=d["obj_type"],
            ignition_time=float(d["ignition_time"]),
            intensity=float(d["intensity"]),
            is_burning=bool(d.get("is_burning", True)),
        )


@dataclass
class StructFire:
    """Representation of the entire fire on/in a structure.
    All attributes within are considered to be on fire.

    - rooms: dict of all burning room and their firestates
    - furniture: dict of all burning objects and their firestates
    """
    states: Dict[str, FireState] = field(default_factory=dict)

    @property
    def burning_ids(self) -> set[str]:
        return {oid for oid, s in self.states.items() if s.is_burning}

    def ignite(self, object_id: str, obj_type: ObjectType, time: int, intensity: float):
        if object_id in self.states and self.states[object_id].is_burning:
            self.states[object_id].intensity = min(
                1.0, self.states[object_id].intensity + 0.1
            )
            return
        self.states[object_id] = FireState(object_id, obj_type, time, intensity)

    def extinguish(self, object_id: str):
        s = self.states.get(object_id)
        if s:
            s.is_burning = False

    def is_burning(self, object_id: str) -> bool:
        s = self.states.get(object_id)
        return bool(s and s.is_burning)

    def to_dict(self):
        return {"states": {oid: s.to_dict() for oid, s in self.states.items()}}

    @classmethod
    def from_dict(cls, d):
        states = {oid: FireState.from_dict(sd) for oid, sd in d.get("states", {}).items()}
        return cls(states=states)


@dataclass
class Material:
    """Physical material properties"""
    id: str
    burnability: float  # 0.0 - 1.0
    # TODO physics properties for burning
    # ignition_temp: float  # C
    # heat_capacity: Optional[float] = None  # J/kg·K
    # density: Optional[float] = None  # kg/m^3

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "burnability": self.burnability,
        }

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> "Material":
        return cls(
            id=d["id"],
            burnability=float(d.get("burnability", 0.0))
        )


@dataclass
class Furniture:
    """Room Contents"""
    id: str
    material: Material
    pos: Coord = None  # (local?) coordinate inside room
    orientation_deg: float = 0.0
    # TODO image representation / file
    # TODO physics properties
    # fuel_load: float  # kg?
    # surface_area: float  # m^2?
    # ignition_temp: float  # C?

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "material": self.material.to_dict(),
            "pos": self.pos,
            "orientation_deg": self.orientation_deg,
        }

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> "Furniture":
        return cls(
            id=d["id"],
            material=Material.from_dict(d["material"]) if isinstance(
                d.get("material"), dict) else d["material"],
            pos=tuple(d["pos"]) if d.get("pos") is not None else None,
            orientation_deg=float(d.get("orientation_deg", 0.0)),
        )


OpeningType = Literal["door", "window", "hole", "stair"]


@dataclass
class Opening:
    """Connection from one room to another, or outside structure"""
    id: str
    type: OpeningType
    # to_room = room id this opening connects to (None for exterior)
    to_room: Optional[str] = None
    pos: Coord = (0.0, 0.0)  # local coordinate on room polygon edge
    width: float = 0.9  # meters
    # TODO for physics / airflow get area using some height
    is_open: bool = True

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "type": self.type,
            "to_room": self.to_room,
            "pos": self.pos,
            "width": self.width,
            "is_open": self.is_open,
        }

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> "Opening":
        return cls(
            id=d["id"],
            type=d.get("type", "door"),
            to_room=d.get("to_room"),
            pos=tuple(d.get("pos", (0.0, 0.0))),
            width=float(d.get("width", 0.9)),
            is_open=bool(d.get("is_open", True)),
        )


@dataclass
class Room:
    """
    Room with geometry and semantic properties.

    - polygon: 2D footprint in local building coordinates (clockwise or ccw).
    - openings: list of Opening objects; adjacency is derived from
        openings' to_room.
    - furniture: contents that contribute to fuel load and occlusion.
    """
    id: str
    polygon: Polygon
    floor_material: Material
    ceiling_material: Material
    wall_materials: List[Material] = field(default_factory=list)
    furniture: List[Furniture] = field(default_factory=list)
    openings: List[Opening] = field(default_factory=list)
    # TODO physics values
    # height and/or volume
    # air_temp
    # smoke and air density
    # track burnability / burn status for walls / floor / ceiling explicitly
    #   instead of per room

    # derived fields (not serialized by default unless to_dict includes them)
    centroid: Coord = field(init=False)

    def __post_init__(self) -> None:
        _validate_polygon(self.polygon)
        self.centroid = polygon_centroid(self.polygon)
        # Basic validation
        if any(not isinstance(w, Material) for w in self.wall_materials):
            raise TypeError("wall_materials must be a list of Material")
        if any(not isinstance(f, Furniture) for f in self.furniture):
            raise TypeError("furniture must be a list of Furniture")
        if any(not isinstance(o, Opening) for o in self.openings):
            raise TypeError("openings must be a list of Opening")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "polygon": [list(p) for p in self.polygon],
            "floor_material": self.floor_material.to_dict(),
            "ceiling_material": self.ceiling_material.to_dict(),
            "wall_materials": [m.to_dict() for m in self.wall_materials],
            "furniture": [f.to_dict() for f in self.furniture],
            "openings": [o.to_dict() for o in self.openings]
        }

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> "Room":
        return cls(
            id=d["id"],
            polygon=[tuple(p) for p in d["polygon"]],
            floor_material=Material.from_dict(
                d["floor_material"]) if isinstance(
                    d.get("floor_material"), dict) else d["floor_material"],
            ceiling_material=Material.from_dict(
                d["ceiling_material"]) if isinstance(
                    d.get("ceiling_material"), dict) else d["ceiling_material"],
            wall_materials=[
                Material.from_dict(m) if isinstance(m, dict) else m for m in d.get(
                    "wall_materials", [])],
            furniture=[Furniture.from_dict(f) if isinstance(
                f, dict) else f for f in d.get("furniture", [])],
            openings=[Opening.from_dict(o) if isinstance(
                o, dict) else o for o in d.get("openings", [])]
        )


@dataclass
class Structure:
    """
    Building/structure container.

    - rooms: mapping room_id -> Room
    - adjacency: adjacency mapping (room_id -> list[room_id])
    - fire: StructFire object containing all rooms with fire and all objects on fire)
    """
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    rooms: Dict[str, Room] = field(default_factory=dict)
    adjacency: Dict[str, List[str]] = field(default_factory=dict)
    fire: StructFire = field(default_factory=StructFire)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        # Ensure adjacency keys exist in rooms
        for r in list(self.adjacency.keys()):
            if r not in self.rooms:
                raise KeyError(f"adjacency references unknown room id: {r}")
        # Derive adjacency from openings if given adjacency is empty
        if not self.adjacency:
            self._derive_adjacency_from_openings()

    def _derive_adjacency_from_openings(self) -> None:
        adj: Dict[str, List[str]] = {rid: [] for rid in self.rooms}
        for rid, room in self.rooms.items():
            for op in room.openings:
                if op.to_room and op.to_room in self.rooms:
                    adj[rid].append(op.to_room)
        self.adjacency = adj

    def room_centroid(self, room_id: str) -> Coord:
        return self.rooms[room_id].centroid

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "rooms": {rid: room.to_dict() for rid, room in self.rooms.items()},
            "adjacency": self.adjacency,
            "fire": self.fire,
            "metadata": self.metadata,
        }

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> "Structure":
        rooms = {
            rid: Room.from_dict(rdict) for rid,
            rdict in d.get("rooms", {}).items()
        }
        adjacency = d.get("adjacency", {})
        return cls(
            id=d.get("id", str(uuid.uuid4())),
            rooms=rooms,
            adjacency=adjacency,
            metadata=d.get("metadata", {}),
        )
