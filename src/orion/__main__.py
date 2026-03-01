"""Entry point: python -m orion."""
import uvicorn
from orion.settings import get_settings
def main() -> None:
    s = get_settings()
    uvicorn.run("orion.api.app:create_app", factory=True, host=s.host, port=s.port, reload=s.debug)
if __name__ == "__main__":
    main()
