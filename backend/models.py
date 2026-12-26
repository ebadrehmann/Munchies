from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class DashboardMessage(Base):
    __tablename__ = "dashboard_messages"

    id: Mapped[int] = mapped_column(primary_key=True)
    message: Mapped[str] = mapped_column(String(200))
