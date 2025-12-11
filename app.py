from flask import Flask, render_template, request, send_file
from PIL import Image, ImageDraw, ImageFont
import io
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def meme_generator():
    if request.method == 'POST':
        image_file = request.files['image']
        image = Image.open(image_file).convert('RGB')

        top_text = request.form.get('top_text', '')
        bottom_text = request.form.get('bottom_text', '')
        draw = ImageDraw.Draw(image)
        width, height = image.size
        font_size = max(int(height * 0.10), 20) 
        font = ImageFont.truetype("Fonts/Montserrat-Bold.ttf", font_size)

        def draw_text_centered(text, y_pos):
            bbox = draw.textbbox((0, 0), text, font=font, stroke_width=2)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            x = (width - text_width) / 2
            draw.text((x, y_pos), text, fill='white', stroke_fill='black', stroke_width=2, font=font)

        draw_text_centered(top_text, height * 0.05)
        draw_text_centered(bottom_text, height * 0.85)
        img_io = io.BytesIO()
        image.save(img_io, 'JPEG', quality=95)
        img_io.seek(0)

        return send_file(img_io, mimetype='image/jpeg')
    return render_template('index.html')

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)