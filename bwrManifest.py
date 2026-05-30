
from fastapi import Depends
from fastapi.responses import HTMLResponse
from bwrolineCRUD import get_db, Session, b
from bwrModel import CreateUser, User, Bwroline, Pay
from sqlConf import CreateUsers
from bwrBS import bwr0, bwr1, bwr2, bwr3, bwr4 

@b.post("/", response_class=HTMLResponse)
async def Home():
    print(bwr0)
        

@b.post("/pros/new_users", response_model=list[CreateUser])
async def new_usrs(usr: CreateUser, db: Session = Depends(get_db)):
    db.query(CreateUsers).filter(CreateUsers.id==usr.id).first()

    
@b.get("/pros/users", response_model=list[User])
async def get_usrs(usr: User, db: Session = Depends(get_db)):
    db.query(User).filter(User.email==usr.email).first()
    
   
@b.get("/pros/userDeposit", response_model=list[Bwroline])
async def bmu(bwr: Bwroline, usr: User, pay: Pay, db: Session = Depends(get_db)):
    interest = db.query(Bwroline).filter(Bwroline.id==bwr.id)
    details = Pay