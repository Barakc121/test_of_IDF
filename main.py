from fastapi import FastAPI, HTTPException, Request, UploadFile, File, Response
from pydantic import BaseModel,Field
import sqlite3
from datetime import datetime
import uvicorn
import csv
from operator import itemgetter


app=FastAPI()

soldiers=[]


@app.post('/')
def import_csv(csv_conect:UploadFile):
    csv_data = csv_conect.file.read().decode("utf-8").splitlines()
    reader = csv.DictReader(csv_data)
    for row in reader:
        row['מרחק מהבסיס'] = int(row['מרחק מהבסיס'])
        soldiers.append(row)
    print(soldiers)
    soldiers.sort(key = lambda x: x['מרחק מהבסיס'])
    return soldiers
    
@app.post('/seperate')
def seperate():
    return seperate_to_room()

class Soldier:
    def __init__(self,id,first_name,last_name,type,city,dist):
        self.id=id
        self.first_name=first_name
        self.last_name=last_name
        self.type=type
        self.city=city
        self.dist=dist

class Room:
    def __init__(self, home_id):
        self.Soldier=[]
        self.home_id = home_id
        

    def add_to_room(self,soldier):
        if len(self.Soldier) >=9:
            return "The room is already full"
        self.Soldier.append(soldier)
        soldier["room"] = self
        soldier["home"] = self.ho
        
        return "Added successfully"
    

class Home:
    count = 1
    def __init__(self):
        
        self.id = Home.count
        self.rooms=[Room(self.id) for _ in range(10)]
        Home.count += 1

def read_csv_data(manipulated_data, csv_data):
    reader = csv.DictReader(csv_data)
    for row in reader:
        manipulated_data.append(row)
    return manipulated_data

houses = [Home(), Home()]


def seperate_to_room():
    for home in houses:
        for room in home.rooms:
            room.add_to_room(soldiers.pop())
    return soldiers


# if __name__== '__main__':
#     home = Home()
#     sol1 = Soldier(1,"B","htf","z",'s','d')

#     print([vars(room) for room in home.rooms])
