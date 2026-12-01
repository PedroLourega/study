from pathlib import Path
import tomllib

CONFIG_PATH = Path(__file__).resolve().parent.parent / "settings.toml"


def load_settings():
    with open(CONFIG_PATH, "rb") as f:
        return tomllib.load(f)
