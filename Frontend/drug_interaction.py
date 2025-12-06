import dash
from dash import html, dcc, Input, Output, State
import dash_bootstrap_components as dbc
import sys
import os

# Add the current directory to path
sys.path.append(os.path.dirname(__file__))

from openrouter_client import analyze_drug_interaction

# ----------------------------------------------------------
# Layout
# ----------------------------------------------------------
def drug_interaction_layout():
    return html.Div([
        html.Div([
            html.Div([
                dcc.Link(
                    html.Button('← Back to Home', className='back-button'),
                    href='/',
                    style={'textDecoration': 'none'}
                )
            ], style={'marginBottom': '20px'}),
            
            html.H2("Drug–Drug Interaction Checker", 
                   style={'color': '#1a1a1a', 'textAlign': 'center', 'marginBottom': '30px'}),
            
            html.Div([
                html.Div([
                    dbc.Label("Drug 1", style={'color': '#1a1a1a', 'fontWeight': 'bold'}),
                    dbc.Input(
                        id="drug1-input",
                        placeholder="e.g., Atorvastatin",
                        type="text",
                        style={'backgroundColor': 'rgba(59, 130, 246, 0.1)', 'border': '2px solid rgba(59, 130, 246, 0.3)'}
                    ),
                ], style={'marginBottom': '20px'}),
                
                html.Div([
                    dbc.Label("Drug 2", style={'color': '#1a1a1a', 'fontWeight': 'bold'}),
                    dbc.Input(
                        id="drug2-input",
                        placeholder="e.g., Clarithromycin",
                        type="text",
                        style={'backgroundColor': 'rgba(59, 130, 246, 0.1)', 'border': '2px solid rgba(59, 130, 246, 0.3)'}
                    ),
                ], style={'marginBottom': '20px'}),
                
                html.Div([
                    dbc.Button(
                        "Check Interaction",
                        id="drug-interaction-btn",
                        color="primary",
                        className="mt-2",
                        style={'width': '100%', 'padding': '12px', 'fontSize': '16px', 'fontWeight': 'bold'}
                    ),
                ], style={'textAlign': 'center', 'marginBottom': '30px'}),
                
                html.Div(
                    id="drug-interaction-output",
                    className="chat-display",
                    children=[
                        html.Div("Enter two drug names above to check for potential interactions.", 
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
# Register Callbacks
# ----------------------------------------------------------
def register_drug_callbacks(app: dash.Dash):
    @app.callback(
        Output("drug-interaction-output", "children"),
        Input("drug-interaction-btn", "n_clicks"),
        State("drug1-input", "value"),
        State("drug2-input", "value"),
        prevent_initial_call=True,
    )
    def analyze_drug_interaction_callback(n_clicks, drug1, drug2):
        # Validate input
        if not drug1 or not drug2:
            return html.Div([
                html.Div('⚠️ Input Validation', className='question-label'),
                html.Div("Please enter both drug names.", className='answer-box')
            ], className='chat-entry')

        # Call OpenRouter
        try:
            result = analyze_drug_interaction(drug1, drug2)
            
            if not result:
                return html.Div([
                    html.Div('❌ Error', className='question-label'),
                    html.Div("No response received from AI service.", className='answer-box')
                ], className='chat-entry')
            
            return html.Div([
                html.Div(f'Drug Interaction Analysis: {drug1} + {drug2}', className='question-label'),
                html.Div(result, className='answer-box')
            ], className='chat-entry')
            
        except Exception as e:
            return html.Div([
                html.Div('❌ Service Error', className='question-label'),
                html.Div(f"Error analyzing drug interaction: {str(e)}", className='answer-box')
            ], className='chat-entry')
