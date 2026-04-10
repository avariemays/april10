from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI
from intel_reports import reports    

app = FastAPI()

@app.get('/reports')
def retrieve_reports():
    return reports

app.mount("/", StaticFiles(directory="static", html=True), name="static")