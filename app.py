from flask import Flask, render_template, request, jsonify
from predict import predict_risk

app = Flask(__name__)

# ===== HTML PAGES =====
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/assessment")
def assessment_page():
    return render_template("assessment.html")

@app.route("/results")
def results_page():
    return render_template("results.html")

@app.route("/about")
def about():
    return render_template("about.html")

# ===== API =====
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    #if not data:
       # return jsonify({"error": "No input provided"}), 400
   # try:
       # result = predict_risk(data)
      #  return jsonify(result)
    #except Exception as e:
        #return jsonify({"error": str(e)}), 500


    print(" RECEIVED DATA FROM FRONTEND:", data)

    if not data:
        return jsonify({"error": "No input received"}), 400

    result = predict_risk(data)
    print(" ML RESULT:", result)

    return jsonify(result)

# Optional test route
@app.route("/test", methods=["POST"])
def test():
    data = request.get_json()
    print("Frontend sent:", data)
    return jsonify({"status": "connected", "received": data})

if __name__ == "__main__":
    app.run(debug=True)
