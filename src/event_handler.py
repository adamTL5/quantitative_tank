from typing import TypedDict

from robocode_tank_royale.bot_api import BulletState
from robocode_tank_royale.bot_api.events import ScannedBotEvent
from robocode_tank_royale.bot_api.graphics.color import Color


BULLET_TTL_TURNS = 30


class EnemyInfo(TypedDict):
    scanned_by_bot_id: int
    scanned_bot_id: int
    turn_number: int
    energy: float
    x: float
    y: float
    direction: float
    speed: float
    critical: bool


class BulletInfo(TypedDict):
    bullet_id: int
    owner_id: int
    power: float
    x: float
    y: float
    direction: float
    speed: float
    color: Color
    first_seen_turn: int
    last_seen_turn: int
    last_event: str
    last_event_critical: bool
    active: bool
    damage: float | None
    energy: float | None
    victim_id: int | None
    hit_bullet_id: int | None
    hit_bullet_owner_id: int | None


def update_enemy_data(
    enemies: dict[int, EnemyInfo], scanned_bot_event: ScannedBotEvent
) -> None:
    enemy_id = scanned_bot_event.scanned_bot_id
    enemies[enemy_id] = {
        "scanned_by_bot_id": scanned_bot_event.scanned_by_bot_id,
        "scanned_bot_id": enemy_id,
        "turn_number": scanned_bot_event.turn_number,
        "energy": scanned_bot_event.energy,
        "x": scanned_bot_event.x,
        "y": scanned_bot_event.y,
        "direction": scanned_bot_event.direction,
        "speed": scanned_bot_event.speed,
        "critical": scanned_bot_event.critical,
    }


def update_bullet_data(
    bullets: dict[int, BulletInfo],
    bullet: BulletState,
    turn_number: int,
    event_name: str,
    event_critical: bool,
    active: bool,
    damage: float | None = None,
    energy: float | None = None,
    victim_id: int | None = None,
    hit_bullet: BulletState | None = None,
) -> None:
    existing = bullets.get(bullet.bullet_id)
    bullets[bullet.bullet_id] = {
        "bullet_id": bullet.bullet_id,
        "owner_id": bullet.owner_id,
        "power": bullet.power,
        "x": bullet.x,
        "y": bullet.y,
        "direction": bullet.direction,
        "speed": bullet.speed,
        "color": bullet.color,
        "first_seen_turn": (
            existing["first_seen_turn"] if existing else turn_number
        ),
        "last_seen_turn": turn_number,
        "last_event": event_name,
        "last_event_critical": event_critical,
        "active": active,
        "damage": damage if damage is not None else (
            existing["damage"] if existing else None
        ),
        "energy": energy if energy is not None else (
            existing["energy"] if existing else None
        ),
        "victim_id": victim_id if victim_id is not None else (
            existing["victim_id"] if existing else None
        ),
        "hit_bullet_id": (
            hit_bullet.bullet_id if hit_bullet is not None else
            existing["hit_bullet_id"] if existing else None
        ),
        "hit_bullet_owner_id": (
            hit_bullet.owner_id if hit_bullet is not None else
            existing["hit_bullet_owner_id"] if existing else None
        ),
    }


def remove_expired_bullets(
    bullets: dict[int, BulletInfo],
    current_turn: int,
    max_age: int = BULLET_TTL_TURNS,
) -> None:
    expired_ids = [
        bullet_id
        for bullet_id, bullet in bullets.items()
        if current_turn - bullet["last_seen_turn"] >= max_age
    ]
    for bullet_id in expired_ids:
        del bullets[bullet_id]
