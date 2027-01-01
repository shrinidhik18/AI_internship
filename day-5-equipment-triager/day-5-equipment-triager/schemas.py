
from pydantic import BaseModel, Field
from typing import Literal


class EquipmentComplaint(BaseModel):
    equipment: str = Field(description="Name of the medical equipment")
    
    urgency: Literal["Low", "Medium", "High", "Critical"] = Field(
        description="Urgency level of the complaint"
    )
    
    hospital: str = Field(description="Name of the hospital, or Unknown")
    
    next_action: str = Field(
        description="Recommended action to resolve the complaint"
    )
