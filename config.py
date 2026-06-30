"""Chargement de la configuration des serveurs depuis un fichier JSON."""

import json
import logging
import pathlib

from models import Server

logger = logging.getLogger(__name__)


class ConfigError(ValueError):
    """Levée quand le chargement de la configuration échoue."""

    pass


class ConfigLoader:
    """Charge une liste de serveurs depuis un fichier JSON."""

    def __init__(self, path: str):
        self.path = pathlib.Path(path)

    def load(self) -> list[Server]:
        """Lit le fichier JSON et renvoie des objets Server.

        Raises:
            ConfigError: si le fichier est absent ou contient du JSON invalide.
        """
        logger.info("Chargement de la config depuis %s", self.path)
        try:
            raw = json.loads(self.path.read_text())
        except FileNotFoundError as exc:
            raise ConfigError(f"Fichier introuvable : {self.path}") from exc
        except json.JSONDecodeError as exc:
            raise ConfigError(f"JSON invalide : {exc}") from exc

        servers = [
            Server(id=i, name=entry["name"], host=entry["host"], port=entry["port"])
            for i, entry in enumerate(raw, start=1)
        ]
        logger.info("%d serveurs chargés", len(servers))
        return servers
