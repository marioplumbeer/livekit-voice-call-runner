from livekit.agents import Agent, ChatMessage
from livekit.agents.beta.tools import send_dtmf_events

from livekit_voice_call_runner.logger import CallLogger


class CallAgent(Agent):
    def __init__(self, instructions: str, logger: CallLogger):
        super().__init__(instructions=instructions, tools=[send_dtmf_events])
        self._logger = logger

    async def on_chat_message_added(self, chat_message: ChatMessage) -> None: ...
