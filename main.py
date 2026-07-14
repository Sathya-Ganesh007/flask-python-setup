from flask import Flask, request, jsonify
# access flask lyb kho 
from db import  get_db_connection

# create dummy data 
stds = []

app = Flask(__name__)
# end point POST GET PUT DELETE

# create a post request 
@app.route('/std', methods=["POST"])
def create_std():
    data = request.json
    name = data["name"]
    age = data["age"]
    connection =  get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO students(name, age)
        VALUES(%s,%s)
        RETURNING id ,name, age
        """,
        (name, age)
    )

    student = cursor.fetchone()
    connection.commit()
    cursor.close()
    connection.close()


    return jsonify({

        "id": student[0],

        "name": student[1],

        "age": student[2]

    }), 201



@app.route('/getall')
def getall_stds():
    connection =  get_db_connection()
    cursor = connection.cursor()
    cursor.execute(
        """
        "SELETE id, name, age FROM students"
        """
    )

    students.cursor.fetchall()
    cursor.close()
    connection.close()

    results = []

    for student in students:
        results.append({

            "id": student[0],

            "name": student[1],

            "age": student[2]
        })
    return jsonify(results), 201

@app.route('/update/<int:id>', methods=["PUT"])
def update_std(id):
    
    connection = get_db_connection()

    cursor = connection.cursor()


    cursor.execute(

        "SELECT id, name, age FROM students WHERE id = %s",

        (id,)
    )

    student = cursor.fetchone()


    cursor.close()

    connection.close()


    if student is None:

        return jsonify({

            "message": "Student not found"

        }), 404


    return jsonify({

        "id": student[0],

        "name": student[1],

        "age": student[2]

    })



app.run(host='0.0.0.0', port=3636)
