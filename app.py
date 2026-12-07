from flask import Flask, render_template, request
from db import Notes, connection
from sqlalchemy import Session

app = Flask("myFancyApp")

@app.route("/")
def homepage():
    return ("Hello there")

@app.route("/create", methods=["GET", "POST"])
def createNote():
    if request.method == "POST":
        noteTitle = request.form.get("note")
        print(noteTitle)
        #save to db
        newNote = Notes(title=noteTitle)
        session = Session(connection)
        session.add(newNote)
        session.commit()
    return(render_template("createNote.html"))

@app.route("/read")
def readNote():
    allNotes = Notes.query.all()
    return (render_template("readNote.html", allNotes=allNotes))

if __name__ == "__main__":
    app.run(debug=True, host = "0.0.0.0")