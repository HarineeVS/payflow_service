"""Masking helpers for personal and financial data."""


def mask_account(number: str) -> str:
    return "X" * max(len(number) - 4, 0) + number[-4:]


def mask_mobile(number: str) -> str:
    return "X" * max(len(number) - 2, 0) + number[-2:]
