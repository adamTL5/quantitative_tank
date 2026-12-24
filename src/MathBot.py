from robocode_tank_royale.bot_api import Bot ,BotInfo
from robocode_tank_royale.bot_api.events import ScannedBotEvent, HitByBulletEvent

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
        del scanned_bot_event
        self.fire(1)

    # We were hit by a bullet -> turn perpendicular to the bullet
    def on_hit_by_bullet(self, hit_by_bullet_event: HitByBulletEvent) -> None:
        # Calculate the bearing to the direction of the bullet
        bearing = self.calc_bearing(hit_by_bullet_event.bullet.direction)

        # Turn 90 degrees to the bullet direction based on the bearing
        self.turn_right(90 - bearing)


def main() -> None:
    bot = MyFirstBot()
    bot.start()


if __name__ == "__main__":
    main()