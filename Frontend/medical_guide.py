import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
import sys
import os

# Add the current directory to path
sys.path.append(os.path.dirname(__file__))

def medical_guide_layout():
    return html.Div([
        html.Div([
            html.Div([
                dcc.Link(
                    html.Button('← Back to Home', className='back-button'),
                    href='/',
                    style={'textDecoration': 'none'}
                )
            ], style={'marginBottom': '20px'}),
            
            html.H2('Medical Guide & Drug Information', 
                   style={'color': '#1a1a1a', 'textAlign': 'center', 'marginBottom': '30px'}),
            
            html.Div([
                html.Div([
                    # Introduction Section
                    html.H3('Comprehensive Drug Information System', 
                           style={'color': '#1a1a1a', 'marginBottom': '15px', 'borderBottom': '2px solid rgba(236, 72, 153, 0.4)', 'paddingBottom': '10px'}),
                    html.P(
                        'Our medical guide provides comprehensive information about drug interactions, side effects, dosages, and safety guidelines. This system helps healthcare professionals and patients make informed decisions about medication use.',
                        style={'fontSize': '16px', 'lineHeight': '1.8', 'marginBottom': '25px', 'color': '#1a1a1a'}
                    ),
                    
                    # Key Features Section
                    html.H3('Key Features', 
                           style={'color': '#1a1a1a', 'marginBottom': '15px', 'borderBottom': '2px solid rgba(236, 72, 153, 0.4)', 'paddingBottom': '10px'}),
                    
                    html.Div([
                        # Feature 1
                        html.Div([
                            html.H4('🔬 Drug-Drug Interaction Analysis', style={'color': '#1a1a1a', 'marginBottom': '10px'}),
                            html.P(
                                'Real-time analysis of potential interactions between multiple medications. Our system checks for contraindications, enhanced effects, and dangerous combinations.',
                                style={'fontSize': '15px', 'lineHeight': '1.6', 'marginBottom': '15px', 'color': '#1a1a1a'}
                            ),
                        ], style={
                            'backgroundColor': 'rgba(59, 130, 246, 0.1)',
                            'padding': '20px',
                            'borderRadius': '8px',
                            'marginBottom': '20px',
                            'border': '2px solid rgba(59, 130, 246, 0.3)'
                        }),
                        
                        # Feature 2
                        html.Div([
                            html.H4('🍎 Food-Drug Interaction Checker', style={'color': '#1a1a1a', 'marginBottom': '10px'}),
                            html.P(
                                'Comprehensive database of food-drug interactions including grapefruit effects, alcohol interactions, and dietary considerations for optimal medication efficacy.',
                                style={'fontSize': '15px', 'lineHeight': '1.6', 'marginBottom': '15px', 'color': '#1a1a1a'}
                            ),
                        ], style={
                            'backgroundColor': 'rgba(236, 72, 153, 0.1)',
                            'padding': '20px',
                            'borderRadius': '8px',
                            'marginBottom': '20px',
                            'border': '2px solid rgba(236, 72, 153, 0.3)'
                        }),
                        
                        # Feature 3
                        html.Div([
                            html.H4('📋 Patient History Integration', style={'color': '#1a1a1a', 'marginBottom': '10px'}),
                            html.P(
                                'Integration with patient medical history to provide personalized recommendations based on existing conditions, allergies, and current medications.',
                                style={'fontSize': '15px', 'lineHeight': '1.6', 'marginBottom': '15px', 'color': '#1a1a1a'}
                            ),
                        ], style={
                            'backgroundColor': 'rgba(59, 130, 246, 0.1)',
                            'padding': '20px',
                            'borderRadius': '8px',
                            'marginBottom': '20px',
                            'border': '2px solid rgba(59, 130, 246, 0.3)'
                        }),
                        
                        # Feature 4
                        html.Div([
                            html.H4('🤖 AI-Powered Chat Assistant', style={'color': '#1a1a1a', 'marginBottom': '10px'}),
                            html.P(
                                'Intelligent chatbot that can answer medication questions, provide dosage information, and offer safety guidelines using advanced natural language processing.',
                                style={'fontSize': '15px', 'lineHeight': '1.6', 'marginBottom': '15px', 'color': '#1a1a1a'}
                            ),
                        ], style={
                            'backgroundColor': 'rgba(236, 72, 153, 0.1)',
                            'padding': '20px',
                            'borderRadius': '8px',
                            'marginBottom': '20px',
                            'border': '2px solid rgba(236, 72, 153, 0.3)'
                        }),
                    ]),
                    
                    # Safety Guidelines Section
                    html.H3('Safety Guidelines', 
                           style={'color': '#1a1a1a', 'marginBottom': '15px', 'borderBottom': '2px solid rgba(236, 72, 153, 0.4)', 'paddingBottom': '10px'}),
                    
                    html.Div([
                        html.Ol([
                            html.Li('Always consult with healthcare professionals before starting new medications', style={'marginBottom': '10px', 'color': '#1a1a1a'}),
                            html.Li('Inform your doctor about all medications, supplements, and herbal remedies you take', style={'marginBottom': '10px', 'color': '#1a1a1a'}),
                            html.Li('Read medication labels and follow dosage instructions carefully', style={'marginBottom': '10px', 'color': '#1a1a1a'}),
                            html.Li('Store medications properly and check expiration dates regularly', style={'marginBottom': '10px', 'color': '#1a1a1a'}),
                            html.Li('Report any unusual side effects to your healthcare provider immediately', style={'marginBottom': '10px', 'color': '#1a1a1a'}),
                        ], style={'fontSize': '16px', 'lineHeight': '1.8', 'marginBottom': '25px', 'color': '#1a1a1a'})
                    ]),
                    
                    # Common Drug Categories
                    html.H3('Common Drug Categories Covered', 
                           style={'color': '#1a1a1a', 'marginBottom': '15px', 'borderBottom': '2px solid rgba(236, 72, 153, 0.4)', 'paddingBottom': '10px'}),
                    
                    html.Div([
                        html.Div([
                            html.Strong('Cardiovascular:', style={'color': '#1a1a1a'}),
                            html.Span(' Statins, Beta-blockers, ACE inhibitors, Anticoagulants', style={'marginLeft': '10px', 'color': '#1a1a1a'})
                        ], style={'marginBottom': '10px', 'padding': '8px', 'backgroundColor': 'rgba(59, 130, 246, 0.05)', 'borderRadius': '5px'}),
                        
                        html.Div([
                            html.Strong('Pain Management:', style={'color': '#1a1a1a'}),
                            html.Span(' NSAIDs, Opioids, Acetaminophen, Muscle relaxants', style={'marginLeft': '10px', 'color': '#1a1a1a'})
                        ], style={'marginBottom': '10px', 'padding': '8px', 'backgroundColor': 'rgba(236, 72, 153, 0.05)', 'borderRadius': '5px'}),
                        
                        html.Div([
                            html.Strong('Antibiotics:', style={'color': '#1a1a1a'}),
                            html.Span(' Penicillins, Cephalosporins, Fluoroquinolones, Macrolides', style={'marginLeft': '10px', 'color': '#1a1a1a'})
                        ], style={'marginBottom': '10px', 'padding': '8px', 'backgroundColor': 'rgba(59, 130, 246, 0.05)', 'borderRadius': '5px'}),
                        
                        html.Div([
                            html.Strong('Mental Health:', style={'color': '#1a1a1a'}),
                            html.Span(' SSRIs, Benzodiazepines, Antipsychotics, Mood stabilizers', style={'marginLeft': '10px', 'color': '#1a1a1a'})
                        ], style={'marginBottom': '10px', 'padding': '8px', 'backgroundColor': 'rgba(236, 72, 153, 0.05)', 'borderRadius': '5px'}),
                    ], style={'marginBottom': '25px'}),
                    
                    # Emergency Information
                    html.Div([
                        html.H3('⚠️ Emergency Information', style={'color': '#dc3545', 'marginBottom': '15px'}),
                        html.P(
                            'If you experience severe allergic reactions, difficulty breathing, chest pain, or other serious symptoms after taking medication, seek emergency medical attention immediately.',
                            style={'fontSize': '16px', 'lineHeight': '1.6', 'marginBottom': '15px', 'color': '#1a1a1a', 'fontWeight': 'bold'}
                        ),
                        html.P(
                            'Emergency Contact: Call your local emergency services or poison control center.',
                            style={'fontSize': '15px', 'lineHeight': '1.6', 'marginBottom': '15px', 'color': '#1a1a1a'}
                        ),
                    ], style={
                        'backgroundColor': 'rgba(220, 53, 69, 0.1)',
                        'padding': '20px',
                        'borderRadius': '8px',
                        'border': '2px solid rgba(220, 53, 69, 0.3)',
                        'marginBottom': '25px'
                    }),
                    
                    # Disclaimer
                    html.Div([
                        html.H4('Important Disclaimer', style={'color': '#1a1a1a', 'marginBottom': '10px'}),
                        html.P(
                            'This medical guide is for informational purposes only and should not replace professional medical advice. Always consult with qualified healthcare providers for medical decisions, diagnosis, and treatment.',
                            style={'fontSize': '14px', 'lineHeight': '1.6', 'margin': 0, 'color': '#666', 'fontStyle': 'italic'}
                        ),
                    ], style={
                        'backgroundColor': 'rgba(108, 117, 125, 0.1)',
                        'padding': '15px',
                        'borderRadius': '8px',
                        'border': '2px solid rgba(108, 117, 125, 0.3)',
                        'marginTop': '30px'
                    }),
                    
                ], style={'padding': '30px'}),
            ], style={
                'maxWidth': '1000px',
                'margin': '0 auto',
                'background': 'rgba(59, 130, 246, 0.15)',
                'backdropFilter': 'blur(15px)',
                'border': '2px solid rgba(59, 130, 246, 0.3)',
                'borderRadius': '10px',
                'minHeight': '500px',
                'overflowY': 'auto',
                'boxShadow': '0 8px 32px rgba(59, 130, 246, 0.2)'
            }),
            
        ], className='main-container')
    ])

def register_guide_callbacks(app):
    # No callbacks needed for this page as it's read-only
    pass
