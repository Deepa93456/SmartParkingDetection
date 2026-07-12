from flask import Flask, render_template, Response, jsonify
import cv2
import json
import os

app = Flask(__name__)

camera = cv2.VideoCapture("output.mp4")


@app.route("/")
def index():
    return render_template("index.html")


def generate_frames():

    while True:

        success, frame = camera.read()

        if not success:
            camera.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue

        ret, buffer = cv2.imencode(".jpg", frame)

        frame = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n'
            + frame +
            b'\r\n'
        )


@app.route("/video")
def video():

    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


@app.route("/data")
def data():

    default_data = {
        "total": 0,
        "occupied": 0,
        "available": 0,
        "percentage": 0
    }

    if os.path.exists("parking_data.json"):

        with open("parking_data.json", "r") as file:
            return jsonify(json.load(file))

    return jsonify(default_data)


if __name__ == "__main__":
    app.run(debug=True)