from orchestrator.registry import AgentRegistry

class Executor:
    def __init__(self, registry: AgentRegistry):
        self.registry = registry

    async def execute_task(self, agent_name: str, input_data: dict) -> dict:
        agent = self.registry.get_agent(agent_name)
        if not agent:
            raise ValueError(f"Agent {agent_name} not found in registry.")
        
        # We assume every agent implements an async `process` method
        return await agent.process(input_data)
