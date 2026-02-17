from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class User(Base):
    __tablename__ = "users"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    phone = Column(String(10), unique=True, nullable=False)
    password = Column(String(100), nullable=False)

    passengers = relationship("Passenger", back_populates="user")


class Cab(Base):
    __tablename__ = "cabs"

    id = Column(Integer, primary_key=True, index=True)
    total_seats = Column(Integer)
    available_seats = Column(Integer)
    max_luggage = Column(Integer)
    is_active = Column(Boolean, default=True)

    passengers = relationship("Passenger", back_populates="cab")


class Passenger(Base):
    __tablename__ = "passengers"

    id = Column(Integer, primary_key=True, index=True)
    pickup_lat = Column(Float)
    pickup_lon = Column(Float)
    drop_lat = Column(Float)
    drop_lon = Column(Float)

    user_id = Column(Integer, ForeignKey("users.id"))
    cab_id = Column(Integer, ForeignKey("cabs.id"))

    user = relationship("User", back_populates="passengers")
    cab = relationship("Cab", back_populates="passengers")
