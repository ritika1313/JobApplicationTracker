
from fastapi import FastAPI
from data import applications_db
from exception import(
    ApplicationNotFoundError,
    application_not_found_handler,
    InvalidApplicationError,
    invalid_application_handler,
    DuplicateApplicationError,
    duplicate_application_handler
)
from modals import ApplicationRequest, applicationResponse, applicationListResponse, BulkApplicationRequest,bulkApplicationResponse

app = FastAPI(
    title="My Job Application Tracker",
    description="This will tell me everything about the applied job tracker"
)

@app.get("/")
def root():
    return {"message": "This is my Job Application Tracker"}

# Get All Application
@app.get("/applications", response_model = applicationListResponse)
def get_application():
    return{
        "total": len(applications_db),
        "applications": applications_db
    }

# Get application by id
@app.get("/applications/{id}",response_model=applicationResponse)
def get_application(id: int):
    for application in applications_db:
        if application["id"] == id:
            return application
    raise ApplicationNotFoundError(id)

# Get the filtered applcation by status
@app.get("/applications/status/{status}")
def get_applications_by_status(status: str):
    result = [
        application for application in applications_db
        if application["status"].lower() == status.lower()
    ]

    return {
        "total": len(result),
        "applications": result
    }

# Add new Applications
@app.post("/applications",response_model=applicationResponse)
def add_application(application: ApplicationRequest):
    new_application = application.model_dump()

    new_id = max(
        (item["id"] for item in applications_db),
        default=0
    ) + 1

    new_application["id"] = new_id
    applications_db.append(new_application)

    return new_application

# update application
@app.put("/applications/{id}",response_model=applicationResponse)
def update_application(id:int,application: ApplicationRequest):
    for index,item in enumerate(applications_db):
        if item["id"] == id:
            updated_application = application.model_dump()
            updated_application["id"] = id

            applications_db[index] = updated_application
            return updated_application
    raise ApplicationNotFoundError(id)

#Bulk add applications 
@app.post("/applications/bulk",response_model=bulkApplicationResponse)
def add_bulk_applications(data: BulkApplicationRequest):
    results = []

    for application in data.applications:
        new_application = application.model_dump()

        new_id = max((item["id"] for item in applications_db),default=0)+1

        new_application["id"] = new_id
        applications_db.append(new_application)
        results.append(new_application)

    return {
        "status": "success",
        "added": len(results),
        "failed": 0,
        "results": results
    }

# Delete application
@app.delete("/applications/{id}")
def delete_applications(id: int):
    for application in applications_db:
        if application["id"] == id:
            applications_db.remove(application)
            return {"message": "Application deleted successully"}
    raise ApplicationNotFoundError(id)
