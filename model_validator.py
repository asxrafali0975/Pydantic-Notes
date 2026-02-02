#adding our custom validators like email should have @axis.com

from pydantic import BaseModel 
from pydantic import EmailStr , field_validator , model_validator
from typing import Any

class Patient(BaseModel):
    name : str
    email : EmailStr
    age:int
    
    
    @model_validator(mode='after')
   
    def change_model(cls, model):
        if model.age < 18:
            raise ValueError("age would be greator than 18 and smallee than 30")
        valid_domains = ['hdfc.com' , 'axiscolleges.in']
        domain_name : Any = model.email.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError("domain name not found")
        model.name = model.name.upper()
        return model
    
    
    
        
        
pat1 = Patient(name = "ashraf" , email="hello@hdfc.com" , age =89)


print(pat1)
    
    
    