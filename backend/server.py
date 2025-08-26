from fastapi import FastAPI, APIRouter, HTTPException, Depends
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid
from datetime import datetime, timezone
from enum import Enum

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Enums
class UserType(str, Enum):
    CLIENT = "client"
    EMPLOYEE = "employee"

class OrderStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class ServiceCategory(str, Enum):
    ALTERATIONS = "alterations"
    CUSTOM_TAILORING = "custom_tailoring"
    REPAIRS = "repairs"
    EMBROIDERY = "embroidery"
    FORMAL_WEAR = "formal_wear"

# Models
class User(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: str
    phone: str
    user_type: UserType
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class UserCreate(BaseModel):
    name: str
    email: str
    phone: str
    user_type: UserType

class Service(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: str
    category: ServiceCategory
    base_price: float
    duration_days: int
    image_url: str
    is_active: bool = True

class ServiceCreate(BaseModel):
    name: str
    description: str
    category: ServiceCategory
    base_price: float
    duration_days: int
    image_url: str

class Order(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_id: str
    client_name: str
    services: List[str]  # service IDs
    service_names: List[str]
    total_amount: float
    status: OrderStatus = OrderStatus.PENDING
    notes: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    delivery_date: Optional[datetime] = None

class OrderCreate(BaseModel):
    client_name: str
    client_phone: str
    services: List[str]  # service IDs
    notes: Optional[str] = None
    delivery_date: Optional[datetime] = None

class GalleryItem(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    description: str
    image_url: str
    category: ServiceCategory
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class GalleryItemCreate(BaseModel):
    title: str
    description: str
    image_url: str
    category: ServiceCategory

class Material(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: str
    stock_quantity: int
    price_per_unit: float
    unit: str  # meters, yards, pieces, etc.
    supplier: Optional[str] = None

class MaterialCreate(BaseModel):
    name: str
    description: str
    stock_quantity: int
    price_per_unit: float
    unit: str
    supplier: Optional[str] = None

# Helper functions
def prepare_for_mongo(data):
    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, datetime):
                data[key] = value.isoformat()
    return data

def parse_from_mongo(item):
    if isinstance(item, dict):
        for key, value in item.items():
            if isinstance(value, str) and 'T' in value and key.endswith(('_at', '_date')):
                try:
                    item[key] = datetime.fromisoformat(value.replace('Z', '+00:00'))
                except:
                    pass
    return item

# Routes

@api_router.get("/")
async def root():
    return {"message": "Bienvenido a la App de Costura"}

# Services Routes
@api_router.post("/services", response_model=Service)
async def create_service(service: ServiceCreate):
    service_dict = service.dict()
    service_obj = Service(**service_dict)
    service_data = prepare_for_mongo(service_obj.dict())
    await db.services.insert_one(service_data)
    return service_obj

@api_router.get("/services", response_model=List[Service])
async def get_services(category: Optional[ServiceCategory] = None):
    query = {"is_active": True}
    if category:
        query["category"] = category
    services = await db.services.find(query).to_list(length=None)
    return [Service(**parse_from_mongo(service)) for service in services]

@api_router.get("/services/{service_id}", response_model=Service)
async def get_service(service_id: str):
    service = await db.services.find_one({"id": service_id})
    if not service:
        raise HTTPException(status_code=404, detail="Servicio no encontrado")
    return Service(**parse_from_mongo(service))

# Orders Routes
@api_router.post("/orders", response_model=Order)
async def create_order(order: OrderCreate):
    # Get services to calculate total
    services = await db.services.find({"id": {"$in": order.services}}).to_list(length=None)
    if not services:
        raise HTTPException(status_code=404, detail="Servicios no encontrados")
    
    total_amount = sum(service["base_price"] for service in services)
    service_names = [service["name"] for service in services]
    
    # Generate client ID (simple approach)
    client_id = str(uuid.uuid4())
    
    order_dict = order.dict()
    order_obj = Order(
        **order_dict,
        client_id=client_id,
        service_names=service_names,
        total_amount=total_amount
    )
    
    order_data = prepare_for_mongo(order_obj.dict())
    await db.orders.insert_one(order_data)
    return order_obj

@api_router.get("/orders", response_model=List[Order])
async def get_orders(status: Optional[OrderStatus] = None):
    query = {}
    if status:
        query["status"] = status
    orders = await db.orders.find(query).sort("created_at", -1).to_list(length=None)
    return [Order(**parse_from_mongo(order)) for order in orders]

@api_router.get("/orders/{order_id}", response_model=Order)
async def get_order(order_id: str):
    order = await db.orders.find_one({"id": order_id})
    if not order:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return Order(**parse_from_mongo(order))

@api_router.put("/orders/{order_id}/status")
async def update_order_status(order_id: str, status: OrderStatus):
    result = await db.orders.update_one(
        {"id": order_id},
        {"$set": {"status": status}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return {"message": "Estado actualizado correctamente"}

# Gallery Routes
@api_router.post("/gallery", response_model=GalleryItem)
async def create_gallery_item(item: GalleryItemCreate):
    item_dict = item.dict()
    gallery_obj = GalleryItem(**item_dict)
    item_data = prepare_for_mongo(gallery_obj.dict())
    await db.gallery.insert_one(item_data)
    return gallery_obj

@api_router.get("/gallery", response_model=List[GalleryItem])
async def get_gallery_items(category: Optional[ServiceCategory] = None):
    query = {}
    if category:
        query["category"] = category
    items = await db.gallery.find(query).sort("created_at", -1).to_list(length=None)
    return [GalleryItem(**parse_from_mongo(item)) for item in items]

# Materials Routes
@api_router.post("/materials", response_model=Material)
async def create_material(material: MaterialCreate):
    material_dict = material.dict()
    material_obj = Material(**material_dict)
    await db.materials.insert_one(material_obj.dict())
    return material_obj

@api_router.get("/materials", response_model=List[Material])
async def get_materials():
    materials = await db.materials.find().to_list(length=None)
    return [Material(**material) for material in materials]

@api_router.put("/materials/{material_id}/stock")
async def update_material_stock(material_id: str, new_stock: int):
    result = await db.materials.update_one(
        {"id": material_id},
        {"$set": {"stock_quantity": new_stock}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Material no encontrado")
    return {"message": "Stock actualizado correctamente"}

# Dashboard stats
@api_router.get("/dashboard/stats")
async def get_dashboard_stats():
    total_orders = await db.orders.count_documents({})
    pending_orders = await db.orders.count_documents({"status": "pending"})
    completed_orders = await db.orders.count_documents({"status": "completed"})
    total_services = await db.services.count_documents({"is_active": True})
    
    return {
        "total_orders": total_orders,
        "pending_orders": pending_orders,
        "completed_orders": completed_orders,
        "total_services": total_services
    }

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()