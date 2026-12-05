
import json
import boto3
import uuid
from datetime import datetime, timezone

# Connect to DynamoDB in Mumbai
dynamodb = boto3.resource(
    "dynamodb",
    region_name="ap-south-1"
)

table = dynamodb.Table("StudentDetails")


def lambda_handler(event, context):

    # Get REST API request details
    method = event.get("httpMethod", "GET")
    path = event.get("path", "/")

    # ------------------------------------
    # GET METHOD - DISPLAY REGISTRATION FORM
    # ------------------------------------

    if method == "GET" and path == "/":

        html = """
        <!DOCTYPE html>
        <html>
        <head>

            <title>Student Registration</title>

            <meta name="viewport"
                  content="width=device-width, initial-scale=1">

            <style>

                body {
                    font-family: Arial, sans-serif;
                    background: #eef2f7;
                    padding: 30px;
                }

                .container {
                    max-width: 450px;
                    margin: auto;
                    background: white;
                    padding: 25px;
                    border-radius: 12px;
                    box-shadow: 0 2px 12px #ccc;
                }

                h2 {
                    text-align: center;
                    color: #2563eb;
                }

                input, select, button {
                    width: 100%;
                    padding: 12px;
                    margin: 10px 0;
                    box-sizing: border-box;
                }

                input, select {
                    border: 1px solid #ccc;
                    border-radius: 5px;
                }

                button {
                    background: #2563eb;
                    color: white;
                    border: none;
                    border-radius: 5px;
                    cursor: pointer;
                    font-size: 16px;
                }

                button:hover {
                    background: #1d4ed8;
                }

                #message {
                    text-align: center;
                    font-weight: bold;
                    margin-top: 20px;
                }

            </style>

        </head>

        <body>

        <div class="container">

            <h2>Student Registration</h2>

            <form id="studentForm">

                <input
                    type="text"
                    name="name"
                    placeholder="Student Name"
                    required
                >

                <input
                    type="email"
                    name="email"
                    placeholder="Email Address"
                    required
                >

                <input
                    type="tel"
                    name="phone"
                    placeholder="Phone Number"
                    required
                >

                <input
                    type="number"
                    name="age"
                    placeholder="Age"
                    min="1"
                    max="120"
                    required
                >

                <select name="course" required>

                    <option value="">Select Course</option>
                    <option value="BCA">BCA</option>
                    <option value="BBA">BBA</option>
                    <option value="BCom">BCom</option>
                    <option value="MCA">MCA</option>
                    <option value="MBA">MBA</option>

                </select>

                <button type="submit">
                    Register Student
                </button>

            </form>

            <p id="message"></p>

        </div>

        <script>

        document.getElementById("studentForm")
        .addEventListener("submit", async function(e) {

            e.preventDefault();

            const data = Object.fromEntries(
                new FormData(this).entries()
            );

            const message =
                document.getElementById("message");

            message.textContent = "Submitting...";

            try {

                // Include API Gateway stage path
                const apiUrl =
                    window.location.pathname.replace(/\\/$/, "");

                const response = await fetch(
                    apiUrl + "/register",
                    {
                        method: "POST",

                        headers: {
                            "Content-Type": "application/json"
                        },

                        body: JSON.stringify(data)
                    }
                );

                const result = await response.json();

                if (response.ok) {

                    message.textContent =
                        "Registration Successful!";

                    message.style.color = "green";

                    this.reset();

                } else {

                    message.textContent =
                        result.message || "Registration Failed";

                    message.style.color = "red";

                }

            } catch (error) {

                message.textContent =
                    "Something went wrong. Please try again.";

                message.style.color = "red";

                console.error(error);

            }

        });

        </script>

        </body>
        </html>
        """

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "text/html; charset=utf-8"
            },
            "body": html
        }

    # ------------------------------------
    # POST METHOD - SAVE STUDENT DETAILS
    # ------------------------------------

    elif method == "POST" and path == "/register":

        try:

            data = json.loads(event.get("body") or "{}")

            required_fields = [
                "name",
                "email",
                "phone",
                "age",
                "course"
            ]

            # Validate fields
            for field in required_fields:

                if not str(data.get(field, "")).strip():

                    return {
                        "statusCode": 400,
                        "headers": {
                            "Content-Type": "application/json"
                        },
                        "body": json.dumps({
                            "message": field + " is required"
                        })
                    }

            age = int(data["age"])

            if age < 1 or age > 120:

                raise ValueError("Invalid age")

            # Generate unique student ID
            student_id = str(uuid.uuid4())

            # Store student details in DynamoDB
            table.put_item(

                Item={

                    "student_id": student_id,

                    "name": data["name"].strip(),

                    "email": data["email"].strip(),

                    "phone": data["phone"].strip(),

                    "age": age,

                    "course": data["course"].strip(),

                    "created_at": datetime.now(
                        timezone.utc
                    ).isoformat()

                },

                ConditionExpression=
                    "attribute_not_exists(student_id)"

            )

            return {

                "statusCode": 201,

                "headers": {
                    "Content-Type": "application/json"
                },

                "body": json.dumps({

                    "message":
                        "Student registered successfully",

                    "student_id": student_id

                })

            }

        except (ValueError, TypeError, json.JSONDecodeError) as e:

            return {

                "statusCode": 400,

                "headers": {
                    "Content-Type": "application/json"
                },

                "body": json.dumps({

                    "message": str(e)

                })

            }

    # ------------------------------------
    # INVALID REQUEST
    # ------------------------------------

    else:

        return {

            "statusCode": 404,

            "headers": {
                "Content-Type": "application/json"
            },

            "body": json.dumps({

                "message": "Route not found",

                "method": method,

                "path": path

            })

        }

