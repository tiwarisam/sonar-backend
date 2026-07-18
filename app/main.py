from fastapi import FastAPI
from app.products import router as product_router
from app.routes.inquiry import router as inquiry_router
from app.routes.contact import router as contact_router

app = FastAPI()

app.include_router(product_router)
app.include_router(inquiry_router)
app.include_router(contact_router)
from fastapi.middleware.cors import CORSMiddleware

origins = [
    "http://localhost:5173",
    "https://sonar-frontend-olive.vercel.app/",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)