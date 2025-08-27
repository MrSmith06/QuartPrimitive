from typing import List, Dict, Any
from pydantic import BaseModel


class RequestData(BaseModel):
    api_key: str
    project: str
    function: str
    args: List = []
    kwargs: Dict[str, Any] = {}

