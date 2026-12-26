
from sqlalchemy import Column, Integer, Float, String, DateTime
from sqlalchemy.sql import func

from api.database import Base


class TransactionRecord(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    fraud_probability = Column(Float, nullable=False)

    prediction = Column(String, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
