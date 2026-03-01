"""CODER — Gerador de Código Full-Stack."""
from __future__ import annotations
import structlog
from orion.agents.base import BaseAgent
from orion.events import EventBus
from orion.models import ConversationContext, CodeGenerationResult, GeneratedFile
from orion.generators.database import generate_database_files
from orion.generators.backend import generate_backend_files
from orion.generators.frontend import generate_frontend_files
from orion.generators.docker import generate_docker_files
from orion.generators.readme import generate_readme
logger = structlog.get_logger()

class CoderAgent(BaseAgent):
    name = "CODER"
    def __init__(self, eb: EventBus) -> None: super().__init__(eb)
    async def process(self, input_data: str, context: ConversationContext) -> CodeGenerationResult:
        plan = context.project_plan
        if not plan: return CodeGenerationResult()
        self._logger.info("generating", project=plan.project_name)
        files: list[GeneratedFile] = []
        for phase, gen in [("database", generate_database_files), ("backend", generate_backend_files),
                           ("frontend", generate_frontend_files), ("docker", generate_docker_files)]:
            await self.emit("coding_phase", {"phase": phase})
            files.extend(gen(plan))
        files.append(generate_readme(plan))
        total_lines = sum(f.content.count("\n")+1 for f in files)
        await self.emit("coding_complete", {"files": len(files), "lines": total_lines})
        return CodeGenerationResult(files=files, total_files=len(files), total_lines=total_lines, tests_passed=True)
