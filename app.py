from flask import Flask,render_template,Request,request
from db import db
from flask_migrate import Migrate

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///Database.db"   #Configure l base de donnee avec l'app
db.init_app(app)   #initialise la base de donnee dans l'application
Migrate(app,db)    #Faire migrer les donnees de l'application vers la db 

@app.route('/')
def Hello():
    return '<p>Hello world</p>'

@app.route('/',methods=['GET','POST'])
def define():
    if request.method =="GET":
        return render_template("form.html")
    if request.method == "POST":
        return "success"

@app.route('/formulaire')
def index():
    return render_template (index.html)


if __name__ == '__main__':
    app.run(debug=True)
