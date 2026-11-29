"""KAVIN MOBILES AI - FastAPI backend. Run: uvicorn main:app --reload  (docs at /docs)"""
import os
from contextlib import asynccontextmanager
from datetime import datetime, timedelta, timezone
import jwt
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import Column, DateTime, Integer, String, Text, create_engine, func
from sqlalchemy.orm import declarative_base, sessionmaker
from seed import SEED

DB_URL = os.getenv("DATABASE_URL", "sqlite:///./kavin.db").replace("postgres://", "postgresql://", 1)
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "kavin123")   # CHANGE in production
SECRET = os.getenv("SECRET_KEY", "change-this-secret")
engine = create_engine(DB_URL, connect_args={"check_same_thread": False} if DB_URL.startswith("sqlite") else {})
Session = sessionmaker(bind=engine, autoflush=False)
Base = declarative_base()

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    brand = Column(String(40)); model = Column(String(100))
    ram = Column(Integer); storage = Column(Integer)
    mrp = Column(Integer); offer = Column(Integer); stock = Column(Integer, default=0)
    tags = Column(String(20), default=""); offerText = Column(String(200), default="")
    display = Column(String(100), default=""); camera = Column(String(100), default="")
    cpu = Column(String(100), default=""); battery = Column(String(50), default="")
    cam = Column(Integer, default=5); bat = Column(Integer, default=5); perf = Column(Integer, default=5)
    img = Column(Text, default="")

class Enquiry(Base):
    __tablename__ = "enquiries"
    id = Column(Integer, primary_key=True)
    model = Column(String(150)); price = Column(Integer); source = Column(String(40), default="Website")
    time = Column(DateTime, default=datetime.utcnow)

class Sale(Base):
    __tablename__ = "sales"
    id = Column(Integer, primary_key=True)
    product_id = Column(Integer); brand = Column(String(40)); amount = Column(Integer)
    time = Column(DateTime, default=datetime.utcnow)

class ProductIn(BaseModel):
    brand: str; model: str; ram: int; storage: int; mrp: int; offer: int; stock: int = 0
    tags: str = ""; offerText: str = ""; display: str = ""; camera: str = ""; cpu: str = ""
    battery: str = ""; cam: int = 5; bat: int = 5; perf: int = 5; img: str = ""

class EnquiryIn(BaseModel):
    model: str; price: int; source: str = "Website"

class Login(BaseModel):
    password: str

def row(o):  # SQLAlchemy object -> dict
    return {c.name: getattr(o, c.name) for c in o.__table__.columns}

def db():
    s = Session()
    try: yield s
    finally: s.close()

def admin(authorization: str = Header(default="")):
    try: jwt.decode(authorization.replace("Bearer ", ""), SECRET, algorithms=["HS256"])
    except Exception: raise HTTPException(401, "Admin login required")

@asynccontextmanager
async def lifespan(app):
    Base.metadata.create_all(engine)
    with Session() as s:
        if s.query(Product).count() == 0:
            s.add_all(Product(**p) for p in SEED); s.commit()
    yield

app = FastAPI(title="KAVIN MOBILES AI API", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=os.getenv("ALLOWED_ORIGINS", "*").split(","), allow_methods=["*"], allow_headers=["*"])

@app.get("/")
def home(): return {"shop": "KAVIN MOBILES AI", "docs": "/docs"}

@app.post("/api/login")
def login(d: Login):
    if d.password != ADMIN_PASSWORD: raise HTTPException(401, "Wrong password")
    exp = datetime.now(timezone.utc) + timedelta(hours=12)
    return {"token": jwt.encode({"admin": True, "exp": exp}, SECRET, algorithm="HS256")}

@app.get("/api/products")
def products(s=Depends(db)): return [row(p) for p in s.query(Product).order_by(Product.id)]

@app.get("/api/products/{pid}")
def product(pid: int, s=Depends(db)):
    p = s.get(Product, pid)
    if not p: raise HTTPException(404, "Not found")
    return row(p)

@app.post("/api/products", dependencies=[Depends(admin)])
def add(d: ProductIn, s=Depends(db)):
    p = Product(**d.model_dump()); s.add(p); s.commit(); return row(p)

@app.put("/api/products/{pid}", dependencies=[Depends(admin)])
def edit(pid: int, d: ProductIn, s=Depends(db)):
    p = s.get(Product, pid)
    if not p: raise HTTPException(404, "Not found")
    for k, v in d.model_dump().items():
        if k == "img" and not v: continue   # keep old image if none uploaded
        setattr(p, k, v)
    s.commit(); return row(p)

@app.delete("/api/products/{pid}", dependencies=[Depends(admin)])
def delete(pid: int, s=Depends(db)):
    p = s.get(Product, pid)
    if not p: raise HTTPException(404, "Not found")
    s.delete(p); s.commit(); return {"deleted": pid}

@app.post("/api/enquiries")   # public: called when customer taps WhatsApp
def add_enquiry(d: EnquiryIn, s=Depends(db)):
    s.add(Enquiry(**d.model_dump())); s.commit(); return {"ok": True}

@app.get("/api/enquiries", dependencies=[Depends(admin)])
def enquiries(s=Depends(db)):
    return [row(e) for e in s.query(Enquiry).order_by(Enquiry.id.desc()).limit(200)]

@app.post("/api/sales/{pid}", dependencies=[Depends(admin)])
def sell(pid: int, s=Depends(db)):
    p = s.get(Product, pid)
    if not p or p.stock < 1: raise HTTPException(400, "Out of stock")
    p.stock -= 1; s.add(Sale(product_id=pid, brand=p.brand, amount=p.offer)); s.commit(); return row(p)

@app.get("/api/stats", dependencies=[Depends(admin)])
def stats(s=Depends(db)):
    by = s.query(Sale.brand, func.sum(Sale.amount)).group_by(Sale.brand).all()
    return {"products": s.query(Product).count(), "units_in_stock": s.query(func.coalesce(func.sum(Product.stock), 0)).scalar(),
            "low_stock": s.query(Product).filter(Product.stock <= 5).count(), "enquiries": s.query(Enquiry).count(),
            "sold": s.query(Sale).count(), "revenue": s.query(func.coalesce(func.sum(Sale.amount), 0)).scalar(),
            "by_brand": {b: int(a) for b, a in by}}
