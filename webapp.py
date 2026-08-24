import os
import uuid

from flask import (
    Flask,
    render_template,
    request,
    send_file,
    jsonify
)

from converter import convert_negative


app = Flask(__name__)

UPLOAD_FOLDER = "web_uploads"
OUTPUT_FOLDER = "web_outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


# =========================================================
# HOME
# =========================================================

@app.route("/")
def home():

    return render_template("index.html")


# =========================================================
# SINGLE IMAGE CONVERSION
# =========================================================

@app.route(
    "/convert",
    methods=["POST"]
)
def convert():

    if "image" not in request.files:

        return jsonify({
            "error": "No image selected."
        }), 400

    file = request.files["image"]

    if file.filename == "":

        return jsonify({
            "error": "No image selected."
        }), 400

    try:

        brightness = int(
            request.form.get(
                "brightness",
                0
            )
        )

        contrast = float(
            request.form.get(
                "contrast",
                1.0
            )
        )

        saturation = float(
            request.form.get(
                "saturation",
                1.0
            )
        )

        sharpness = float(
            request.form.get(
                "sharpness",
                1.0
            )
        )

        auto_enhance = (
            request.form.get(
                "auto_enhance",
                "true"
            ).lower()
            == "true"
        )

        # -------------------------------------------------
        # Unique filename
        # -------------------------------------------------

        unique_id = str(
            uuid.uuid4()
        )

        extension = os.path.splitext(
            file.filename
        )[1].lower()

        input_path = os.path.join(
            UPLOAD_FOLDER,
            unique_id + extension
        )

        output_path = os.path.join(
            OUTPUT_FOLDER,
            unique_id + "_positive.jpg"
        )

        # -------------------------------------------------
        # Save input
        # -------------------------------------------------

        file.save(
            input_path
        )

        # -------------------------------------------------
        # Convert
        # -------------------------------------------------

        converted = convert_negative(

            input_path,

            brightness=brightness,

            contrast=contrast,

            saturation=saturation,

            sharpness=sharpness,

            auto_enhance=auto_enhance
        )

        # -------------------------------------------------
        # Save output
        # -------------------------------------------------

        converted.save(
            output_path,
            "JPEG",
            quality=98
        )

        # -------------------------------------------------
        # Delete input
        # -------------------------------------------------

        try:
            os.remove(
                input_path
            )
        except OSError:
            pass

        # -------------------------------------------------
        # Return image
        # -------------------------------------------------

        return send_file(
            output_path,
            mimetype="image/jpeg",
            as_attachment=False
        )

    except Exception as error:

        return jsonify({
            "error": str(error)
        }), 500


# =========================================================
# BATCH CONVERSION
# =========================================================

@app.route(
    "/batch",
    methods=["POST"]
)
def batch():

    files = request.files.getlist("images")

    if not files:

        return jsonify({
            "error": "No images selected."
        }), 400

    results = []

    brightness = int(
        request.form.get(
            "brightness",
            0
        )
    )

    contrast = float(
        request.form.get(
            "contrast",
            1.0
        )
    )

    saturation = float(
        request.form.get(
            "saturation",
            1.0
        )
    )

    sharpness = float(
        request.form.get(
            "sharpness",
            1.0
        )
    )

    auto_enhance = (
        request.form.get(
            "auto_enhance",
            "true"
        ).lower()
        == "true"
    )

    for file in files:

        if not file.filename:
            continue

        unique_id = str(uuid.uuid4())

        extension = os.path.splitext(
            file.filename
        )[1].lower()

        input_path = os.path.join(
            UPLOAD_FOLDER,
            unique_id + extension
        )

        output_filename = unique_id + "_positive.jpg"

        output_path = os.path.join(
            OUTPUT_FOLDER,
            output_filename
        )

        try:

            # Save original upload
            file.save(input_path)

            converted = convert_negative(

                input_path,

                brightness=brightness,

                contrast=contrast,

                saturation=saturation,

                sharpness=sharpness,

                auto_enhance=auto_enhance
            )

            converted.save(
                output_path,
                "JPEG",
                quality=98
            )

            # Remove uploaded negative
            try:
                os.remove(input_path)
            except OSError:
                pass

            results.append({
                "name": file.filename,
                "success": True,
                "download_url": "/download/" + output_filename
            })

        except Exception as error:

            # Cleanup input if conversion fails
            if os.path.exists(input_path):

                try:
                    os.remove(input_path)
                except OSError:
                    pass

            results.append({
                "name": file.filename,
                "error": str(error),
                "success": False
            })

    return jsonify({
        "results": results
    })


# =========================================================
# DOWNLOAD
# =========================================================

@app.route(
    "/download/<filename>"
)
def download(filename):

    path = os.path.join(
        OUTPUT_FOLDER,
        filename
    )

    if not os.path.exists(path):

        return "File not found.", 404

    return send_file(
        path,
        as_attachment=True
    )


# =========================================================
# SERVER
# =========================================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )