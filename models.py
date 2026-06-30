"""Modèles de données de l'API de monitoring.

- Server : dataclass interne (objet métier gardé en mémoire).
- ServerIn / ServerOut : schémas Pydantic pour valider les requêtes
  et formater les réponses.
"""

from dataclasses import dataclass, field

from pydantic import BaseModel, Field


@dataclass
class Server:
    """Représentation interne d'un serveur surveillé."""

    id: int
    name: str
    host: str
    port: int
    status: str = "unknown"
    tags: list[str] = field(default_factory=list)  # défaut mutable -> field()

    def base_url(self) -> str:
        """URL de base pour joindre le serveur."""
        return f"http://{self.host}:{self.port}"


class ServerIn(BaseModel):
    """Schéma d'entrée pour enregistrer un serveur (corps de la requête)."""

    name: str
    host: str
    port: int = Field(default=8080, ge=1, le=65535)  # validé automatiquement
    tags: list[str] = []


class ServerOut(BaseModel):
    """Schéma renvoyé au client de l'API."""

    id: int
    name: str
    host: str
    port: int
    status: str
    tags: list[str] = []

    model_config = {"from_attributes": True}  # autorise la lecture depuis un Server
