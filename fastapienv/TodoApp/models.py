from database import Base
from sqlalchemy import Column, Integer, String , Boolean 


class User(Base):
    __tablename__ = 'users'
    id = Column (Integer, primary_key = true, index= True)
    email = Column(String , unique = True)
    username = Column(String , unique = True)
    first_name = Column(String)
    last_name = Column(String)
    hashed_password = Column(String)
    first_name = Column(String)
    first_name = Column(String)

class Todo(Base):
    __tablename__ = 'todo'

    id = Column(Integer, primary_key = True, index = True)
    title = Column (String)
    description = Column(String)
    priority = Column(Integer)
    complete = Column(Boolean, default = False)
