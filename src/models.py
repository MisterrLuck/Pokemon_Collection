from sqlalchemy import Column, Integer, String
from flask_login import UserMixin
from database import Base

class User(Base, UserMixin):
    # NOTE: IDK what `__tablename__` is
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String(30), unique=True, nullable=False)

    def __init__(self, name=None):
        self.name = name

    def __repr__(self):
        return f"<User {self.name!r}>"

class Expansion(Base):
    __tablename__ = "expansions"
    id = Column(Integer, primary_key=True)
    user = Column(String(30))

    name = Column(String(100), unique=True, nullable=False)
    slug = Column(String(100), unique=True, nullable=False)
    logo_url = Column(String(200))

    def __init(self, user=None, name=None, slug=None, logo_url=None):
        self.user = user
        self.name = name
        self.slug = slug
        self.logo_url = logo_url

    def __repr__(self):
        return f"<Expansion {self.name!r} (self.slug)>"

class Card(Base):
    __tablename__ = "cards"
    id = Column(Integer, primary_key=True)
    user = Column(String(30))

    name = Column(String(100))
    slug = Column(String(100))
    expansion_slug = Column(String(100))
    image_url = Column(String(200))

    count = Column(Integer)

    def __init__(self, user=None, name=None, slug=None, expansion_slug=None, image_url=None, count=1):
        self.user = user
        self.name = name
        self.slug = slug
        self.expansion_slug = expansion_slug
        self.image_url = image_url
        self.count = count

    def __repr__(self):
        return f"<Card {self.name!r} ({self.slug})>"


