from fastapi import FastAPI, HTTPException, Request, UploadFile, File, Response
from pydantic import BaseModel,Field
import sqlite3
from datetime import datetime
import uvicorn
import csv
import io


app=FastAPI()

@app.post('/')
def import_csv(csv_conect:UploadFile):
    csv_pdf=csv_conect.file.read().decode("utf-8").splitlines()
    l = []

    reader=csv.DictReader(csv_pdf)

    for row in reader:
        l.append(row)
        print()
    return l

# @app.post()
