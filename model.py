from db import db

class User(db.Model):#On cree une classe utilisateur et on passe en parametre la base de donnee 
    __tablenanme__="utilisateurs"
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(20))
    Prenom = db.Column(db.String(20))
    Matricule = db.Column(db.String(7))
    age = db.Column(db.Integer)
    Faculte = db.Column(db.String(30))

    def __init__(self,nom,prenom,matricule,age,faculte):
        self.name = nom
        self.prenom = prenom
        self.matricule = matricule 
        self.age = age
        self.Faculte = faculte

    def Afficher():

        return f'nom : {self.nom}, prenom : {self.prenom}, matricule : {self.matricule}, age : {self.age}, faculte : {self.Faculte}'