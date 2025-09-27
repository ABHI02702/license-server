#(license_server.py)

from flask import Flask, request, jsonify

app = Flask(__name__)

# यह वैल्यू आपके license.key की वैल्यू (ex: "cc8b0e29c3c421fa1...") डालें
valid_licenses = {
    "AKSUser": "b6db674031d2a052e918e180aac2b36b0e7a139b4d02790eca0bb56788002d4e"
}


@app.route("/api/verify", methods=["POST"])
def verify_license():
    data = request.json
    user = data.get("user")
    license_key = data.get("license")
    valid_key = valid_licenses.get(user)
    if valid_key and valid_key == license_key:
        return jsonify({"valid": True})
    else:
        return jsonify({"valid": False})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
