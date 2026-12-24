from robocode_tank_royale.bot_api import Bot ,BotInfo
from robocode_tank_royale.bot_api.events import (
    BulletFiredEvent,
    BulletHitBotEvent,
    BulletHitBulletEvent,
    BulletHitWallEvent,
    HitByBulletEvent,
    ScannedBotEvent,
    TickEvent,
)
from event_handler import (
    BULLET_TTL_TURNS,
    BulletInfo,
    EnemyInfo,
    remove_expired_bullets,
    update_bullet_data,
    update_enemy_data,
)

class MyFirstBot(Bot):
    def __init__(self):
        bot_info = BotInfo(
            name="My First Bot",
            version="1.0",
            authors=["Your Name"],
            description="My first bot",
            country_codes=["US"],
            game_types={"classic"},
            platform="Python 3.10",
            programming_lang="Python",
        )
        super().__init__(bot_info)
        self.enemies: dict[int, EnemyInfo] = {}
        self.bullets: dict[int, BulletInfo] = {}
        self.bullet_round_number: int | None = None

    # Called when a new round is started -> initialize and do some movement
    def run(self) -> None:
        # Repeat while the bot is running
        while self.running:
            self.forward(100)
            self.turn_gun_left(360)
            self.back(100)
            self.turn_gun_left(360)

    # We saw another bot -> fire!
    def on_scanned_bot(self, scanned_bot_event: ScannedBotEvent) -> None:
        update_enemy_data(self.enemies, scanned_bot_event)
        self.fire(1)

    def on_tick(self, tick_event: TickEvent) -> None:
        if self.bullet_round_number != tick_event.round_number:
            self.bullets.clear()
            self.bullet_round_number = tick_event.round_number

        if tick_event.bullet_states is not None:
            for bullet in tick_event.bullet_states:
                if bullet is not None:
                    update_bullet_data(
                        self.bullets,
                        bullet,
                        tick_event.turn_number,
                        "tick",
                        tick_event.critical,
                        active=True,
                    )

        remove_expired_bullets(
            self.bullets,
            tick_event.turn_number,
            max_age=BULLET_TTL_TURNS,
        )

    def on_bullet_fired(self, bullet_fired_event: BulletFiredEvent) -> None:
        update_bullet_data(
            self.bullets,
            bullet_fired_event.bullet,
            bullet_fired_event.turn_number,
            "fired",
            bullet_fired_event.critical,
            active=True,
        )

    # We were hit by a bullet -> turn perpendicular to the bullet
    def on_hit_by_bullet(self, hit_by_bullet_event: HitByBulletEvent) -> None:
        update_bullet_data(
            self.bullets,
            hit_by_bullet_event.bullet,
            hit_by_bullet_event.turn_number,
            "hit_by_bullet",
            hit_by_bullet_event.critical,
            active=False,
            damage=hit_by_bullet_event.damage,
            energy=hit_by_bullet_event.energy,
        )

        # Calculate the bearing to the direction of the bullet
        bearing = self.calc_bearing(hit_by_bullet_event.bullet.direction)

        # Turn 90 degrees to the bullet direction based on the bearing
        self.turn_right(90 - bearing)

    def on_bullet_hit(self, bullet_hit_bot_event: BulletHitBotEvent) -> None:
        update_bullet_data(
            self.bullets,
            bullet_hit_bot_event.bullet,
            bullet_hit_bot_event.turn_number,
            "hit_bot",
            bullet_hit_bot_event.critical,
            active=False,
            damage=bullet_hit_bot_event.damage,
            energy=bullet_hit_bot_event.energy,
            victim_id=bullet_hit_bot_event.victim_id,
        )

    def on_bullet_hit_bullet(
        self, bullet_hit_bullet_event: BulletHitBulletEvent
    ) -> None:
        update_bullet_data(
            self.bullets,
            bullet_hit_bullet_event.bullet,
            bullet_hit_bullet_event.turn_number,
            "hit_bullet",
            bullet_hit_bullet_event.critical,
            active=False,
            hit_bullet=bullet_hit_bullet_event.hit_bullet,
        )
        update_bullet_data(
            self.bullets,
            bullet_hit_bullet_event.hit_bullet,
            bullet_hit_bullet_event.turn_number,
            "hit_by_bullet",
            bullet_hit_bullet_event.critical,
            active=False,
            hit_bullet=bullet_hit_bullet_event.bullet,
        )

    def on_bullet_hit_wall(self, bullet_hit_wall_event: BulletHitWallEvent) -> None:
        update_bullet_data(
            self.bullets,
            bullet_hit_wall_event.bullet,
            bullet_hit_wall_event.turn_number,
            "hit_wall",
            bullet_hit_wall_event.critical,
            active=False,
        )


def main() -> None:
    bot = MyFirstBot()
    bot.start()


if __name__ == "__main__":
    main()