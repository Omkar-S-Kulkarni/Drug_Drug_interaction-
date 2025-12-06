import dash
from dash import html, dcc, Input, Output, State
import dash_bootstrap_components as dbc
import sys
import os

# Add the current directory to path
sys.path.append(os.path.dirname(__file__))

from openrouter_client import analyze_food_interaction

# ----------------------------------------------------------
# Layout
# ----------------------------------------------------------
def food_interaction_layout():
    return html.Div([
        html.Div([
            html.Div([
                dcc.Link(
                    html.Button('← Back to Home', className='back-button'),
                    href='/',
                    style={'textDecoration': 'none'}
                )
            ], style={'marginBottom': '20px'}),
            
            html.H2("Food–Drug Interaction Checker", 
                   style={'color': '#1a1a1a', 'textAlign': 'center', 'marginBottom': '30px'}),
            
            html.Div([
                html.Div([
                    dbc.Label("Food Item", style={'color': '#1a1a1a', 'fontWeight': 'bold'}),
                    dbc.Input(
                        id="food-input",
                        placeholder="e.g., Grapefruit, Coffee, Alcohol",
                        type="text",
                        style={'backgroundColor': 'rgba(59, 130, 246, 0.1)', 'border': '2px solid rgba(59, 130, 246, 0.3)'}
                    ),
                ], style={'marginBottom': '20px'}),
                
                html.Div([
                    dbc.Label("Drug Name", style={'color': '#1a1a1a', 'fontWeight': 'bold'}),
                    dbc.Input(
                        id="drug-input",
                        placeholder="e.g., Atorvastatin, Paracetamol",
                        type="text",
                        style={'backgroundColor': 'rgba(59, 130, 246, 0.1)', 'border': '2px solid rgba(59, 130, 246, 0.3)'}
                    ),
                ], style={'marginBottom': '20px'}),
                
                html.Div([
                    dbc.Button(
                        "Check Interaction",
                        id="food-drug-btn",
                        color="primary",
                        className="mt-2",
                        style={'width': '100%', 'padding': '12px', 'fontSize': '16px', 'fontWeight': 'bold'}
                    ),
                ], style={'textAlign': 'center', 'marginBottom': '30px'}),
                
                html.Div(
                    id="food-output",
                    className="chat-display",
                    children=[
                        html.Div("Enter a food item and drug name above to check for potential interactions.", 
                                className='welcome-message')
                    ],
                    style={"minHeight": "200px", "padding": "20px"}
                ),
            ], style={
                'maxWidth': '800px',
                'margin': '0 auto',
                'background': 'rgba(59, 130, 246, 0.15)',
                'backdropFilter': 'blur(15px)',
                'border': '2px solid rgba(59, 130, 246, 0.3)',
                'borderRadius': '10px',
                'padding': '40px',
                'boxShadow': '0 8px 32px rgba(59, 130, 246, 0.2)'
            }),
        ], className='main-container')
    ])

# ----------------------------------------------------------
# Callback
# ----------------------------------------------------------
def register_food_callbacks(app: dash.Dash):
    @app.callback(
        Output("food-output", "children"),
        Input("food-drug-btn", "n_clicks"),
        State("food-input", "value"),
        State("drug-input", "value"),
        prevent_initial_call=True,
    )
    def analyze_interaction(n_clicks, food, drug):
        # Input validation
        if not food or not drug:
            return html.Div([
                html.Div('⚠️ Input Validation', className='question-label'),
                html.Div("Please enter both food item and drug name.", className='answer-box')
            ], className='chat-entry')

        # Call OpenRouter interaction analysis
        try:
            result = analyze_food_interaction(food, drug)
            
            if not result:
                return html.Div([
                    html.Div('❌ Error', className='question-label'),
                    html.Div("No response received from AI service.", className='answer-box')
                ], className='chat-entry')
            
            return html.Div([
                html.Div(f'Food-Drug Interaction Analysis: {food} + {drug}', className='question-label'),
                html.Div(result, className='answer-box')
            ], className='chat-entry')
            
        except Exception as e:
            return html.Div([
                html.Div('❌ Service Error', className='question-label'),
                html.Div(f"Error analyzing food-drug interaction: {str(e)}", className='answer-box')
            ], className='chat-entry')
