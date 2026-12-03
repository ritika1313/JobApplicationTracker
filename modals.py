
from pydantic import BaseModel, field_validator

# Request Model
class ApplicationRequest(BaseModel):
    company: str
    role: str
    location: str
    package: float
    status: str

    @field_validator("company","role","location")
    @classmethod
    def validate_application(cls,value):
        if not value.strip():
            raise ValueError("Field cannot be empty")
        return value.strip()

    @field_validator("package")
    @classmethod
    def validate_package(cls,value):
        if value <= 0:
            raise ValueError("Package must be positive")
        return value

    @field_validator("status")
    @classmethod
    def validate_status(cls,value):
        allowed = ["Applied","OA","Interview","Rejected","Selected"]

        if value not in allowed:
            raise ValueError("Invalid application status")
        return value

# Single Application Response
class applicationResponse(BaseModel):
    id: int
    company: str
    role: str
    location: str
    package: float
    status: str

# All Application Response
class applicationListResponse(BaseModel):
    total: int
    applications: list[applicationResponse]


# Bulk Application Request
class BulkApplicationRequest(BaseModel):
    applications: list[ApplicationRequest]

    @field_validator("applications")
    @classmethod
    def validate_applications(cls,value):
        if len(value) == 0:
            raise ValueError("At least one application is required")

        if len(value) > 20:
            raise ValueError("Maximum 20 applications allowed")
        return value

# Bulk Application Response
class bulkApplicationResponse(BaseModel):
    status: str = "success"
    added: int
    failed: int
    results: list[applicationResponse]
