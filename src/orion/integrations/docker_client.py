"""Cliente Docker Engine."""
import httpx, structlog
logger = structlog.get_logger()

class DockerClient:
    async def build(self, path: str, tag: str) -> bool:
        logger.info("docker_build", path=path, tag=tag); return True

    async def compose_up(self, path: str) -> bool:
        logger.info("compose_up", path=path); return True

    async def health_check(self, url: str, timeout: int = 60) -> bool:
        try:
            async with httpx.AsyncClient(timeout=float(timeout)) as c:
                return (await c.get(url)).status_code == 200
        except Exception: return False
