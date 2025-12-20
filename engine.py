import json
from threading import Lock
import os
import tempfile

class InMemoryDB:
    def __init__(self,path: str):
        self.path = path
        self.data = {}
        self.lock = Lock()
        self.load()

    def load(self):
        with open(self.path,'r') as f:
            self.data = json.load(f)
    
    def save(self):
        with tempfile.NamedTemporaryFile('w',delete=False) as tmp:
            json.dump(self.data,tmp,indent=2)
            temp_name = tmp.name
        os.replace(temp_name,self.path)
    
    def get_all(self,table: str):
        return self.data.get(table,[])
    
    def get_by_id(self,table: str,id: int):
        for row in self.get_all(table):
            if row.get('id') == id:
                return row
        return None
    def write_data(self,table: str,payload: dict):
        with self.lock:
            rows = self.data.setdefault(table,[])
            max_id = max([row.get('id',0) for row in rows],default=0)
            payload['id'] = max_id + 1
            rows.append(payload)
            self.save()
            return payload
    
    def update_data(self,table: str,id: int,payload: dict):
        with self.lock:
            rows = self.data.get(table,[])
            for row in rows:
                if row.get('id') == id:
                    row.update(payload)
                    row['id'] = id
                    self.save()
                    return row
            return None
    
    def delete_data(self,table:str, id: int):
        with self.lock:
            rows = self.data.get(table,[])
            for i,row in enumerate(rows):
                if row.get('id') == id:
                    rows.pop(i)
                    self.save()
                    return True
            return False
    def reload(self):
        with self.lock:
            with open(self.path,'r') as f:
                self.data = json.load(f)