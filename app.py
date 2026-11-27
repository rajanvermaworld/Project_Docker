from flask import Flask, jsonify, request
from db import get_connection
import os
import psycopg
from psycopg.rows import dict_row
from werkzeug.security import generate_password_hash

app = Flask(__name__)                          # creates flask application instance
# @app.route('/getUsers', methods= ['GET'])      # @app.route() defines/registers the API endpoints and methods=['GET'] allows GET requests.
# def getUsers():
#     connection = get_connection()
#     cursor = connection.cursor(row_factory=dict_row)  # we use dict_row to get the result set as a list of dictionaries, where each dictionary represents a row and the keys are the column names.
#     cursor.execute("select id, username, email from users")
#     result = cursor.fetchall()
#     return result                              # jasonify returns a json response.

@app.route('/adduser', methods = ['POST'])
def addUser():
    data = request.get_json(silent = True) or {}
    # print(data.keys()) 
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")
    if not username or not email or not password:
        print("Missing required fields")
        return jsonify("Missing required fields"),400
    password_hash = generate_password_hash(password)
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("insert into users (username, email, password_hash) values (%s, %s, %s)", (username, email, password_hash))
        connection.commit()
    except psycopg.errors.UniqueViolation:
        connection.rollback()
        return jsonify({"error": "User with this data already exists."}),409
    finally:
        cursor.close()
        connection.close()
    return jsonify({
    "message": "User registered successfully"}),201

if __name__ == '__main__':                     # we use this to check if the script is being run directly or imported as a module. If it is being run directly, the code inside the if block will be executed, in this case server will start.
    app.run(host='0.0.0.0', port=5050)         # app.run starts the development server and host='0.0.0.0' makes the application accessible outside it's container.