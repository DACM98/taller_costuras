#!/usr/bin/env python3
"""
Script to populate the database with initial data for the sewing company app
"""

import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / 'backend/.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Sample data
services_data = [
    {
        "id": "service-1",
        "name": "Ajustes de Pantalones",
        "description": "Ajuste profesional de largo, ancho y cintura de pantalones. Incluye dobladillo y ajuste de tiro.",
        "category": "alterations",
        "base_price": 25.0,
        "duration_days": 2,
        "image_url": "https://images.unsplash.com/photo-1536867520774-5b4f2628a69b?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDN8MHwxfHNlYXJjaHwxfHxzZXdpbmd8ZW58MHx8fHwxNzU2MjMzNzA4fDA&ixlib=rb-4.1.0&q=85",
        "is_active": True
    },
    {
        "id": "service-2",
        "name": "Traje a Medida",
        "description": "Confección completa de traje masculino personalizado. Incluye chaqueta, pantalón y chaleco opcional.",
        "category": "custom_tailoring",
        "base_price": 450.0,
        "duration_days": 14,
        "image_url": "https://images.unsplash.com/photo-1598915850252-fb07ad1e6768?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1NzZ8MHwxfHNlYXJjaHwxfHx0YWlsb3Jpbmd8ZW58MHx8fHwxNzU2MjMzNzE1fDA&ixlib=rb-4.1.0&q=85",
        "is_active": True
    },
    {
        "id": "service-3",
        "name": "Reparación de Cremalleras",
        "description": "Cambio y reparación de cremalleras en prendas de vestir, chaquetas, bolsos y accesorios.",
        "category": "repairs",
        "base_price": 15.0,
        "duration_days": 1,
        "image_url": "https://images.unsplash.com/photo-1560796952-f1c9b838544c?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDN8MHwxfHNlYXJjaHw0fHxzZXdpbmd8ZW58MHx8fHwxNzU2MjMzNzA4fDA&ixlib=rb-4.1.0&q=85",
        "is_active": True
    },
    {
        "id": "service-4",
        "name": "Bordado Personalizado",
        "description": "Bordado artesanal de logos, nombres y diseños personalizados en prendas y textiles.",
        "category": "embroidery",
        "base_price": 35.0,
        "duration_days": 5,
        "image_url": "https://images.unsplash.com/photo-1578353022142-09264fd64295?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDN8MHwxfHNlYXJjaHwyfHxzZXdpbmd8ZW58MHx8fHwxNzU2MjMzNzA4fDA&ixlib=rb-4.1.0&q=85",
        "is_active": True
    },
    {
        "id": "service-5",
        "name": "Vestido de Novia",
        "description": "Diseño y confección de vestido de novia único. Incluye pruebas y ajustes finales.",
        "category": "formal_wear",
        "base_price": 800.0,
        "duration_days": 30,
        "image_url": "https://images.unsplash.com/photo-1633655442356-ab2dbc69c772?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1NzZ8MHwxfHNlYXJjaHwyfHx0YWlsb3Jpbmd8ZW58MHx8fHwxNzU2MjMzNzE1fDA&ixlib=rb-4.1.0&q=85",
        "is_active": True
    },
    {
        "id": "service-6",
        "name": "Ajustes de Vestidos",
        "description": "Ajuste profesional de vestidos de fiesta, cóctel y ocasiones especiales.",
        "category": "alterations",
        "base_price": 40.0,
        "duration_days": 3,
        "image_url": "https://images.unsplash.com/photo-1591944489410-16ec1074a18e?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1NzZ8MHwxfHNlYXJjaHwzfHx0YWlsb3Jpbmd8ZW58MHx8fHwxNzU2MjMzNzE1fDA&ixlib=rb-4.1.0&q=85",
        "is_active": True
    }
]

gallery_data = [
    {
        "id": "gallery-1",
        "title": "Traje Clásico Azul Marino",
        "description": "Traje de tres piezas confeccionado en lana italiana. Trabajo artesanal con detalles únicos.",
        "image_url": "https://images.unsplash.com/photo-1598915850252-fb07ad1e6768?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1NzZ8MHwxfHNlYXJjaHwxfHx0YWlsb3Jpbmd8ZW58MHx8fHwxNzU2MjMzNzE1fDA&ixlib=rb-4.1.0&q=85",
        "category": "custom_tailoring",
        "created_at": "2024-08-15T10:00:00Z"
    },
    {
        "id": "gallery-2",
        "title": "Bordado Tradicional",
        "description": "Bordado artesanal con hilos dorados sobre seda natural. Técnica tradicional española.",
        "image_url": "https://images.unsplash.com/photo-1578353022142-09264fd64295?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDN8MHwxfHNlYXJjaHwyfHxzZXdpbmd8ZW58MHx8fHwxNzU2MjMzNzA4fDA&ixlib=rb-4.1.0&q=85",
        "category": "embroidery",
        "created_at": "2024-08-14T15:30:00Z"
    },
    {
        "id": "gallery-3",
        "title": "Vestido de Gala Elegante",
        "description": "Vestido de noche en satén negro con aplicaciones de pedrería. Diseño exclusivo.",
        "image_url": "https://images.unsplash.com/photo-1633655442356-ab2dbc69c772?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1NzZ8MHwxfHNlYXJjaHwyfHx0YWlsb3Jpbmd8ZW58MHx8fHwxNzU2MjMzNzE1fDA&ixlib=rb-4.1.0&q=85",
        "category": "formal_wear",
        "created_at": "2024-08-13T09:15:00Z"
    },
    {
        "id": "gallery-4",
        "title": "Chaqueta de Cuero Artesanal",
        "description": "Chaqueta de cuero genuino trabajada a mano. Forro interior en seda.",
        "image_url": "https://images.unsplash.com/photo-1584184924103-e310d9dc82fc?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1NzZ8MHwxfHNlYXJjaHw0fHx0YWlsb3Jpbmd8ZW58MHx8fHwxNzU2MjMzNzE1fDA&ixlib=rb-4.1.0&q=85",
        "category": "custom_tailoring",
        "created_at": "2024-08-12T14:45:00Z"
    },
    {
        "id": "gallery-5",
        "title": "Ajustes Precisos",
        "description": "Antes y después de ajustes profesionales en traje de novio. Perfección en cada detalle.",
        "image_url": "https://images.unsplash.com/photo-1591944489410-16ec1074a18e?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1NzZ8MHwxfHNlYXJjaHwzfHx0YWlsb3Jpbmd8ZW58MHx8fHwxNzU2MjMzNzE1fDA&ixlib=rb-4.1.0&q=85",
        "category": "alterations",
        "created_at": "2024-08-11T11:20:00Z"
    },
    {
        "id": "gallery-6",
        "title": "Telas Exclusivas",
        "description": "Selección de telas premium para proyectos especiales. Calidad y elegancia garantizada.",
        "image_url": "https://images.unsplash.com/photo-1594734415578-00fc9540929b?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Njl8MHwxfHNlYXJjaHwyfHxmYWJyaWN8ZW58MHx8fHwxNzU2MjMzNzIwfDA&ixlib=rb-4.1.0&q=85",
        "category": "custom_tailoring",
        "created_at": "2024-08-10T16:00:00Z"
    }
]

materials_data = [
    {
        "id": "material-1",
        "name": "Lana Italiana Premium",
        "description": "Lana 100% virgen italiana, ideal para trajes de alta gama y abrigos elegantes.",
        "stock_quantity": 25,
        "price_per_unit": 85.00,
        "unit": "metro",
        "supplier": "Textiles Milano"
    },
    {
        "id": "material-2",
        "name": "Seda Natural China",
        "description": "Seda pura china de primera calidad, perfecta para forros y prendas delicadas.",
        "stock_quantity": 15,
        "price_per_unit": 120.00,
        "unit": "metro",
        "supplier": "Asia Textiles"
    },
    {
        "id": "material-3",
        "name": "Algodón Egipcio",
        "description": "Algodón de fibra larga egipcio, suave al tacto y duradero. Ideal para camisería.",
        "stock_quantity": 40,
        "price_per_unit": 35.00,
        "unit": "metro",
        "supplier": "Cotton World"
    },
    {
        "id": "material-4",
        "name": "Hilos Bordado Oro",
        "description": "Hilos metálicos dorados para bordados de lujo y aplicaciones especiales.",
        "stock_quantity": 8,
        "price_per_unit": 25.00,
        "unit": "carrete",
        "supplier": "Madeira Threads"
    },
    {
        "id": "material-5",
        "name": "Cremalleras YKK",
        "description": "Cremalleras de alta calidad YKK en diferentes tamaños y colores.",
        "stock_quantity": 50,
        "price_per_unit": 3.50,
        "unit": "pieza",
        "supplier": "YKK España"
    },
    {
        "id": "material-6",
        "name": "Botones Nácar",
        "description": "Botones de nácar natural en diferentes tamaños para prendas elegantes.",
        "stock_quantity": 200,
        "price_per_unit": 2.80,
        "unit": "pieza",
        "supplier": "Botones Artesanales"
    }
]

sample_orders_data = [
    {
        "id": "order-1",
        "client_id": "client-1",
        "client_name": "María García",
        "services": ["service-2"],
        "service_names": ["Traje a Medida"],
        "total_amount": 450.0,
        "status": "in_progress",
        "notes": "Traje para boda, preferencia en color azul marino, talla 42",
        "created_at": "2024-08-20T14:30:00Z",
        "delivery_date": "2024-09-05T00:00:00Z"
    },
    {
        "id": "order-2",
        "client_id": "client-2",
        "client_name": "Carlos Rodríguez",
        "services": ["service-1", "service-3"],
        "service_names": ["Ajustes de Pantalones", "Reparación de Cremalleras"],
        "total_amount": 40.0,
        "status": "pending",
        "notes": "Arreglar dos pantalones de vestir y cambiar cremallera de chaqueta",
        "created_at": "2024-08-21T10:15:00Z",
        "delivery_date": "2024-08-25T00:00:00Z"
    },
    {
        "id": "order-3",
        "client_id": "client-3",
        "client_name": "Ana Martínez",
        "services": ["service-5"],
        "service_names": ["Vestido de Novia"],
        "total_amount": 800.0,
        "status": "completed",
        "notes": "Vestido estilo princesa, talla 36, con encaje y pedrería",
        "created_at": "2024-07-15T09:00:00Z",
        "delivery_date": "2024-08-15T00:00:00Z"
    }
]

async def populate_database():
    """Populate the database with sample data"""
    
    try:
        print("🗄️ Conectando a la base de datos...")
        
        # Clear existing data
        print("🧹 Limpiando datos existentes...")
        await db.services.delete_many({})
        await db.gallery.delete_many({})
        await db.materials.delete_many({})
        await db.orders.delete_many({})
        
        # Insert services
        print("✂️ Insertando servicios...")
        await db.services.insert_many(services_data)
        print(f"   ✅ {len(services_data)} servicios insertados")
        
        # Insert gallery items
        print("🖼️ Insertando galería...")
        await db.gallery.insert_many(gallery_data)
        print(f"   ✅ {len(gallery_data)} elementos de galería insertados")
        
        # Insert materials
        print("🧵 Insertando materiales...")
        await db.materials.insert_many(materials_data)
        print(f"   ✅ {len(materials_data)} materiales insertados")
        
        # Insert sample orders
        print("📋 Insertando pedidos de muestra...")
        await db.orders.insert_many(sample_orders_data)
        print(f"   ✅ {len(sample_orders_data)} pedidos insertados")
        
        print("\n🎉 ¡Base de datos poblada exitosamente!")
        print("   La app ya tiene datos de demostración listos")
        
    except Exception as e:
        print(f"❌ Error poblando la base de datos: {e}")
    
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(populate_database())