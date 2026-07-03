from flask import Flask, request, jsonify
# access flask lyb kho 

# create dummy data 
stds = []

app = Flask(__name__)
# end point POST GET PUT DELETE

# create a post request 
@app.route('/std', methods=["POST"])
def create_std():
    data = request.json
    print("data",data)
    std = {
        "id": len(stds) + 1,
        "name": data["name"],
        "age": data["age"]
    }

    stds.append(std)

    return jsonify(stds), 201



@app.route('/getall')
def getall_stds():
    return jsonify(stds), 201

@app.route('/update/<int:id>', methods=["PUT"])
def update_std(id):
    data = request.json

    for student in stds:
        if student["id"] == id:
            student["name"] = data["name"]
            student["age"] = data["age"]

            return jsonify(student)

    return jsonify({"message":"Student not found"}),404



app.run(host='0.0.0.0', port=3636)
