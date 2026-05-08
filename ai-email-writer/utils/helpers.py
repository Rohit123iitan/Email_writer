"""Utility helper functions."""


def truncate_text(text: str, max_length: int = 100) -> str:
    """Truncate text to specified length."""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def validate_task(task: str) -> bool:
    """Validate if the task/topic is valid."""
    if not task or len(task.strip()) == 0:
        return False
    if len(task) < 3:
        return False
    return True


def format_response(text: str) -> str:
    """Format response text for display."""
    return text.strip()


def count_tokens_estimate(text: str) -> int:
    """Rough estimate of token count (1 token ≈ 4 characters)."""
    return len(text) // 4


def extract_queries(response: str) -> list:
    """Extract search queries from model response."""
    queries = []
    for line in response.split('\n'):
        line = line.strip()
        if line and not line.startswith('#'):
            queries.append(line)
    return queries
