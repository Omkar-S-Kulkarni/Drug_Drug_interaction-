import dash
from dash import dcc, html, Input, Output, State
import dash_bootstrap_components as dbc
import os
import sys

# Add the current directory to path for imports
sys.path.append(os.path.dirname(__file__))

# Initialize the Dash app
app = dash.Dash(__name__, 
                external_stylesheets=[dbc.themes.BOOTSTRAP], 
                suppress_callback_exceptions=True,
                assets_folder=os.path.join(os.path.dirname(__file__), 'assets'))
server = app.server

# Custom CSS
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>DDI Chatbot Dashboard</title>
        {%favicon%}
        {%css%}
        <style>
            :root {
                --glassy-blue: rgba(59, 130, 246, 0.25);
                --glassy-blue-border: rgba(59, 130, 246, 0.6);
                --glassy-pink: rgba(236, 72, 153, 0.35);
                --glassy-pink-border: rgba(236, 72, 153, 0.7);
                --glassy-pink-hover: rgba(236, 72, 153, 0.5);
                --text-primary: #1a1a1a;
                --text-secondary: #666;
            }

            body {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                margin: 0;
                padding: 0;
                font-family: Arial, sans-serif;
                min-height: 100vh;
            }
            
            /* Main Page Styles */
            .main-container {
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                padding: 40px;
            }
            .content-wrapper {
                width: 100%;
                max-width: 1200px;
                background: var(--glassy-blue);
                backdrop-filter: blur(15px);
                border: 2px solid var(--glassy-blue-border);
                border-radius: 20px;
                padding: 60px 40px;
                min-height: 600px;
                position: relative;
                box-shadow: 0 8px 32px rgba(59, 130, 246, 0.2);
            }
            .button-container {
                display: flex;
                justify-content: center;
                gap: 25px;
                flex-wrap: wrap;
                margin-bottom: 40px;
            }
            .feature-button {
                width: 100px;
                height: 90px;
                background: var(--glassy-pink);
                backdrop-filter: blur(10px);
                border: 2px solid var(--glassy-pink-border);
                border-radius: 15px;
                font-weight: bold;
                font-size: 15px;
                cursor: pointer;
                transition: all 0.3s;
                display: flex;
                align-items: center;
                justify-content: center;
                text-align: center;
                padding: 15px;
                line-height: 1.3;
                color: var(--text-primary);
                box-shadow: 0 4px 15px rgba(236, 72, 153, 0.15);
            }
            .feature-button:hover {
                background: var(--glassy-pink-hover);
                transform: translateY(-5px);
                box-shadow: 0 8px 25px rgba(236, 72, 153, 0.25);
            }
            .image-area {
                background: var(--glassy-blue);
                backdrop-filter: blur(10px);
                border: 2px solid var(--glassy-blue-border);
                border-radius: 15px;
                min-height: 400px;
                margin-bottom: 20px;
                position: relative;
                display: flex;
                align-items: center;
                justify-content: center;
                overflow: hidden;
                box-shadow: 0 4px 20px rgba(59, 130, 246, 0.15);
            }
            .image-area img {
                max-width: 100%;
                max-height: 100%;
                object-fit: contain;
            }
            .chatbot-button {
                position: absolute;
                bottom: 30px;
                right: 30px;
                width: 100px;
                height: 90px;
                background: var(--glassy-pink);
                backdrop-filter: blur(10px);
                border: 2px solid var(--glassy-pink-border);
                border-radius: 50%;
                font-weight: bold;
                font-size: 16px;
                cursor: pointer;
                transition: all 0.3s;
                display: flex;
                align-items: center;
                justify-content: center;
                box-shadow: 0 4px 20px rgba(236, 72, 153, 0.2);
                overflow: hidden;
                padding: 5px;
            }
            .chatbot-button:hover {
                background: var(--glassy-pink-hover);
                transform: scale(1.1);
                box-shadow: 0 8px 30px rgba(236, 72, 153, 0.3);
            }
            .chatbot-button img {
                width: 100%;
                height: 100%;
                object-fit: cover;
                border-radius: 50%;
            }
            
            /* Chatbot Page Styles */
            .chat-container {
                width: 100%;
                max-width: 900px;
            }
            .back-button {
                background: var(--glassy-pink);
                backdrop-filter: blur(10px);
                border: 2px solid var(--glassy-pink-border);
                border-radius: 8px;
                padding: 10px 20px;
                font-weight: bold;
                cursor: pointer;
                transition: all 0.3s;
                color: var(--text-primary);
                box-shadow: 0 4px 15px rgba(236, 72, 153, 0.15);
            }
            .back-button:hover {
                background: var(--glassy-pink-hover);
                transform: translateY(-2px);
                box-shadow: 0 6px 20px rgba(236, 72, 153, 0.25);
            }
            .top-buttons {
                display: flex;
                gap: 15px;
                justify-content: center;
                margin-bottom: 30px;
            }
            .top-button {
                width: 100px;
                padding: 12px;
                background: var(--glassy-pink);
                backdrop-filter: blur(10px);
                border: 2px solid var(--glassy-pink-border);
                border-radius: 8px;
                font-weight: bold;
                font-size: 14px;
                cursor: pointer;
                text-align: center;
                transition: all 0.3s;
                color: var(--text-primary);
                box-shadow: 0 4px 15px rgba(236, 72, 153, 0.15);
            }
            .top-button:hover {
                background: var(--glassy-pink-hover);
                transform: translateY(-2px);
                box-shadow: 0 6px 20px rgba(236, 72, 153, 0.25);
            }
            .username-input {
                width: 100px;
                padding: 12px;
                background: var(--glassy-blue);
                backdrop-filter: blur(10px);
                border: 2px solid var(--glassy-blue-border);
                border-radius: 8px;
                font-weight: bold;
                font-size: 14px;
                text-align: center;
                color: var(--text-primary);
                box-shadow: 0 4px 15px rgba(59, 130, 246, 0.15);
            }
            .chat-display {
                background: var(--glassy-blue);
                backdrop-filter: blur(15px);
                border: 2px solid var(--glassy-blue-border);
                border-radius: 10px;
                padding: 25px;
                min-height: 400px;
                max-height: 500px;
                overflow-y: auto;
                margin-bottom: 20px;
                box-shadow: 0 8px 32px rgba(59, 130, 246, 0.2);
            }
            .welcome-message {
                color: var(--text-secondary);
                font-size: 18px;
                text-align: center;
                display: flex;
                align-items: center;
                justify-content: center;
                height: 350px;
            }
            .chat-entry {
                margin-bottom: 20px;
            }
            .question-box {
                background: var(--glassy-pink);
                backdrop-filter: blur(10px);
                border: 1px solid var(--glassy-pink-border);
                color: var(--text-primary);
                padding: 15px;
                border-radius: 8px;
                margin-bottom: 10px;
                box-shadow: 0 4px 15px rgba(236, 72, 153, 0.15);
            }
            .question-label {
                color: var(--text-secondary);
                font-size: 12px;
                margin-bottom: 5px;
            }
            .answer-box {
                background: var(--glassy-blue);
                backdrop-filter: blur(10px);
                border: 1px solid var(--glassy-blue-border);
                color: var(--text-primary);
                padding: 15px;
                border-radius: 8px;
                box-shadow: 0 4px 15px rgba(59, 130, 246, 0.15);
            }
            .answer-label {
                color: var(--text-secondary);
                font-size: 12px;
                margin-bottom: 5px;
            }
            .question-input-container {
                background: var(--glassy-blue);
                backdrop-filter: blur(10px);
                border: 2px solid var(--glassy-blue-border);
                border-radius: 10px;
                padding: 15px;
                display: flex;
                gap: 10px;
                align-items: center;
                box-shadow: 0 8px 32px rgba(59, 130, 246, 0.2);
            }
            .question-input {
                flex: 1;
                background-color: transparent;
                border: none;
                color: var(--text-primary);
                font-size: 16px;
                outline: none;
            }
            .question-input::placeholder {
                color: var(--text-secondary);
            }
            .send-button {
                background: var(--glassy-pink);
                backdrop-filter: blur(10px);
                border: 2px solid var(--glassy-pink-border);
                color: var(--text-primary);
                border-radius: 8px;
                padding: 10px 20px;
                font-weight: bold;
                cursor: pointer;
                transition: all 0.3s;
                box-shadow: 0 4px 15px rgba(236, 72, 153, 0.15);
            }
            .send-button:hover {
                background: var(--glassy-pink-hover);
                transform: translateY(-2px);
                box-shadow: 0 6px 20px rgba(236, 72, 153, 0.25);
            }
            .history-modal {
                display: none;
                position: fixed;
                z-index: 1000;
                left: 0;
                top: 0;
                width: 100%;
                height: 100%;
                background: rgba(0, 0, 0, 0.5);
                backdrop-filter: blur(5px);
            }
            .history-modal.show {
                display: flex;
                justify-content: center;
                align-items: center;
            }
            .history-content {
                background: var(--glassy-blue);
                backdrop-filter: blur(15px);
                border: 2px solid var(--glassy-blue-border);
                padding: 30px;
                border-radius: 10px;
                max-width: 700px;
                width: 90%;
                max-height: 80vh;
                overflow-y: auto;
                box-shadow: 0 8px 32px rgba(59, 130, 246, 0.2);
            }
            .history-header {
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 20px;
            }
            .close-button {
                font-size: 30px;
                cursor: pointer;
                color: var(--text-secondary);
                transition: all 0.3s;
            }
            .close-button:hover {
                color: var(--text-primary);
                transform: scale(1.1);
            }
            .history-entry {
                border-bottom: 1px solid var(--glassy-blue-border);
                padding-bottom: 15px;
                margin-bottom: 15px;
            }
            .timestamp {
                color: var(--text-secondary);
                font-size: 12px;
                margin-bottom: 8px;
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''

# Main page layout
def main_page_layout():
    return html.Div([
        html.Div([
            html.Div([
                html.Div([
                    html.Button('Drug-Drug Interaction', id='drug-drug-btn', className='feature-button', n_clicks=0),
                    html.Button('Food-Drug Interaction', id='food-drug-btn', className='feature-button', n_clicks=0),
                    html.Button('History Based Questions', id='history-btn', className='feature-button', n_clicks=0),
                    html.Button('About Our Model', id='about-btn', className='feature-button', n_clicks=0),
                    html.Button('Medical Guide', id='medical-btn', className='feature-button', n_clicks=0),
                    html.Button('Image-Based Analysis', id='image-analysis-btn', className='feature-button', n_clicks=0),
                ], className='button-container'),
                
                html.Div([
                    html.Video(
                        src='/assets/recording.mp4',
                        autoPlay=True,
                        loop=True,
                        muted=True,       # required for autoplay in Chrome
                        controls=False,
                        style={
                            'width': '100%',
                            'height': '100%',
                            'objectFit': 'cover',
                            'borderRadius': '15px'
                        }
                    ),

                    
                    dcc.Link(
                        html.Button(html.Img(src='/assets/WhatsApp Image 2025-12-03 at 16.44.36.jpeg', alt='Chatbot'), className='chatbot-button'),
                        href='/chatbot',
                        style={'textDecoration': 'none'}
                    ),
                ], className='image-area'),
            ], className='content-wrapper')
        ], className='main-container'),
    ])

# App layout
app.layout = html.Div([
    dcc.Location(id='url', refresh=False),
    html.Div(id='page-content')
])



# Import and register callbacks for all modules
def register_all_callbacks():
    try:
        from chatbot import register_callbacks
        register_callbacks(app)
        print("✅ Chatbot callbacks registered")
    except Exception as e:
        print(f"❌ Error registering chatbot callbacks: {e}")
    
    try:
        from drug_interaction import register_drug_callbacks
        register_drug_callbacks(app)
        print("✅ Drug interaction callbacks registered")
    except Exception as e:
        print(f"❌ Error registering drug interaction callbacks: {e}")
    
    try:
        from food_interaction import register_food_callbacks
        register_food_callbacks(app)
        print("✅ Food interaction callbacks registered")
    except Exception as e:
        print(f"❌ Error registering food interaction callbacks: {e}")
    
    try:
        from history_questions import register_history_callbacks
        register_history_callbacks(app)
        print("✅ History questions callbacks registered")
    except Exception as e:
        print(f"❌ Error registering history questions callbacks: {e}")
    
    try:
        from about_model import register_about_callbacks
        register_about_callbacks(app)
        print("✅ About model callbacks registered")
    except Exception as e:
        print(f"❌ Error registering about model callbacks: {e}")
    
    try:
        from medical_guide import register_guide_callbacks
        register_guide_callbacks(app)
        print("✅ Medical guide callbacks registered")
    except Exception as e:
        print(f"❌ Error registering medical guide callbacks: {e}")
    
    try:
        from image_analysis import register_image_analysis_callbacks
        register_image_analysis_callbacks(app)
        print("✅ Image analysis callbacks registered")
    except Exception as e:
        print(f"❌ Error registering image analysis callbacks: {e}")


# Register all callbacks on startup
register_all_callbacks()
# ============================================
# FIX: Dash validation layout for all pages
# ============================================

from chatbot import chatbot_layout
from drug_interaction import drug_interaction_layout
from food_interaction import food_interaction_layout
from history_questions import history_questions_layout
from about_model import about_model_layout
from medical_guide import medical_guide_layout
from image_analysis import image_analysis_layout



app.validation_layout = html.Div([
    dcc.Location(id='url'),
    html.Div(id='page-content'),

    # All pages included once:
    main_page_layout(),
    chatbot_layout(),
    drug_interaction_layout(),
    food_interaction_layout(),
    history_questions_layout(),
    about_model_layout(),
    medical_guide_layout(),
    image_analysis_layout()
])



# Page routing
@app.callback(
    Output('page-content', 'children'),
    [Input('url', 'pathname')]
)
def display_page(pathname):
    try:
        if pathname == '/chatbot':
            from chatbot import chatbot_layout
            return chatbot_layout()
        elif pathname == '/drug-drug-interaction':
            from drug_interaction import drug_interaction_layout
            return drug_interaction_layout()
        elif pathname == '/food-drug-interaction':
            from food_interaction import food_interaction_layout
            return food_interaction_layout()
        elif pathname == '/history-questions':
            from history_questions import history_questions_layout
            return history_questions_layout()
        elif pathname == '/about-model':
            from about_model import about_model_layout
            return about_model_layout()
        elif pathname == '/medical-guide':
            from medical_guide import medical_guide_layout
            return medical_guide_layout()
        elif pathname == '/image-analysis':
            from image_analysis import image_analysis_layout
            return image_analysis_layout()
        else:
            return main_page_layout()
    except Exception as e:
        return html.Div([
            html.H2("Page Load Error", style={'color': 'red', 'textAlign': 'center'}),
            html.P(f"Error loading page: {str(e)}", style={'textAlign': 'center'}),
            html.Div([
                dcc.Link(html.Button('← Back to Home', className='back-button'), href='/')
            ], style={'textAlign': 'center', 'marginTop': '20px'})
        ])

# Button navigation
@app.callback(
    Output('url', 'pathname'),
    [Input('drug-drug-btn', 'n_clicks'),
     Input('food-drug-btn', 'n_clicks'),
     Input('history-btn', 'n_clicks'),
     Input('about-btn', 'n_clicks'),
     Input('medical-btn', 'n_clicks'),
     Input('image-analysis-btn', 'n_clicks')],   
    prevent_initial_call=True
)
def navigate(drug_drug, food_drug, history, about, medical,image):
    ctx = dash.callback_context
    if not ctx.triggered:
        return '/'
    
    button_id = ctx.triggered[0]['prop_id'].split('.')[0]
    
    routes = {
        'drug-drug-btn': '/drug-drug-interaction',
        'food-drug-btn': '/food-drug-interaction',
        'history-btn': '/history-questions',
        'about-btn': '/about-model',
        'medical-btn': '/medical-guide',
        'image-analysis-btn': '/image-analysis'
    }
    
    return routes.get(button_id, '/')

if __name__ == '__main__':
    print("🚀 Starting DDI Chatbot Dashboard...")
    print("📱 Open your browser and navigate to: http://127.0.0.1:8050")
    app.run(debug=True, port=8050)
