import configparser
import json
from pathlib import Path


class ConfigReader:
    _config = None
    _env_config = None

    # Project root directory
    BASE_DIR = Path(__file__).resolve().parent.parent

    @classmethod
    def get_config(cls):
        if cls._config is None:
            cls._config = configparser.ConfigParser()

            config_path = cls.BASE_DIR / "config" / "config.ini"

            cls._config.read(config_path)

        return cls._config

    @classmethod
    def get_env_config(cls, env="qa"):
        if cls._env_config is None:

            config_path = cls.BASE_DIR / "config" / f"{env}.json"

            with open(config_path, "r") as file:
                cls._env_config = json.load(file)

        return cls._env_config

    @classmethod
    def get_base_url(cls):
        env = cls.get_config().get("DEFAULT", "env", fallback="qa")
        config = cls.get_env_config(env)
        return config["base_url"]