import json
from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from patient_update import PatientUpdate
from pydantic_basemodel import Patient

        
app = FastAPI()

def load_data():
    with open('./patients.json', 'r') as f:
        data = json.load(f)
    return data

def save_data(data):
    with open('./patients.json', 'w') as f:
        json.dump(data,f)
    
    
#----------------------------Retrieve of CRUD--------------------------------------------
@app.get('/')
def hello():
    return {'message': "Patient Management System API"}

@app.get('/about')
def about():
    return {'about': 'A Fully functional API to manage your patient records'}


@app.get('/view')
def view():
    data = load_data()
    return data

@app.get('/view/{patient_id}')
def view_patient(patient_id : str = Path(..., description='ID of the Patient', example='P001')):
    
    data = load_data()
    if patient_id in data:    
        return data[patient_id]
    raise HTTPException(status_code=404, detail = 'Patient Not Found')

@app.get('/sort')
def sort_patient(sort_by: str = Query(..., detail = 'Sort on the basis of height, weight, or bmi'),
                 order : str = Query('asc', description='sort in ascending or descending order')
                 ):
    valid_fields = ['height','weight', 'bmi']
    if sort_by not in valid_fields :
        raise HTTPException(status_code= 400, detail=f'Not a valid sorting field select from {valid_fields}')
    
    ord = ['asc', 'desc']
    if order not in ord:
        raise HTTPException(status_code= 400, detail = f'Not a valid order choose from {ord}')
    data = load_data()
    if order == 'asc':
        sorted_data = sorted(data.values(), key= lambda data: data.get(sort_by, 0))
    else:
        sorted_data = sorted(data.values(), key = lambda data : data.get(sort_by, 0), reverse=True)
            
    return sorted_data
            
    
# -----------------Create of CRUD-------------------------------------------------------

@app.post('/create')
def create_patient(patient: Patient):
    data = load_data()
    
    if patient.id in data:
        raise HTTPException(400, detail='Patient ID alr in the database')
    
    data[patient.id] = patient.model_dump(exclude= ['id'])
    
    save_data(data)
    return JSONResponse(status_code=201, content={'message': 'Patient Created Successfully'})


#---------------------------------Update of CRUD--------------------------------------------------

@app.patch('/edit/{patient_id}')
def update_patient(patient_id:str, patient_update: PatientUpdate):
    data = load_data()
    
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient does not exist')
    
    updated_patient_info = patient_update.model_dump(exclude_unset=True)
    
    existing_patient_info = data[patient_id]
    
    for key,value in updated_patient_info.items():
        existing_patient_info[key] = value
    
    existing_patient_info['id'] = patient_id
    updated_patient_pydantic = Patient(**existing_patient_info)
    
    updated_patient = updated_patient_pydantic.model_dump(exclude=['id'])
    
    data[patient_id] = updated_patient
    
    save_data(data)
    
    return JSONResponse(status_code=200, content= {'message': 'patient_updated'})


@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):
    data = load_data()
    
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient does not exist')
    del data[patient_id] 
    save_data(data)
    return JSONResponse(status_code=200, content={'message':f'Patient with PatientID - {patient_id} deleted'})