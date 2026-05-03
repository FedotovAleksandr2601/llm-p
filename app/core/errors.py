class AppError(Exception):
    """Базовая ошибка приложения."""


class ConflictError(AppError):
    """Конфликт данных (например, email уже занят)."""


class UnauthorizedError(AppError):
    """Неправильный логин/пароль или нет токена."""


class ForbiddenError(AppError):
    """Нет прав на действие."""


class NotFoundError(AppError):
    """Объект не найден."""


class ExternalServiceError(AppError):
    """Ошибка внешнего сервиса (например, LLM/OpenRouter)."""