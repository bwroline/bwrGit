
# from bmu.bmu import b, shd, ghl, egb, btg
import datetime
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.dialects.sqlite import *

bwrDbURL = "sqlite:///./bdb.db"
bsql = create_engine(bwrDbURL, connect_args={"check_same_thread": False})
session = sessionmaker(autocommit=False, autoflush=False, bind=bsql)
Base = declarative_base()


class CreateUsers(Base):
    __tablename__ = "CreateUsers"
    id = Column("newUsrId", Integer(), primary_key=True, nullable=False)
    email = Column("userEmail", String(), nullable=False, unique=True)
    password = Column("password", String(), nullable=False)
    password_again = Column("password again", String(), nullable=False)
    # click = Column("clickedItem", String, Foreign Key("Bwroline.name"))
    date = Column("date", String())
    
    
class Users(Base):
    __tablename__ = "Users"
    id = Column("userId", Integer(), primary_key=True, nullable=False)
    email = Column("userEmail", String(), nullable=False, unique=True)
    # click = Column("clickedItem", String, Foreign Key("Bwroline.name"))
    date = Column("date", String())
    
    
class Bwroline(Base):
    __tablename__ = "Bwroline"
    id = Column("bwrId", Integer(), primary_key=True, nullable=True)
    name = Column("name", String(), nullable=False)
    date = Column("date", String())
    
    
class Pay(Base):
    __tablename__ = "Pay"
    id = Column("transId", Integer, primary_key=True, nullable=False)
    date = Column("date", String())
    payer = Column("payer", String(), nullable=False)
    amount = Column("amount", String(), nullable=False)
    recipient = Column("recipient", String(), nullable=False)
    desc = Column("DESC", String())
    
    
class BwrolineUsers(Base):
    __tablename__ = "BwrolineUsers"
    id = Column("idInfo", String(), primary_key=True)
    usr = Column("bwrUsrId", String(), ForeignKey("Users.userEmail"))
    bwrPge = Column("bwrPge", String(), ForeignKey("Bwroline.bwrId"))
    transaction_details = Column("transaction_details", Integer(), ForeignKey("Pay.transId"), primary_key=True)
    
Base.metadata.create_all(bind=bsql)
    
