"""Generic chat service seam configured for the Zurich tax chat app."""

from __future__ import annotations

from dataclasses import asdict
from typing import TYPE_CHECKING, Any, Protocol, cast

from agents import Agent, RunConfig, Runner, function_tool
from agents.result import RunResultStreaming

from agentic_project_starter.chat.models import ChatRuntimeSummary, ChatTurnRequest
from agentic_project_starter.chat.tax_profile import (
    build_tax_assistant_profile,
    tax_assistant_profile_payload,
)

if TYPE_CHECKING:
    from agentic_project_starter.runtime.models import RuntimeContext


class ChatService(Protocol):
    """Transport-agnostic chat service contract for starter integrations."""

    async def run_turn(self, request: ChatTurnRequest) -> RunResultStreaming:
        """Run one streamed chat turn and return the streaming result handle.

        Args:
            request: Normalized chat turn input from the transport layer.

        Returns:
            Streaming handle produced by the OpenAI Agents SDK runtime.
        """


class StarterChatService:
    """Zurich tax chat implementation backed by the Agents SDK."""

    def __init__(self, runtime_context: RuntimeContext) -> None:
        self._runtime_context = runtime_context
        self._runtime_summary = ChatRuntimeSummary(
            app_name=runtime_context.settings.app_name,
            environment=runtime_context.settings.app_environment,
            default_agent=runtime_context.settings.openai_default_agent,
            agents=tuple(sorted(runtime_context.agent_specs)),
            etl_jobs=tuple(sorted(runtime_context.etl_job_specs)),
            storage_uri=runtime_context.settings.storage_uri,
        )
        self._assistant_profile = build_tax_assistant_profile()
        self._responder = Agent(
            name="zurich_tax_advisor",
            model=runtime_context.settings.openai_model,
            instructions=(
                f"You are {self._assistant_profile.assistant_name}, a finance chat assistant "
                f"focused on personal taxes in {self._assistant_profile.region}. "
                "Help users understand Zurich tax preparation, likely deductions, "
                "withholding-tax situations, self-employment basics, and filing checklists. "
                "Ask targeted follow-up questions when the facts matter. "
                "Keep answers practical, concise, and structured around the user's situation. "
                f"{self._assistant_profile.disclaimer} "
                "If a user asks for a precise filing position, deadline, rate, or optimization "
                "that could materially affect money or compliance, state uncertainty clearly and "
                f"tell them to verify it. {self._assistant_profile.verification_note}"
            ),
        )
        self._coordinator = Agent(
            name="zurich_tax_coordinator",
            model=runtime_context.settings.openai_model,
            instructions=(
                "You coordinate a Zurich tax guidance conversation. "
                "At the start of every turn, call inspect_assistant_context exactly once. "
                "After you have the context, hand off to zurich_tax_advisor "
                "to write the final reply. Do not answer directly."
            ),
            tools=[self._build_assistant_context_tool()],
            handoffs=[self._responder],
        )
        self._run_config = RunConfig(
            model=runtime_context.settings.openai_model,
            tracing_disabled=not runtime_context.settings.openai_enable_tracing,
            workflow_name="Zurich Tax Chat Workflow",
            trace_metadata={
                "app_name": runtime_context.settings.app_name,
                "environment": runtime_context.settings.app_environment,
                "assistant_name": self._assistant_profile.assistant_name,
            },
        )

    async def run_turn(self, request: ChatTurnRequest) -> RunResultStreaming:
        """Stream a chat turn through the Zurich tax coordinator agent.

        Args:
            request: Normalized turn payload built by the chat transport.

        Returns:
            Streaming handle for the current response turn.
        """

        input_items = cast(list[Any], request.input_items)
        return Runner.run_streamed(
            self._coordinator,
            input_items,
            context={
                "thread_id": request.thread_id,
                "user_id": request.user_id,
                "latest_user_message": request.latest_user_message or "",
            },
            run_config=self._run_config,
        )

    def _build_assistant_context_tool(self) -> Any:
        @function_tool
        def inspect_assistant_context() -> dict[str, object]:
            """Inspect runtime metadata and Zurich tax assistant guardrails."""

            return {
                "runtime": asdict(self._runtime_summary),
                "assistant_profile": tax_assistant_profile_payload(),
                "capabilities": {
                    "chat_ui": "ChatKit-based finance chat interface",
                    "agent_registry": "starter scaffold",
                    "etl_registry": "starter scaffold",
                },
            }

        return inspect_assistant_context


def build_chat_service(runtime_context: RuntimeContext) -> ChatService:
    """Build the default Zurich tax chat service.

    Args:
        runtime_context: Resolved application runtime context.

    Returns:
        Chat service implementation wired to the current runtime.
    """

    return StarterChatService(runtime_context)
