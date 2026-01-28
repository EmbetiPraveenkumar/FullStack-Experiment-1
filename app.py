from Flask import Flask,render_template app=Flask(__name__)
@app.route("/")
 def home():
  return render_template("index.html")
if__name__== '_main_:
  app.run(debug=True,host='0.0.0.0',port=5000)
