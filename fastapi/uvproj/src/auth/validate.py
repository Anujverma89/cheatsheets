from fastapi import APIRouter 
import logging


router = APIRouter(prefix= "/auth")

@router.get("/validate")
def validate():
    return "This is validated"