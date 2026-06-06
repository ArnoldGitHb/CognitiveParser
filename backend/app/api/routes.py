from fastapi import APIRouter
from app.parsers.rule_parser import parse_rule

# ✅ THIS MUST EXIST
router = APIRouter()


@router.post("/parse-rule")
async def parse(data: dict):
    text = data.get("text")
    return parse_rule(text)