from dataclasses import dataclass


@dataclass(frozen=True)
class DashboardMessage:
    id: int
    message: str


class User:
    pass
