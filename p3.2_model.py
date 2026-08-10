from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from P3_database3 import Base
class playersType(Base):
    __tableName__ = "teams"
    id = Column(Integer, primary_key=True,index=True,autoincrement=True)
    name = Column(String(50),unique=True, nullable=False)

    players = relationship("Player",back_populates="teams")