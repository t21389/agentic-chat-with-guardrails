from dataclasses import dataclass


@dataclass(frozen=True)
class Principal:
    tenant: str
    subject: str
    groups: tuple[str, ...]
    admin: bool


def principal() -> Principal:
    """Return the fixed identity used by the single-workspace demo."""
    return Principal(
        tenant="demo",
        subject="demo-user",
        groups=("workspace",),
        admin=True,
    )