from pydantic import BaseModel, Field
from typing import List, Annotated, Dict, Literal, Optional

class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default = None, description='Name of the Patient') ]
    city: Annotated[Optional[str], Field(default = None, description='City of the patient')]
    age: Annotated[Optional[int], Field(default=None, gt = 0, lt = 120, description= 'Age of the patient')]
    gender: Annotated[Optional[Literal['male', 'female', 'others']], Field(default=None, description="Gender of the Patient")]
    height: Annotated[Optional[float], Field(default=None, gt=0, description='Height of teh patient')]
    weight: Annotated[Optional[float], Field(default=None, gt=0, description='Weight of the patient')]
    
    