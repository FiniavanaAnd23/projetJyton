from jythonApp import *
from javax.swing import *
from java.awt import *

def react(event):
    id = idText.getText()
    nom = nomText.getText()
    prenom = prenomText.getText()
    age = ageText.getText()
    nationalite = natText.getText()
    adresse = adrText.getText()

    JythonApp(id, nom, prenom, age, nationalite, adresse)
    res.setText("Base de donnee a jour")

frame = JFrame ( 'Detail etudiant', defaultCloseOperation=JFrame.EXIT_ON_CLOSE, size=(600,800))

panel = JPanel()
frame.add(panel)

label1 = JLabel("Numero Matricule")
idText = JTextField('',40)
panel.add(label1)
panel.add(idText)

label2 = JLabel("Nom")
nomText = JTextField('',47)
panel.add(label2)
panel.add(nomText)

label3 = JLabel("Prenoms")
prenomText = JTextField('',45)
panel.add(label3)
panel.add(prenomText)

label4 = JLabel("Age")
ageText = JTextField('',47)
panel.add(label4)
panel.add(ageText)

label5 = JLabel("Nationalite")
natText = JTextField('',44)
panel.add(label5)
panel.add(natText)

label6 = JLabel("Adresse")
adrText = JTextField('',46)
panel.add(label6)
panel.add(adrText)

button = JButton("Valider", actionPerformed=react)
panel.add(button)

res = JLabel("")
panel.add(res)

frame.visible = True
