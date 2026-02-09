from fastapi import APIRouter

router = APIRouter(tags=['suma de numeros'])

@router.get("/add")
def add_numbers(a,b):
    c=int(a)+int(b)
    return c