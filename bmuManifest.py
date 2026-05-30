
from bs4 import BeautifulSoup
from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import Field, Session, SQLModel, create_engine, select


class Bwroline(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    u_id: int = Field(default=None)
    balance: float | None = Field(default=None)
    website: str | None = Field(default=None)
    phone: str | None = Field(default=None)
    click: str | None = Field(default=None, index=True)

class User(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    email: str = Field(default=None)
    phone: str | None = Field(default=None)
    click: str | None = Field(default=None)
    date: str = Field(default=None)
    
    # class Config:
        # from_attributes = True
        
        
class Pay(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    date: str = Field(default=None)
    payer: str = Field(default=None, foreign_key="user.phone")
    amount: float = Field(default=None)
    recipient: str = Field(default=None, foreign_key="bwroline.phone")
    desc: str = Field(default=None)
    
    # class Config:
        # from_attributes = True

app = FastAPI()  
bdb = {}


sqlite_file_name = "bd.db"
sqlite_url = f"sqlite:///./{sqlite_file_name}"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args, echo=True)


# @asynccontextmanager
# async def lifespan(app: FastAPI):
 #   bdb["Bwroline home loading"] = home
 #   yeild
#    bdb.clear()


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


@app.post("/bwroline/")
def createBwroline():
    b0 = Bwroline(id="", u_id=1, website="bwroline.com", phone="+2348120744800", to="", acct_number="0025531657", size=None, click="bwroline", tags={"server/server", "server/shamudoents.com", "server/ghlp.com", "server/greathusseinlegalpractitioners.com", "server/egb.com", "server/ecwagoodnewsbwr.com.com", "server/btgees.com"}, is_active=True, target_url=[{"url": "https://bwroline.com/bpics/b.jpg", "name": "bwroline"},], name="")
    b1 = Bwroline(id="", u_id=2, website="shamudoents.com", phone="", acct_number="", size=None, click="shamudoents", tags={"server", "shamudoents.com"}, is_active=True, target_url={"url": "https://server/bpics/b.jpg", "name": "shamudoents.com"}, name="shamudoents")
    b2 = Bwroline(id="", u_id=3, website="great_hussein_legal_practitioners", phone="", acct_number="", size=None, click="greathusseinlegalpractitioners", tags={"server", "ghlp.com"}, is_active=True, name="", url_target={"url": "https://server/bpics/b.jpg", "name": ["ghlp.com", "greathusseinlegalpractitioners.com"]},)
    b3 = Bwroline(id="", u_id=4, website="ecwa_goodnews_bwari", phone="", acct_number="", size=None, click="ecwagoodnewsbwr", tags={"server", "egb.com"}, is_active=True, url_target={"url": "https://server/bpics/b.jpg", "name": "ecwagoodnewsbwr.com.com"}, name="egb")
    b4 = Bwroline(id="", u_id=5, website="btgees.com", phone="", acct_number="", size=None, click="btgees", tags={"server", "btgees.com"}, is_active=True, url_target={"url": "https://server/bpics/b.jpg", "name": "btgees.com"}, name="")
    with Session(engine) as session:
        session.add(b0)
        session.add(b1)
        session.add(b2)
        session.add(b3)
        session.add(b4)
        session.commit()
        session.refresh(b0)
        session.refresh(b1)
        session.refresh(b2)
        session.refresh(b3)
        session.refresh(b4)
        print()
    print()


# @app.on_event("startup")
# def on_startup():
#    create_db_and_tables()
   


def create_bwr():
    with Session(engine) as session:
        db_bwr = Bwroline.model_validate(bwr)
        bdb["bwroline"]=len(db_bwr)+1
        bdb.append(bdb)
        session.add(bdb)
        session.commit()
        session.refresh(bdb)
        return bdb


@app.get("/bwroline/", response_model=list[Bwroline])
def read_bwrs():
    with Session(engine) as session:
        bwrs = select(Bwroline).where(Bwroline.click=="bwr" or "shd" or "ghl" or "egb" or "btg")
        return bwrs


@app.get("/bwroline")
def read_bwr():
    with Session(engine) as session:
        bwr = session.get(Bwroline).one()
        if not bwr:
            raise HTTPException(status_code=404, detail="Website not found")
        return bwr


@app.patch("/bwroline")
def update_bwr():
    with Session(engine) as session:
        bwr_db = session.get(Bwroline).one()
        if not bwr_db:
            raise HTTPException(status_code=404, detail="Website not found")
        bwr_data = bwr.model_dump(exclude_unset=True)
        bwr_db.sqlmodel_update(bwr_data)
        session.add(bdb["bwrUpdate"][bwr_db])
        session.commit()
        session.refresh(bwr_db)
        return bwr_db


@app.delete("/bwroline")
def delete_bwr():
    with Session(engine) as Session:
        bwr = session.get(Bwroline).one()
        if not bwr:
            raise HTTPException(status_code=404, detail="Website not found")
        session.delete(bwr)
        session.commit()
        return {"ok": True}
    
    
@app.get("/pros/userDeposit/")
async def bmu(transId: int, bwr: Bwroline, usr: User, pay: Pay):
    with Session(engine) as session:
        bmu = bwr.dict()
        payDetail = pay.dict()
        interest = session.exec(Bwroline, Pay).filter(Bwroline.id==Pay.id)
        bdb["bdb_trns_details"] = interest
        return()
    

with open('index-php.html', mode='r') as bmuLnk:
    sp = BeautifulSoup(bmuLnk, 'lxml')
    bwr_lnk = sp.find_all("a", attrs={"name": 'bwr'})
    shd_lnk = sp.find_all("a", attrs={"name": 'shd'})
    ghl_lnk = sp.find_all("a", attrs={"name": 'ghl'})
    egb_lnk = sp.find_all("a", attrs={"name": 'egb'})
    btg_lnk = sp.find_all("a", attrs={"name": 'btg'})
    with Session(engine) as session:
        bwrLnkClk = select(Bwroline). where(Bwroline.click=="bwr")
        bwrS = session.exec(bwrLnkClk)
        for aWeb in bwrS:
            print(aWeb)
            
            
def bmuManifest():
   create_db_and_tables()
   createBwroline()
   read_bwrs()
   create_bwrs()
   bmu()
   delete_bwr()
   update_bwr()
   
            
if __name__ == "__bmuManifest__":
    bmuManifest()
    

    