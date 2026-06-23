import json
import asyncio
import uuid
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from agents.root_agent import create_root_agent

class Orchestrator:
    def __init__(self):
        self.agent = create_root_agent()
        self.session_service = InMemorySessionService()
        self.runner = Runner(
            agent=self.agent,
            app_name="market_intelligence",
            session_service=self.session_service
        )

    async def run_query(self, query: str) -> dict:
        try:
            session_id = str(uuid.uuid4())
            user_id = "default_user"
            
            # The correct, proven async method that worked successfully
            session = await self.session_service.create_session(
                app_name="market_intelligence",
                user_id=user_id,
                session_id=session_id
            )

            content = types.Content(role="user", parts=[types.Part.from_text(text=query)])
            final_text = ""
            
            async for event in self.runner.run_async(
                user_id=user_id,
                session_id=session.id,
                new_message=content
            ):
                if hasattr(event, 'is_final_response') and event.is_final_response():
                    # The crash-proof text extractor to prevent NoneType errors
                    if getattr(event, 'text', None):
                        final_text = event.text
                    elif getattr(event, 'content', None) and getattr(event.content, 'parts', None):
                        final_text = event.content.parts[0].text
                    else:
                        final_text = str(getattr(event, 'data', event))

            cleaned_text = final_text.strip()
            if cleaned_text.startswith("```json"):
                cleaned_text = cleaned_text[7:]
            if cleaned_text.startswith("```"):
                cleaned_text = cleaned_text[3:]
            if cleaned_text.endswith("```"):
                cleaned_text = cleaned_text[:-3]

            return json.loads(cleaned_text)
        except Exception as e:
            return {"error": f"Orchestrator Execution Error: {str(e)}"}

    def run_query_sync(self, query: str) -> dict:
        return asyncio.run(self.run_query(query))