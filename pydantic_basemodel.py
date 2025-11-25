from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal

class Patient(BaseModel):
    id: Annotated[str, Field(..., description='ID of the patient', examples=['P001'])]
    name: Annotated[str, Field(..., description= 'Name of the patient')]
    age: Annotated[int, Field(..., gt=0,lt=120, description='Age of the Patient')]
    city: Annotated[str, Field(..., description='City of the Patient')]
    gender: Annotated[Literal['male', 'female', 'others'], Field(..., description='Gender of the patient (M/F)')]
    height: Annotated[float, Field(gt=0, description='Height of the patient in meters')]
    weight: Annotated[float, Field(gt=0 , description='Weight of the patient in kgs')]
    
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2), 2)
        return bmi

    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 30:
            return 'Normal'
        else:
            return 'Obese'
        