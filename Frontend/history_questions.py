from dash import dcc, html, Input, Output, State, callback_context
from datetime import datetime
import sys
import os

# Add the current directory to path
sys.path.append(os.path.dirname(__file__))

def history_questions_layout():
    return html.Div([
        dcc.Store(id='medical-history-store', data=''),
        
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
                        placeholder='Enter Patient Name',
                        className='username-input'
                    ),
                    html.Button('Load Medical History', id='load-history-button', className='top-button', n_clicks=0),
                    html.Button('Clear Chat', id='clear-chat-button', className='top-button', n_clicks=0),
                ], className='top-buttons'),
                
                html.Div([
                    html.Div(id='history-answer-display', className='chat-display', children=[
                        html.Div("Enter a patient name above and ask questions about their medical history.", className='welcome-message')
                    ], style={'flex': '1', 'marginRight': '20px'}),
                    
                    html.Img(src='/assets/Live Chatbot.gif', alt='Medical History Assistant', 
                             style={
                                 'width': '150px',
                                 'height': '150px',
                                 'borderRadius': '10px',
                                 'boxShadow': '0 4px 15px rgba(236, 72, 153, 0.2)',
                                 'flexShrink': '0'
                             }),
                ], style={'display': 'flex', 'alignItems': 'flex-start', 'marginBottom': '20px'}),
                
                html.Div([
                    dcc.Textarea(
                        id='history-question-input',
                        placeholder='Type your medical history question here...\nExample: "What medications is this patient taking?" or "Are there any drug interactions I should be aware of?"',
                        className='question-input',
                        style={
                            'width': '100%',
                            'height': '100px',
                            'resize': 'none',
                            'fontSize': '16px',
                            'padding': '15px'
                        }
                    ),
                ], style={'flex': '1', 'marginBottom': '20px'}),
                
                html.Div([
                    html.Button('Submit Question', 
                              id='submit-history-question',
                              className='send-button',
                              n_clicks=0,
                              style={'width': '100%'}),
                ], className='question-input-container'),
                
            ], className='chat-container')
        ], className='main-container'),
        
        # Medical History Modal
        html.Div(id='medical-history-modal', className='history-modal', style={'display': 'none'}, children=[
            html.Div([
                html.Div([
                    html.H2('Medical History Details'),
                    html.Span('×', className='close-button', id='close-medical-history'),
                ], className='history-header'),
                html.Div(id='medical-history-details', children='Loading...'),
            ], className='history-content')
        ]),
    ])

def register_history_callbacks(app):
    @app.callback(
        Output('history-answer-display', 'children'),
        [Input('submit-history-question', 'n_clicks'),
         Input('load-history-button', 'n_clicks')],
        [State('history-question-input', 'value'),
         State('username-input', 'value'),
         State('medical-history-store', 'data')],
        prevent_initial_call=True
    )
    def process_history_question(submit_clicks, load_clicks, question, username, stored_history):
        ctx = callback_context
        
        if not ctx.triggered:
            return html.Div("Enter a patient name above and ask questions about their medical history.", className='welcome-message')
        
        button_id = ctx.triggered[0]['prop_id'].split('.')[0]
        
        # Handle Load History button
        if button_id == 'load-history-button':
            if not username or not username.strip():
                return html.Div([
                    html.Div('⚠️ Please enter a patient name first.', className='question-box'),
                    html.Div('Example names to try: John Doe, Jane Smith, Robert Johnson', className='answer-box')
                ], className='chat-entry')
            
            try:
                from data_store import find_patient_by_name
                patient = find_patient_by_name(username.strip())
                
                if patient:
                    # Store patient data
                    history_text = ""
                    for key in ['Name', 'Age', 'Gender', 'DiagnosedConditions', 'Medications', 
                                'Allergies', 'PastMedicalHistory', 'TreatmentPlan']:
                        if key in patient and patient[key]:
                            history_text += f"{key}: {patient[key]}\n"
                    
                    # Display patient info
                    display_text = f"✅ Patient Found: {patient.get('Name', 'Unknown')}\n\n"
                    for key, value in patient.items():
                        if value:
                            display_text += f"**{key}**: {value}\n"
                    
                    return html.Div([
                        html.Div('System: Patient information loaded', className='question-label'),
                        html.Div(display_text, className='answer-box')
                    ], className='chat-entry')
                else:
                    return html.Div([
                        html.Div('System: Patient search', className='question-label'),
                        html.Div(f"❌ No patient found with name: '{username}'\n\nTry: John Doe, Jane Smith, or check the dataset file.", className='answer-box')
                    ], className='chat-entry')
                    
            except ImportError as e:
                return html.Div([
                    html.Div('System: Error', className='question-label'),
                    html.Div(f"❌ Error loading patient data: {str(e)}", className='answer-box')
                ], className='chat-entry')
        
        # Handle Submit Question button
        elif button_id == 'submit-history-question':
            if not question or not question.strip():
                return html.Div([
                    html.Div('You:', className='question-label'),
                    html.Div('(No question entered)', className='question-box'),
                    html.Div('DDI Chatbot:', className='answer-label'),
                    html.Div('Please enter a question first.', className='answer-box')
                ], className='chat-entry')
            
            if not username or not username.strip():
                return html.Div([
                    html.Div('You:', className='question-label'),
                    html.Div(question, className='question-box'),
                    html.Div('DDI Chatbot:', className='answer-label'),
                    html.Div('⚠️ Please enter a patient name first to load their medical history.', className='answer-box')
                ], className='chat-entry')
            
            try:
                from openrouter_client import generate_chat_response
                from data_store import find_patient_by_name
                
                # Load patient data
                patient = find_patient_by_name(username.strip())
                medical_history = ""
                
                if patient:
                    for key in ['Name', 'Age', 'Gender', 'DiagnosedConditions', 'Medications', 
                                'Allergies', 'PastMedicalHistory', 'TreatmentPlan']:
                        if key in patient and patient[key]:
                            medical_history += f"{key}: {patient[key]}\n"
                
                # Generate response
                answer = generate_chat_response(
                    message=question,
                    medical_history=medical_history
                )
                
                return html.Div([
                    html.Div('You:', className='question-label'),
                    html.Div(question, className='question-box'),
                    html.Div('DDI Chatbot:', className='answer-label'),
                    html.Div(answer, className='answer-box')
                ], className='chat-entry')
                
            except ImportError as e:
                return html.Div([
                    html.Div('You:', className='question-label'),
                    html.Div(question, className='question-box'),
                    html.Div('DDI Chatbot:', className='answer-label'),
                    html.Div(f"❌ AI service not configured. Error: {str(e)}", className='answer-box')
                ], className='chat-entry')
            except Exception as e:
                return html.Div([
                    html.Div('You:', className='question-label'),
                    html.Div(question, className='question-box'),
                    html.Div('DDI Chatbot:', className='answer-label'),
                    html.Div(f"❌ Error processing question: {str(e)}", className='answer-box')
                ], className='chat-entry')
        
        return html.Div("Enter a patient name above and ask questions about their medical history.", className='welcome-message')

    @app.callback(
        [Output('medical-history-modal', 'style'),
         Output('medical-history-details', 'children')],
        [Input('username-input', 'value'),
         Input('close-medical-history', 'n_clicks')],
        prevent_initial_call=True
    )
    def toggle_medical_history(username, close_clicks):
        ctx = callback_context
        
        if not ctx.triggered:
            return {'display': 'none'}, 'Loading...'
        
        button_id = ctx.triggered[0]['prop_id'].split('.')[0]
        
        if button_id == 'close-medical-history':
            return {'display': 'none'}, 'Loading...'
        
        # When username changes, show modal with patient info
        if username and username.strip():
            try:
                from data_store import find_patient_by_name
                patient = find_patient_by_name(username.strip())
                
                if patient:
                    details = []
                    for key, value in patient.items():
                        if value:
                            details.append(html.Div([
                                html.Strong(f"{key}: ", style={'color': '#1a1a1a'}),
                                html.Span(str(value), style={'color': '#1a1a1a'})
                            ], style={'marginBottom': '10px', 'padding': '8px', 
                                     'backgroundColor': 'rgba(59, 130, 246, 0.1)',
                                     'borderRadius': '5px'}))
                    
                    return {'display': 'flex', 'justifyContent': 'center', 'alignItems': 'center'}, details
                else:
                    return {'display': 'flex', 'justifyContent': 'center', 'alignItems': 'center'}, [
                        html.Div(f"❌ No patient found with name: '{username}'", 
                                style={'color': '#1a1a1a', 'textAlign': 'center', 'padding': '20px'})
                    ]
            except Exception as e:
                return {'display': 'flex', 'justifyContent': 'center', 'alignItems': 'center'}, [
                    html.Div(f"❌ Error loading patient data: {str(e)}", 
                            style={'color': '#1a1a1a', 'textAlign': 'center', 'padding': '20px'})
                ]
        
        return {'display': 'none'}, 'Loading...'

    @app.callback(
        Output('history-answer-display', 'children', allow_duplicate=True),
        [Input('clear-chat-button', 'n_clicks')],
        prevent_initial_call=True
    )
    def clear_chat(n_clicks):
        return html.Div("Chat cleared. Enter a patient name and ask a new question.", className='welcome-message')
