from bottle import Bottle, run 

app = Bottle() 

@app.route("/") 
def hello(): 
    return "23b01a12d3 bottle!!!"  # Fixed indentation

if __name__ == "__main__": 
    run(app, host='localhost', port=5000)  # Fixed indentation
