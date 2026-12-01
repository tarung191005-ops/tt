from flask import Flask app = Flask(name) 
@app.route('/') def welcome(): return "Welcome to Cloud 
Computing.Your Python Flask app is successfully running on Azure App Service!" 
if name == 'main': app.run(debug=True) 
