#adding our custom validators like email should have @axis.com

from pydantic import BaseModel 
from pydantic import EmailStr , field_validator
from typing import Any

class Patient(BaseModel):
    name : str
    email : EmailStr
    
    @field_validator('email')
    @classmethod
    def email_validator(cls,value:Any)->Any:
        valid_domains = ['hdfc.com' , 'axiscolleges.in']
        domain_name : Any = value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError("domain name not found")
        else:
            return value
        
    @field_validator('name')
    @classmethod
    def capitalname(cls,value):
        return value.upper()
        
        
pat1 = Patient(name = "ashraf" , email="hello@hdfc.com")


print(pat1)
    
    
    