
from flask import Flask, request, send_file
import subprocess
import os
import uuid

app = Flask(__name__)
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.route('/convert', methods=['POST'])
def convert_pdf():
    file = request.files['file']
    file_id = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}.pdf")
    file.save(file_path)

    subprocess.run([
        "java", "-jar", "/audiveris/build/libs/audiveris.jar",
        "-batch", "-export", file_path
    ])

    xml_output = file_path.replace(".pdf", "") + "/score.xml"
    if not os.path.exists(xml_output):
        return {"error": "Conversion failed"}, 500

    return send_file(xml_output, as_attachment=True, download_name="score.musicxml")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
