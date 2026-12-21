//step 1: imports
from flask import Flask
import os
app=Flask(__name__)

//step 2: @app
@app.route("/")
def home():
  version=os.getenv("APP_VERSION","v1.0")
  return f"<h1>Hello Students! Running Container Build:{version}</h1>

//step 3:app.run
if __name__="__main__":
  app.run(host:"0.0.0.0",port=5000)
