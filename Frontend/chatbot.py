from dash import dcc, html, Input, Output, State, callback_context
from datetime import datetime
import sys
import os

# Add the current directory to path to allow imports
sys.path.append(os.path.dirname(__file__))

def chatbot_layout():
    return html.Div([
        dcc.Store(id='chat-history-store', data=[]),
        dcc.Store(id='show-history-store', data=False),
        
        html.Div([
            html.Div([
                html.Div([
                    dcc.Link(
                        html.Button('← Back to Home', className='back-button'),
                        href='/',
                        style={'textDecoration': 'none'}
                    )
                ], style={'marginBottom': '20px'}),
                
                html.Div([
                    dcc.Input(
                        id='username-input',
                        type='text',
                        placeholder='User Name',
                        className='username-input'
                    ),
                    html.Button('History', id='history-button', className='top-button', n_clicks=0),
                    html.Button('New Chat', id='new-chat-button', className='top-button', n_clicks=0),
                ], className='top-buttons'),
                
                html.Div([
                    html.Div(id='chat-display', className='chat-display', children=[
                        html.Div("Hey! I'm DDI chatbot. How can I help you?", className='welcome-message')
                    ], style={'flex': '1', 'marginRight': '20px'}),
                    
                    html.Img(src='/assets/Live Chatbot.gif', alt='Live Chatbot', 
                             style={
                                 'width': '150px',
                                 'height': '150px',
                                 'borderRadius': '10px',
                                 'boxShadow': '0 4px 15px rgba(236, 72, 153, 0.2)',
                                 'flexShrink': '0'
                             }),
                ], style={'display': 'flex', 'alignItems': 'flex-start', 'marginBottom': '20px'}),
                
                html.Div([
                    dcc.Input(
                        id='question-input',
                        type='text',
                        placeholder='Type your question here...',
                        className='question-input',
                        debounce=False
                    ),
                    html.Button('Send', id='send-button', className='send-button', n_clicks=0),
                ], className='question-input-container'),
                
            ], className='chat-container')
        ], className='main-container'),
        
        html.Div([
            html.Div([
                html.Div([
                    html.H2('Chat History'),
                    html.Span('×', className='close-button', id='close-history'),
                ], className='history-header'),
                html.Div(id='history-content'),
            ], className='history-content')
        ], id='history-modal', className='history-modal'),
    ])

def register_callbacks(app):
    @app.callback(
        [Output('chat-history-store', 'data', allow_duplicate=True),
         Output('question-input', 'value', allow_duplicate=True)],
        [Input('send-button', 'n_clicks')],
        [State('question-input', 'value'),
         State('chat-history-store', 'data'),
         State('username-input', 'value')],
        prevent_initial_call=True
    )
    def send_question(n_clicks, question, history, username):
        if question and question.strip():
            # Try to import openrouter_client
            try:
                from openrouter_client import generate_chat_response
                from data_store import find_patient_by_name
                
                # If username provided, try to load patient history
                medical_history = None
                try:
                    if username and username.strip():
                        patient = find_patient_by_name(username.strip())
                        if patient:
                            parts = []
                            for key in ('Name','Age','Gender','DiagnosedConditions','Medications','Allergies','PastMedicalHistory','TreatmentPlan'):
                                if key in patient and patient[key]:
                                    parts.append(f"{key}: {patient[key]}")
                            medical_history = '\n'.join(parts)
                except Exception as e:
                    print(f"Error loading patient history: {e}")
                    medical_history = None

                # Call OpenRouter to generate an answer
                try:
                    answer = generate_chat_response(message, history=history or [], medical_history=medical_history)
                except Exception as e:
                    answer = f"I'm having trouble connecting to the AI service. Error: {str(e)}"
                    
            except ImportError as e:
                answer = "AI service is not configured. Please set up OpenRouter API."
                
            new_entry = {
                'question': question,
                'answer': answer,
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            if history is None:
                history = []
            history.append(new_entry)
            return history, ''
        return history, question

    @app.callback(
        Output('chat-display', 'children'),
        [Input('chat-history-store', 'data')]
    )
    def update_chat_display(history):
        if not history:
            return html.Div("Hey! I'm DDI chatbot. How can I help you?", className='welcome-message')
        
        chat_entries = []
        for entry in history:
            chat_entries.append(
                html.Div([
                    html.Div([
                        html.Div('You:', className='question-label'),
                        html.Div(entry['question'])
                    ], className='question-box'),
                    html.Div([
                        html.Div('DDI Chatbot:', className='answer-label'),
                        html.Div(entry['answer'])
                    ], className='answer-box'),
                ], className='chat-entry')
            )
        return chat_entries

    @app.callback(
        Output('chat-history-store', 'data', allow_duplicate=True),
        [Input('new-chat-button', 'n_clicks')],
        prevent_initial_call=True
    )
    def new_chat(n_clicks):
        return []

    @app.callback(
        Output('history-modal', 'className'),
        [Input('history-button', 'n_clicks'),
         Input('close-history', 'n_clicks')],
        [State('history-modal', 'className')],
        prevent_initial_call=True
    )
    def toggle_history(history_clicks, close_clicks, current_class):
        ctx = callback_context
        if not ctx.triggered:
            return current_class
        
        button_id = ctx.triggered[0]['prop_id'].split('.')[0]
        
        if button_id == 'history-button':
            return 'history-modal show'
        elif button_id == 'close-history':
            return 'history-modal'
        
        return current_class

    @app.callback(
        Output('history-content', 'children'),
        [Input('chat-history-store', 'data')]
    )
    def update_history_content(history):
        if not history:
            return html.Div("No chat history yet", style={'textAlign': 'center', 'color': '#999', 'padding': '40px'})
        
        history_entries = []
        for entry in history:
            history_entries.append(
                html.Div([
                    html.Div(entry['timestamp'], className='timestamp'),
                    html.Div([
                        html.Strong('Q: '),
                        html.Span(entry['question'])
                    ], style={'marginBottom': '8px'}),
                    html.Div([
                        html.Strong('A: '),
                        html.Span(entry['answer'])
                    ]),
                ], className='history-entry')
            )
        return history_entries
