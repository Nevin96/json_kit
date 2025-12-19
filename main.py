from fastapi import FastAPI,HTTPException,Request
from engine import InMemoryDB
from threading import Lock
from helper import apply_filters,apply_pagination,apply_sorting


app = FastAPI(title='JNOK - JSON API tool kit')
db = InMemoryDB('db.json')

@app.get("/{resource}")
def get_all(resource: str,request: Request):
    data = db.get_all(resource)
    if data is None:
        raise HTTPException(status_code=404,detail='resource not found!')
    data = apply_filters(data,request.query_params)
    data = apply_sorting(data,request.query_params)
    data = apply_pagination(data,request.query_params)
    return data

@app.get("/{resource}/{id}")
def get_by_id(resource : str,id : int):
    item = db.get_by_id(resource,id)
    if not item:
        raise HTTPException(status_code=404,detail='No Data!')
    return item


@app.post("/{resource}")
async def create(resource: str,payload: dict ):
    item = db.write_data(resource,payload)
    if not isinstance(payload,dict):
        raise HTTPException(status_code=404,detail='Not a json body')
    return item

@app.put("/{resource}/{id}")
async def update(resource: str,id: int,payload: dict):
    item = db.update_data(resource,id,payload)
    if not item:
        raise HTTPException(404,'item not found')
    return item

@app.delete('/{resource}/{id}')
def delete(resource: str,id: int):
    success = db.delete_data(resource,id)
    if not success:
        raise HTTPException(404,'item not found')
    return {'deleted': True}