# Backend for AgriSite AI Bots
# This is a simple Flask backend template for handling bot requests.


from flask import Flask, request, jsonify
from bots.pest_detection import handle as pest_detection_handle
from bots.soil_testing import handle as soil_testing_handle
from bots.Soil_Bot import handle as soil_image_handle
from bots.irrigation import handle as irrigation_handle
from bots.crop_management import handle as crop_management_handle
from bots.powerbi_dashboard import handle as powerbi_dashboard_handle
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

from werkzeug.utils import secure_filename
import os

@app.route('/api/bot/<bot_name>', methods=['POST'])
def handle_bot(bot_name):
    # Handle file upload (multipart/form-data)
    if request.content_type and request.content_type.startswith('multipart/form-data'):
        data = request.form.to_dict()
        file = request.files.get('image')
        image_url = data.get('image_url')
        query = data.get('query')
        file_info = None
        if file:
            filename = secure_filename(file.filename)
            filepath = os.path.join('uploads', filename)
            os.makedirs('uploads', exist_ok=True)
            file.save(filepath)
            file_info = filepath
        # Route to correct bot handler
        if bot_name == 'pest-detection':
            return jsonify(pest_detection_handle(query, image_url, file_info))
        elif bot_name == 'soil-testing':
            return jsonify(soil_testing_handle(query, image_url, file_info))
        elif bot_name == 'irrigation':
            return jsonify(irrigation_handle(query, image_url, file_info))
        elif bot_name == 'crop-management':
            return jsonify(crop_management_handle(query, image_url, file_info))
        elif bot_name == 'powerbi-dashboard':
            return jsonify(powerbi_dashboard_handle(query, image_url, file_info))
        elif bot_name == 'soil-image':
            return jsonify(soil_image_handle(query, image_url, file_info))
        else:
            return jsonify({'error': 'Unknown bot'}), 404
    # Handle JSON
    data = request.json or {}
    query = data.get('query')
    image_url = data.get('image_url')
    # Route to correct bot handler
    if bot_name == 'pest-detection':
        return jsonify(pest_detection_handle(query, image_url))
    elif bot_name == 'soil-testing':
        return jsonify(soil_testing_handle(query, image_url))
    elif bot_name == 'irrigation':
        return jsonify(irrigation_handle(query, image_url))
    elif bot_name == 'crop-management':
        return jsonify(crop_management_handle(query, image_url))
    elif bot_name == 'powerbi-dashboard':
        return jsonify(powerbi_dashboard_handle(query, image_url))
    elif bot_name == 'soil-image':
        return jsonify(soil_image_handle(query, image_url))
    else:
        return jsonify({'error': 'Unknown bot'}), 404


@app.route('/')
def index():
    return 'AgriSite AI Bots Backend is running.'

if __name__ == '__main__':
    app.run(debug=True)
