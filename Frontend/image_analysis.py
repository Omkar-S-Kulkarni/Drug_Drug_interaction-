import dash
from dash import html, dcc, Input, Output, State
import dash_bootstrap_components as dbc
import os
import base64

# Import your backend functions
from image_ddi_analyzer import analyze_prescription_image, analyze_drug_images

def image_analysis_layout():
    return html.Div([
        html.H2("Image-Based Analysis", style={"textAlign": "center", "color": "white"}),

        html.Br(),

        dcc.Upload(
            id="image-upload",
            children=html.Div([
                "📤 Drag & Drop or Click to Upload Images"
            ]),
            style={
                "width": "100%",
                "height": "150px",
                "lineHeight": "150px",
                "borderWidth": "2px",
                "borderStyle": "dashed",
                "borderRadius": "10px",
                "textAlign": "center",
                "color": "white",
                "cursor": "pointer",
                "background": "rgba(255,255,255,0.1)"
            },
            multiple=True
        ),

        html.Br(),
        html.Button("Analyze", id="analyze-btn", className="feature-button"),
        html.Br(), html.Br(),

        html.Div(id="analysis-output", style={
            "whiteSpace": "pre-wrap",
            "background": "rgba(255,255,255,0.2)",
            "padding": "20px",
            "borderRadius": "10px",
            "color": "white",
            "fontSize": "16px",
            "minHeight": "200px"
        })
    ])


def register_image_analysis_callbacks(app):

    @app.callback(
        Output("analysis-output", "children"),
        Input("analyze-btn", "n_clicks"),
        State("image-upload", "contents"),
        State("image-upload", "filename"),
        prevent_initial_call=True
    )
    def run_image_analysis(n_clicks, contents, filenames):
        if not contents:
            return "❌ Please upload at least one image."

        # Save uploaded files temporarily
        saved_paths = []
        for data, name in zip(contents, filenames):
            header, encoded = data.split(',')
            file_bytes = base64.b64decode(encoded)
            temp_path = os.path.join("temp_uploads", name)

            os.makedirs("temp_uploads", exist_ok=True)
            with open(temp_path, "wb") as f:
                f.write(file_bytes)

            saved_paths.append(temp_path)

        # Run according to number of images
        if len(saved_paths) == 1:
            result = analyze_prescription_image(saved_paths[0])
        else:
            result = analyze_drug_images(saved_paths)

        return result
