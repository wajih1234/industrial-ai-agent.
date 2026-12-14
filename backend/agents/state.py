from langgraph.graph import MessagesState


class AgentState(MessagesState):
    dataset_id: str