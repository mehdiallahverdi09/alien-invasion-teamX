"""Oyunun bütün ayarları bir yerdə: Settings sinfi."""


class Settings:
    """Oyunun statik ayarlarını saxlayan sinif."""

    def __init__(self) -> None:
        """Ayarları başlanğıc qiymətlərlə doldurur."""
        self.screen_width = 1000
        self.screen_height = 650
        self.bg_color = (10, 40, 90)
        self.caption = "Sualtı Qayıq Müdafiəsi"
        self.fps = 120

        self.ship_speed_factor = 1.5
        self.turbo_multiplier = 2

        self.bullet_speed_factor = 3
        self.bullet_width = 6
        self.bullet_height = 18
        self.bullet_color = (255, 80, 60)
        self.bullets_allowed = 3

        self.shoot_sound_path = "sounds/shoot.wav"
