import asyncio
from typing import Optional

from livekit import rtc
from livekit.agents import Agent, ChatMessage, function_tool

from livekit_voice_call_runner.logger import CallLogger

_DTMF_CODES = {**{str(n): n for n in range(10)}, "*": 10, "#": 11}


class CallAgent(Agent):
    def __init__(self, instructions: str, logger: CallLogger):
        super().__init__(instructions=instructions)
        self._logger = logger
        self._room: Optional[rtc.Room] = None

    def set_room(self, room: rtc.Room) -> None:
        self._room = room

    async def on_chat_message_added(self, chat_message: ChatMessage) -> None: ...

    @function_tool
    async def send_dtmf(self, digits: str) -> str:
        """Press keys on the phone keypad (DTMF tones), e.g. to choose an option in an
        automated phone menu (IVR) or to enter a number such as a CPF. Use this instead of
        speaking digits when the menu says "digite" / "press". Valid characters: 0-9, * and #.

        Args:
            digits: The keys to press, in order, e.g. "4" or "12345#".
        """
        if self._room is None:
            return "Error: call room not available."
        invalid = [d for d in digits if d not in _DTMF_CODES]
        if invalid:
            return f"Error: invalid DTMF characters {invalid}. Use 0-9, * and #."
        for digit in digits:
            await self._room.local_participant.publish_dtmf(code=_DTMF_CODES[digit], digit=digit)
            await asyncio.sleep(0.3)
        self._logger.info("Sent DTMF.", extra={"digits": digits})
        return f"Pressed {digits}."
