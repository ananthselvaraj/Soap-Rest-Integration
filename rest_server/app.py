from flask import Flask, request, jsonify
from zeep import Client

app = Flask(__name__)

WSDL_URL = "http://127.0.0.1:8000/?wsdl"


client = Client(wsdl=WSDL_URL)

@app.route("/process", methods=["POST"])
def process_user():
    data = request.json

    name = data.get("name")
    dob = data.get("dob")
    city = data.get("city")
    random_number = data.get("randomNumber")


    soap_response = client.service.processUser(
        name,
        dob,
        city,
        random_number
    )

    return jsonify({
        "status": "success",
        "message": soap_response
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)

