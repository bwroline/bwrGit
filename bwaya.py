
# shdLnkClk = session.exec(select(User, Bwroline, Pay).where(User.click=="shamudoents.com"))
        # ghlLnkClk = session.exec(select(User, Bwroline, Pay).where(User.click=="greathusseinlegalpractitioners.com"))
        # egbLnkClk = session.exec(select(User, Bwroline, Pay).where(User.click=="ecwagoodnewsbwr.com"))
        # btgLnkClk = session.exec(select(User, Bwroline, Pay).where(User.click=="btgees.com"))
        
        # bwrS = session.exec(bwrLnkClk, shdLnkClk, ghlLnkClk, egbLnkClk, btgLnkClk)
        
import requests
from typing import Optional
from datetime import datetime
from decimal import Decimal
from fastapi import FastAPI, HTTPException, Depends
from sqlmodel import SQLModel, Session, create_engine, select, Field, Relationship
from bs4 import BeautifulSoup
from index_php import html_doc


# LINK MODEL FOR BWROLINE EMPLOYEES 
class Pay(SQLModel, table=True):
    deposit_id : int | None = Field(default=None, primary_key=True)
    usr_id : int | None = Field(default=None, foreign_key="User.id", primary_key=True)
    recipient_id : int | None = Field(default=None, foreign_key="Bwroline.id", primary_key=True)
    # clkdLnk : str = Field(default=None, foreign_key="Bwroline.lnk_id")
    dateTime : datetime
    amount : Decimal = Field(default=None, foreign_key="BwrolineCreate.price", primary_key=True)
    
    bwr : "Bwroline" = Relationship(back_populates="bwrPaid")
    usr : "User" = Relationship(back_populates="usrsPay")
    

class BwrolineBase(SQLModel):
    email : str = Field(default=None, index=True)
    phone : str = Field(default=None, index=True)
    password : str | None = Field(default=None)
    password_again : str | None = Field(default=None)
    name : str | list | None = Field(default=None)
    date : datetime | None
    interest : Decimal | None = Field(default=None, max_digits=6, decimal_places=2)
    balance : Decimal | None = Field(default=None, max_digits=6, decimal_places=2)
    is_active: bool | None = False


class UserBase(SQLModel):
    email : str = Field(default=None, index=True)
    phone : str = Field(default=None, index=True)
    password : str | None = Field(default=None)
    password_again : str | None = Field(default=None)
    name : str | list = Field(default=None)
    date : datetime | None
    balance : Decimal | None = Field(default=None, max_digits=6, decimal_places=2)
    is_active: bool | None = False
    
class BwrolineCreate(BwrolineBase):
    pass
    
    
class UserCreate(UserBase):
    password_again : str = Field(default=None)


# LINK MODEL FOR USERS AND BWROLINE FILES PROCESS 
class User(UserBase):
    id : int = Field(default=None, primary_key=True)
    click : str | None = Field(default=None, foreign_key="Bwroline.lnk_id")
    
    usrsPay : list[Pay] = Relationship(back_populates="usr")
    # bwrClk : list["Bwroline"] | None = Relationship(back_populates="usrsClck")
    
    
# LINK MODEL FOR BWROLINE PROCESSES 
class Bwroline(BwrolineBase):
    id : int = Field(default=None, primary_key=True)
    lnk_id : str | None = Field(default=None)
    
    bwrPaid : list[Pay] = Relationship(back_populates="bwr")
    # usrsClck : list[User] = Relationship(back_populates="bwrClk", link_model=Pay)


sqlUrl = "bmu.db"
compUrl = f"sqlite:///./{sqlUrl}"
conn_args = {"check_same_thread": False}
engine = create_engine(compUrl, connect_args=conn_args, echo=True)

def createBwrDB():
    SQLModel.metadata.create_all(engine)
    
    
def get_session():
    with Session(engine) as session:
        yield session
    
b = FastAPI()



@b.post("/pros/users/", response_model=list[UserCreate])
def createUser(*, session: Session=Depends(get_session), use: UserCreate):
    dic = User(email="bwayakni@gmail.com", phone="02912", password="", name="Isaac")
    dic0 = User(email="bwroline@gmail.com", phone="02996", password="", name="DIC") # clkdLnk="bwroline.com"
    dic1 = User(email="shamudoents@gmail.com", phone="02674", password="", name="Anyebeson") # clkdLnk="shamudoents.com"
    dic2 = User(email="greathusseinlegalpractitioners@gmail.com", phone="02914", password="", name="De-Law") # clkdLnk="greathusseinlegalpractitioners.com"
    dic4 = User(email="ecwagoodnews.egb@gmail.com", phone="09149", password="", name="RevRefs") # clkdLnk="ecwagoodnews.egb.com"
    dic5 = User(email="fideliaclint@gmail.com", phone="02706", password="", name="Fidowsi") # clkdLnk="btgees.com", interest=455.65, balance=0.46
    '''pay_lnk = Pay(bwr=bwr0, usr=dic)
    pay_lnk1 = Pay(bwr=bwr, usr=dic)
    pay_lnk2 = Pay(bwr1, usr=dic1)'''
    session.add(dic)
    session.add(dic1)
    session.add(dic2)
    session.add(dic3)
    session.add(dic4)
    session.add(dic5)
    session.comit()
    session.refresh(dic)
    session.refresh(dic1)
    session.refresh(dic2)
    session.refresh(dic3)
    session.refresh(dic4)
    session.refresh(dic5)
    

@b.get("/pros/users/{usr_id}", response_model=list[User])
def currentUsers(*, session: Session=Depends(get_session), usr_id: int):
    currUsr = session.get(User, usr_id).all()
    if not currUsr:
        raise HTTPException(status_code=404, detail="User(s) not found")
    return currUsr


@b.post("/pros/bwroline/", response_model=list[BwrolineCreate])
def createBwroline(*, session: Session=Depends(get_session), payId: int, bwrLnk: str):
    # bwrLnkClk = Bwroline.model_validate(bwr0)
    bwr0 = Bwroline(lnk_id="bwroline.com", email="bwroline@gmail.com", phone="81207444800", password="080Bwari", name="bwaya media unit", balance=bwr.balance, interest=455.556, date=datetime.now(), is_active=True)
    bwr1 = Bwroline(lnk_id="shamudoents.com", email="shamudoents@gmail.com", phone="",  name="shamudoents", balance=bwr.balance, interest=455.556, date=datetime.now(), is_active=True)
    bwr2 = Bwroline(lnk_id="greathusseinlegalpractitioners.com", email="", phone="", name="greathusseinlegalpractitioners.com", balance=bwr.balance, interest=455.556, date=datetime.now(), is_active=True)
    bwr3 = Bwroline(lnk_id="ecwagoodnewsbwr.com.co", email="", phone="", name= "ecwagoodnewsbwr.com.com", balance=bwr.balance, interest=455.556, date=datetime.now(), is_active=True)
    bwr4 = Bwroline(email="btgees.com", phone="", name= "btgees.com", balance=bwr.balance, interest=455.556, date=datetime.now(), is_active=True)
    while True:
        try:
            sp = BeautifulSoup(html_doc, "lxml")
            bmu = sp.find_all(class_="bmu")
            
            bwrLnkClk = session.exec(select(User, Bwroline, Pay).where(User.click==bwrLnk, Bwroline.lnk_id==bwrLnk, Pay.depositor_id==payId))
            if bmu is not None:
                for a_page in bmu:
                    bmu0 = a_page.find('a', id='bwr')
                    bmu1 = a_page.find("a", id='shd')
                    bmu2 = a_page.find("a", id='ghl')
                    bmu3 = a_page.find("a", id='egb')
                    bmu4 = a_page.find("a", id='btg')
                for usrClck, deposit in bwrLnkClk.usrsPay:
                    if (usrClck.usr.click==bmu0, deposit.deposit_id==payId):
                        bwr0.balance+bwr0.interest
                        User.name
                        User.phone
                        User.balance-bwr0.interest
                    elif (usrClck.usr.click==bmu1, deposit.deposit_id==payId):
                        bwr1.balance+bwr1.interest
                        User.name
                        User.phone
                        User.balance-bwr1.interest
                    elif (usrClck.usr.click==bmu2,  deposit.deposit_id==payId):
                        bwr2.balance+bwr2.interest
                        User.name
                        User.phone
                        User.balance-bwr2.interest
                    elif (usrClck.usr.click==bmu3, deposit.deposit_id==payId):
                        bwr3.balance+bwr3.interest
                        User.name
                        User.phone
                        User.balance-bwr3.interest
                    elif (usrClck.usr.click==bmu4, deposit.deposit_id==payId):
                        bwr4.balance+bwr4.interest
                        User.name
                        User.phone
                        User.balance-bwr4.interest
                    else:
                        pass
                    pass
                bwroline.append([bmu0, bmu1, bmu2, bmu3, bmu4, bwr0, bwr1, bwr3, bwr4])
        except HTTPException.response as e:
            print(e)
        finally:
            pass 
                    
        print(aWeb)
        print('bwroline:')
        session.add(bwr0)
        session.add(bwr1)
        session.add(bwr2)
        session.add(bwr3)
        session.add(bwr4)
        session.commit()
        session.refresh(bwr0)
        session.refresh(bwr1)
        session.refresh(bwr2)
        session.refresh(bwr3)
        session.refresh(bwr4)
    
    
@b.patch("/pros/bwroline/{bwrId}/", response_model=BwrolineCreate)
def UpdateBwroline(*, session: Session=Depends(get_session), bwrId: int, bwr: Bwroline):
    bwrdb = session.get(Bwroline, bwrId).one()
    if not bwrdb:
        raise HTTPException(status_code=404, detail="Not found")
    newBwrDb = bwr.model_dump(exclude_unset=True)
    bwrdb.sqlmodel_update(newBwrDb)
    session.add(bwrdb)
    session.commit()
    session.refresh(bwrdb)
    
    

@b.get("/pros/Bwroline/{bwrId}", response_model=Bwroline)
def getBwroline(*, session: Session=Depends(get_session), bwrId: int):  # offset: int=100, limit: int=Query(default=100, le=100)):
    getBwrById = session.get(Bwroline, bwrId).one()
    if not getBwrById:
        raise HTTPException(status_code=404, detail="Bwroline not found")
    return getBwrById


@b.post("/pros/transactions/deposits/")
def newDeposit(*, session: Session=Depends(get_session), depId: int, bwrLnk: str, user_id: int):
    bwr0_dep = Pay(bwr=bwr0, usr=user)
    bwr1_dep = Pay(bwr=bwr1, usr=user)
    bwr2_dep = Pay(bwr=bwr2, usr=user)
    bwr3_dep = Pay(bwr=bwr3, usr=user)
    bwr4_dep = Pay(bwr=bwr4, usr=user)
    session.add(bwr0_dep)
    session.add(bwr1_dep)
    session.add(bwr2_dep)
    session.add(bwr3_dep)
    session.add(bwr4_dep)
    session.commit()
    
    bwr_deposit = session.exec(select(Bwroline, User).where(Bwroline.lnk_id==bwrLnk, User.id==userId)).all()
    for bwr_receipt in bwr_deposit.bwr:
        print("details:", receipt.bwrPaid, "is_active:", receipt.is_active)
   
    
def updateDeposit(*, session: Session=Depends(get_session), depId: int, bwrLnk):
    '''bwr0_query = session.exec(select(Bwroline, User, Pay).where(bwroline.id==depId, bwroline.lnk_id=="bwroline.com", User.id==depId, Pay.id==depId))
    bwr1_query = session.exec(select(Bwroline, User, Pay).where(bwroline.id==depId, bwroline.lnk_id=="shamudoents.com", User.id==depId, Pay.id==depId))
    bwr2_query = session.exec(select(Bwroline, User, Pay).where(bwroline.id==depId, bwroline.lnk_id=="greathusseinlegalpractitioners.com", User.id==depId, Pay.id==depId))
    bwr3_query = session.exec(select(Bwroline, User, Pay).where(bwroline.id==depId, bwroline.lnk_id=="ecwagoodnewsbwr.com", User.id==depId, Pay.id==depId))
    bwr4_query = session.exec(select(Bwroline, User, Pay).where(bwroline.id==depId, bwroline.lnk_id=="btgees.com", User.id==depId, Pay.id==depId))'''
    
    bwr_query = session.exec(select(Bwroline, User, Pay).where(bwroline.id==depId, bwroline.lnk_id==bwrLnk, User.id==depId, Pay.id==depId))
    
    for recipients in bwr_query.bwrPaid:
        if recipients.bwr.lnk_id=="bwroline.com" and recipients.bwr.phone=="8120744800":
            depositorId = recipients.depositor_id
            recipientId = recipients.recipient_id
            recipients.balance += recipients.interest
            bwr0_dep = ("account pay details:", recipients.bwr, "is active:", recipients.is_active)
            
        elif recipients.bwr.lnk_id=="shamudoents.com" and recipients.bwr.phone=="":
            depositorId = recipients.depositor_id
            recipientId = recipients.recipient_id
            recipients.balance += recipients.interest
            bwr1_dep = ("account pay details:", receipts.bwr, "is active:", recipients.is_active)
            
        elif recipients.bwr.lnk_id=="greathusseinlegalpractitioners.com" and recipients.bwr.phone=="":
            depositorId = recipients.depositor_id
            recipientId = recipients.recipient_id
            recipients.balance += recipients.interest
            bwr2_dep = ("account pay details:", receipts.bwr, "is active:", recipients.is_active)
            
        elif recipients.bwr.lnk_id=="ecwagoodnewsbwr.com" and recipients.bwr.phone=="":
            depositorId = recipients.depositor_id
            recipientId = recipients.recipient_id
            recipients.balance += recipients.interest
            bwr3_dep = ("account pay details:", receipts.bwr, "is active:", recipients.is_active)
            
        elif recipients.bwr.lnk_id=="btgees.com" and recipients.bwr.phone=="":
            depositorId = recipients.depositor_id
            recipientId = recipients.recipient_id
            recipients.balance += recipients.interest
            bwr4_dep = ("pay details:", receipts.bwr, "is active:", recipients.is_active)
            
        else:
            pass
        pass
    session.add(bwr_query)
    session.commit()


def bwrHome():
    newDeposit()
    updateDeposit()
    currentUsers()
    createBwrDB()
    createBwroline()
    getBwroline()
    updateBwroline()
    
if __name__ == "__bwrHome__":
    bwrHome()
    