from app.state import AgentState

async def aggregator_node(state: AgentState):
    combined = f"""
DEFINITIONS:
{state.get('definitions')}

EXAMPLES:
{state.get('examples')}
"""
    return {
        "retrieved_docs": combined
    }
