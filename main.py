from fastapi import FastAPI
from fastapi.responses import JSONResponse
import json

app = FastAPI()

@app.get('/duracion/{id}')
def duracion_cincuenta(id:int):
	with open("peliculas.json", "r") as archivo:
		peliculas_json = json.load(archivo)
	pelicula = peliculas_json[str(id)]
	json_string = json.dumps(pelicula, indent=4)
	return JSONResponse(content=json.loads(json_string))

@app.get('/top_peliculas_duplas')
def top_duplas():
	with open("parejas.json", "r") as archivo:
		parejas_json = json.load(archivo)
	json_string = json.dumps(parejas_json, indent=4)
	return JSONResponse(content=json.loads(json_string))