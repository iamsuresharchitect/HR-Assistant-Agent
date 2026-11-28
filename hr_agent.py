"""Week 5 Day 1 - AutoGen HR Assistant Agent (Anthropic Claude edition)."""

import asyncio
import os

from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_core.models import ModelInfo
from autogen_ext.models.anthropic import AnthropicChatCompletionClient

# Load ANTHROPIC_API_KEY (and optional ANTHROPIC_MODEL) from the .env file
# sitting next to this script, regardless of where you run it from.
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

MODEL_NAME = os.environ.get("ANTHROPIC_MODEL", "claude-haiku-5-5")

# Task text states exactly what "5 lines" means: a title line + 5 numbered lines.
TASK = (
    "Write a job description for a Junior Python Developer. "
    "Reply with the job title on the first line, then exactly 5 numbered lines "
    "(1 to 5), one sentence each, covering responsibilities and requirements. "
    "No other text."
)


async def main() -> None:
    # API key comes from .env / environment, never hard-coded.
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise SystemExit("ANTHROPIC_API_KEY not found. Add it to the .env file and run again.")

    model_client = AnthropicChatCompletionClient(
        model=MODEL_NAME,
        api_key=api_key,
        # Explicit model_info so AutoGen does not reject newer model names
        # it does not have in its built-in registry.
        model_info=ModelInfo(
            vision=True,
            function_calling=True,
            json_output=True,
            family="unknown",
            structured_output=True,
        ),
    )

    # Compatibility shim: AutoGen always sends `temperature`, but some newer
    # anthropic SDK / model combinations reject that argument. Drop it and let
    # the API use its default.
    _original_create = model_client._client.messages.create

    async def _create_without_temperature(*args, **kwargs):
        kwargs.pop("temperature", None)
        return await _original_create(*args, **kwargs)

    model_client._client.messages.create = _create_without_temperature

    agent = AssistantAgent(
        name="hr_assistant",
        model_client=model_client,
        system_message="You are an HR assistant.",
    )

    try:
        await Console(agent.run_stream(task=TASK))
    finally:
        # An unclosed client leaves the script hanging.
        await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())
