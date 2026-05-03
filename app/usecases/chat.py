from app.core import errors
from app.repositories.chat_messages import ChatMessagesRepository
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.openrouter_client import OpenRouterClient


class ChatUseCase:
    def __init__(
        self,
        messages_repo: ChatMessagesRepository,
        openrouter_client: OpenRouterClient,
    ) -> None:
        self._messages_repo = messages_repo
        self._client = openrouter_client

    async def ask(self, user_id: int, payload: ChatRequest) -> ChatResponse:
        messages = []

        # 1. Если есть system-инструкция — добавляем
        if payload.system:
            messages.append({"role": "system", "content": payload.system})

        # 2. Берём историю пользователя
        history = await self._messages_repo.get_last_messages(user_id, payload.max_history)
        for msg in history:
            messages.append({"role": msg.role, "content": msg.content})

        # 3. Добавляем текущий prompt
        messages.append({"role": "user", "content": payload.prompt})

        # 4. Сохраняем prompt в БД
        await self._messages_repo.add_message(user_id=user_id, role="user", content=payload.prompt)

        # 5. Вызываем LLM через OpenRouter
        try:
            answer_text = await self._client.complete(
                messages=messages,
                temperature=payload.temperature,
            )
        except Exception as exc:
            raise errors.ExternalServiceError(str(exc)) from exc

        # 6. Сохраняем ответ и возвращаем его
        await self._messages_repo.add_message(user_id=user_id, role="assistant", content=answer_text)

        return ChatResponse(answer=answer_text)

    async def get_history(self, user_id: int):
        return await self._messages_repo.get_last_messages(user_id=user_id, limit=100)

    async def clear_history(self, user_id: int):
        await self._messages_repo.clear_history(user_id=user_id)