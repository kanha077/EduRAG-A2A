from orchestrator.registry import AgentRegistry
from orchestrator.workflow import Workflow

class Orchestrator:
    def __init__(self):
        self.registry = AgentRegistry()
        self.workflow = Workflow(self.registry)

    def register_agents(self, agents_dict: dict):
        for name, agent in agents_dict.items():
            self.registry.register(name, agent)

    async def process_query(self, query):
        return await self.workflow.run_pipeline(query)

orchestrator_instance = Orchestrator()
