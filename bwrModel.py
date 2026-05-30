class Bwroline(SQLModel, table=True):
    id: int | None = Field(default=None)
    u_id: int | str = Field(default=None, primary_key=True)
    balance: float | None = Field(default=None)
    website: str | None = Field(default=None)
    phone: str = Field(index=True) 
    to: str = Field(default=None)
    acct_number: str = Field(index=True)
    size: int = Field(default=None)
    click: int = Field(default=None)
    tags: str | dict = Field(default=None)
    is_active: Field(default=True)
    target_url: list | str | dict = Field(default=None)
    name: str = Field(default=None)



from pydantic import BaseModel


class CreateUser(BaseModel):
    id: int
    email: str
    password: str
    password_again: str
    click: str
    date: str
    
    class Config:
        from_attributes = True
    

class User(BaseModel):
    id: int
    email: str
    click: str
    date: str
    
    class Config:
        from_attributes = True
    
class Bwroline(BaseModel):
    id: int
    name: str
    balance: float
    date: str
    
class Pay(BaseModel):
    id: int
    date: str
    payer: str
    amount: float
    recipient: str
    desc: str
    
    class Config:
        from_attributes = True
    
    