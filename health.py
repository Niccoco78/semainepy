"""Vérification de santé des serveurs en HTTP (asynchrone)."""

import asyncio
import logging
import time

import httpx

from models import Server

logger = logging.getLogger(__name__)


class HealthChecker:
    """Vérifie l'état de santé de serveurs via HTTP."""

    def __init__(self, timeout: float = 5.0, degraded_threshold_ms: float = 500.0):
        self.timeout = timeout
        self.degraded_threshold_ms = degraded_threshold_ms

    async def check(self, server: Server) -> Server:
        """Teste l'endpoint /health d'un serveur, met à jour son statut et le renvoie.

        Règles :
          UP       — HTTP 200 et temps de réponse <= seuil
          DEGRADED — HTTP 200 mais lent, OU réponse non-200
          DOWN     — erreur de connexion ou timeout
        """
        url = f"{server.base_url()}/health"
        start = time.time()
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                resp = await client.get(url)
            elapsed_ms = (time.time() - start) * 1000
            if resp.status_code == 200 and elapsed_ms <= self.degraded_threshold_ms:
                server.status = "UP"
            else:
                # 200 mais lent, ou toute réponse non-200
                server.status = "DEGRADED"
            logger.info("%-20s %s  (%.0f ms)", server.name, server.status, elapsed_ms)
        except httpx.HTTPError as exc:
            # Toute erreur de transport (connexion, timeout, protocole...) -> DOWN.
            server.status = "DOWN"
            logger.warning("%-20s DOWN — %s", server.name, exc)
        return server

    async def check_all(self, servers: list[Server]) -> list[Server]:
        """Vérifie tous les serveurs en parallèle (asyncio.gather)."""
        return await asyncio.gather(*(self.check(s) for s in servers))
