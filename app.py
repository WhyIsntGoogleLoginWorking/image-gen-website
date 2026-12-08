from flask import Flask, request, render_template, redirect, url_for, session, abort, send_file
from PIL import Image, ImageDraw
import os
from io import BytesIO

# -- Init setup --

app = Flask(__name__)
app.debug = True # Change for production!!!!

app.secret_key = "look_at_this_very_secure_and_defo_not_guessable_password_so_crazy" # Change for production!!!! Also when you give developers free will

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/reset')
def reset():
    return render_template('index.html')

@app.route('/draw')
def draw():
    return render_template('drawn.html')

@app.route('/image')
def image():
    img = Image.new("RGB", (400, 300), color="skyblue")
    draw = ImageDraw.Draw(img)
    draw.rectangle([180, 250, 220, 300], fill="brown")

    draw.polygon([200, 175, 100, 280, 300, 280], fill="seagreen")
    draw.polygon([200, 120, 120, 200, 280, 200], fill="seagreen")
    draw.polygon([200, 70, 150, 135, 250, 135], fill="seagreen")

    star_points = [
        (200, 50), (210, 70), (230, 70), (215, 85),
        (220, 105), (200, 95), (180, 105),
        (185, 85), (170, 70), (190, 70)
    ]
    draw.polygon(star_points, fill="gold")

    draw.ellipse([280, 30, 360, 110], fill="gold")
    draw.text((20, 10), "My tree OwO", fill="black")

    draw.ellipse([135, 250, 155, 270], fill="gold")
    draw.ellipse([200, 255, 220, 275], fill="red")
    draw.ellipse([210, 220, 230, 240], fill="gold")
    draw.ellipse([250, 240, 270, 260], fill="gold")
    draw.ellipse([160, 225, 180, 245], fill="red")
    draw.ellipse([145, 180, 163, 198], fill="red")
    draw.ellipse([160, 120, 180, 140], fill="red")
    draw.ellipse([210, 170, 230, 190], fill="gold")
    draw.ellipse([180, 150, 200, 170], fill="red")
    draw.ellipse([220, 125, 240, 145], fill="gold")

    imageIo = BytesIO()
    img.save(imageIo, 'PNG')
    imageIo.seek(0)

    return send_file(imageIo, mimetype='image/png')

if __name__ == '__main__':
    app.run(port=3001, host="0.0.0.0")