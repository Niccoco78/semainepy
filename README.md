# DevOps Monitoring API — FastAPI CRUD

API REST de monitoring de serveurs écrite en Python avec **FastAPI**. Elle permet
d'enregistrer des serveurs, de les lister, de les supprimer et de déclencher un
*health check* à la demande. Les serveurs sont stockés **en mémoire**.

## Structure

```
day2-lab/
├── models.py        # Server (dataclass) + ServerIn / ServerOut (Pydantic)
├── config.py        # ConfigLoader : charge des serveurs depuis un JSON
├── health.py        # HealthChecker : check HTTP asynchrone (UP/DEGRADED/DOWN)
├── main.py          # Application FastAPI + endpoints CRUD
├── servers.json     # Exemple de configuration de serveurs
└── requirements.txt
```

## Prérequis

- Python 3.11+

## Installation

```bash
python -m venv .venv
# Windows : .venv\Scripts\activate   |   Linux/macOS : source .venv/bin/activate
pip install -r requirements.txt
```

## Lancer l'API

```bash
uvicorn main:app --reload --port 8000
```

Documentation interactive (Swagger) : http://localhost:8000/docs

## Endpoints

| Méthode | Chemin | Description |
|---|---|---|
| `GET` | `/health` | Vivacité de l'API |
| `POST` | `/servers` | Enregistre un serveur (201) |
| `GET` | `/servers` | Liste les serveurs (filtre `?status=UP`) |
| `GET` | `/servers/{id}` | Un serveur, ou 404 |
| `DELETE` | `/servers/{id}` | Supprime un serveur (204), ou 404 |
| `POST` | `/servers/{id}/check` | Déclenche un health check |

## Configuration des serveurs

`config.py` (`ConfigLoader`) charge une liste de serveurs depuis un fichier JSON
(`servers.json`). Chaque entrée a au minimum `name`, `host` et `port`.
