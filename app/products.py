from fastapi import APIRouter

router = APIRouter()

products = [
    {
        "id": 1,
        "name": "Vacuum Packing Machine",
        "category": "Packaging",
        "description": "Commercial vacuum packaging machine"
    },
    {
        "id": 2,
        "name": "Liquid Filling Machine",
        "category": "Filling",
        "description": "Automatic liquid filling machine"
    },
    {
        "id": 3,
        "name": "Paste Filling Machine",
        "category": "Filling",
        "description": "Industrial paste filling machine"
    }
]

@router.get("/products")
def get_products():
    return products