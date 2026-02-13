from fastapi import FastAPI

from app.database import Base, engine
from app.routes import employee_routes, department_routes
from app.middleware.logger import log_requests

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.middleware("http")(log_requests)

app.include_router(employee_routes.router)
app.include_router(department_routes.router)
