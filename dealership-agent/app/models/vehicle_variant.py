import uuid
from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    String,
    UniqueConstraint,
    func
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class VehicleVariant(Base):
    __tablename__ = "vehicle_variant"

    __table_args__ = (
        UniqueConstraint(
            "vehicle_model_id",
            "variant_name",
            name="uq_vehicle_variant_model_name"
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    vehicle_model_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("vehicle_model.id"),
        nullable=False,
        index=True
    )

    variant_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    fuel_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    transmission: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    seating_capacity: Mapped[int] = mapped_column(
        nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )