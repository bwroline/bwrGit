
from fastapi import FastAPI, Depends
from sqlConf import session, Session
from bwrModel import Bwroline, User, Pay, CreateUser


b = FastAPI()


async def get_db():
    db = session()
    try:
        yeild(db)
    finally:
        db.close()
        

async def new_usrs(usr: CreateUser, db: Session = Depends(get_db)):
    newUsr = CreateUser(id=usr.id, name=usr.name, date=usr.date)
    db.add(newUsr)
    db.commit()
    db.refresh(newUsr)
    return CreateUser(**usr.dict())


async def get_usrs(usr: User, db: Session = Depends(get_db)):
    currUsr = Users(id=usr.id, name=usr.name, date=usr.date)
    db.add(currUsr)
    db.commit()
    db.refresh(currUsr)
    return Users(**usr.dict())
    

async def BMU(bwr: Bwroline, usr: User, pay: Pay, db: Session = Depends(get_db)):
    interest = Bwroline(id=bwr.id, name=bwr.name, balance=bwr.balance+pay.amount, date=bwr.date)
    db.add(interest)
    db.commit()
    db.refresh(interest)
    return Bwroline(**bwr.dict())

