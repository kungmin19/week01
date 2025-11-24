from flask import Flask

app = Flask(__name__)

@app.route('/')   #สร้าง รูท 
def index(): #สร้างฟังก์ชั่น

    return '<h1>Hello world!</h1>' #Out put              ------>''<-----string




if __name__  == '__main__' :
    app.run()
    