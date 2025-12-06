from dash import dcc, html

def about_model_layout():
    return html.Div([
        html.Div([
            html.Div([
                # Back button
                html.Div([
                    dcc.Link(
                        html.Button('← Back to Home', className='back-button'),
                        href='/',
                        style={'textDecoration': 'none'}
                    )
                ], style={'marginBottom': '20px'}),
                
                # Page Title
                html.H2('About Our Model', 
                       style={'color': '#1a1a1a', 'textAlign': 'center', 'marginBottom': '30px'}),
                
                # Main Content Area
                html.Div([
                    html.Div([
                        # ============================================
                        # ADD YOUR MODEL INFORMATION CONTENT BELOW
                        # ============================================
                        
                        # Section 1: Model Overview
                        html.H3('Model Overview', 
                               style={'color': '#1a1a1a', 'marginBottom': '15px', 'borderBottom': '2px solid rgba(236, 72, 153, 0.4)', 'paddingBottom': '10px'}),
                        html.P(
                            'ADD YOUR MODEL OVERVIEW HERE. Describe what your model does, its purpose, and key capabilities.',
                            style={'fontSize': '16px', 'lineHeight': '1.8', 'marginBottom': '25px', 'color': '#1a1a1a'}
                        ),
                        
                        # Section 2: Architecture
                        html.H3('Model Architecture', 
                               style={'color': '#1a1a1a', 'marginBottom': '15px', 'borderBottom': '2px solid rgba(236, 72, 153, 0.4)', 'paddingBottom': '10px'}),
                        html.P(
                            'ADD DESCRIPTION OF YOUR MODEL ARCHITECTURE HERE. Explain the neural network structure, layers, etc.',
                            style={'fontSize': '16px', 'lineHeight': '1.8', 'marginBottom': '15px', 'color': '#1a1a1a'}
                        ),
                        html.Ul([
                            html.Li('Architecture Detail 1: ADD DESCRIPTION', style={'marginBottom': '10px', 'color': '#1a1a1a'}),
                            html.Li('Architecture Detail 2: ADD DESCRIPTION', style={'marginBottom': '10px', 'color': '#1a1a1a'}),
                            html.Li('Architecture Detail 3: ADD DESCRIPTION', style={'marginBottom': '10px', 'color': '#1a1a1a'}),
                        ], style={'fontSize': '16px', 'lineHeight': '1.8', 'marginBottom': '25px', 'color': '#1a1a1a'}),
                        
                        # Section 3: Training Process
                        html.H3('Training Process', 
                               style={'color': '#1a1a1a', 'marginBottom': '15px', 'borderBottom': '2px solid rgba(236, 72, 153, 0.4)', 'paddingBottom': '10px'}),
                        html.P(
                            'ADD DETAILS ABOUT YOUR TRAINING PROCESS HERE. Include dataset size, training duration, hyperparameters, etc.',
                            style={'fontSize': '16px', 'lineHeight': '1.8', 'marginBottom': '25px', 'color': '#1a1a1a'}
                        ),
                        
                        # Section 4: Dataset Information
                        html.H3('Dataset', 
                               style={'color': '#1a1a1a', 'marginBottom': '15px', 'borderBottom': '2px solid rgba(236, 72, 153, 0.4)', 'paddingBottom': '10px'}),
                        html.P(
                            'ADD INFORMATION ABOUT YOUR DATASET HERE. Describe the data sources, size, preprocessing steps, etc.',
                            style={'fontSize': '16px', 'lineHeight': '1.8', 'marginBottom': '25px', 'color': '#1a1a1a'}
                        ),
                        
                        # Section 5: Results - Graph 1
                        html.H3('Training Results', 
                               style={'color': '#1a1a1a', 'marginBottom': '15px', 'borderBottom': '2px solid rgba(236, 72, 153, 0.4)', 'paddingBottom': '10px'}),
                        html.P(
                            'ADD DESCRIPTION OF YOUR TRAINING RESULTS HERE.',
                            style={'fontSize': '16px', 'lineHeight': '1.8', 'marginBottom': '15px', 'color': '#1a1a1a'}
                        ),
                        
                        # Graph 1: Training Loss/Accuracy
                        html.Div([
                            html.H4('Training Loss and Accuracy', style={'color': '#1a1a1a', 'marginBottom': '15px', 'textAlign': 'center'}),
                            # ADD YOUR GRAPH/IMAGE HERE
                            # Option 1: If you have an image file in assets folder:
                            # html.Img(src='/assets/training_loss_graph.png', 
                            #          style={'width': '100%', 'maxWidth': '700px', 'display': 'block', 'margin': '0 auto'}),
                            
                            # Option 2: Placeholder for now
                            html.Div(
                                'ADD YOUR TRAINING LOSS/ACCURACY GRAPH HERE (Place image in /assets folder and uncomment the html.Img line above)',
                                style={
                                    'width': '100%',
                                    'height': '300px',
                                    'backgroundColor': 'rgba(59, 130, 246, 0.1)',
                                    'backdropFilter': 'blur(10px)',
                                    'display': 'flex',
                                    'alignItems': 'center',
                                    'justifyContent': 'center',
                                    'border': '2px dashed rgba(59, 130, 246, 0.3)',
                                    'borderRadius': '8px',
                                    'color': '#1a1a1a',
                                    'textAlign': 'center',
                                    'padding': '20px'
                                }
                            ),
                            html.P(
                                'ADD EXPLANATION OF THIS GRAPH HERE.',
                                style={'fontSize': '14px', 'color': '#666', 'marginTop': '10px', 'textAlign': 'center', 'fontStyle': 'italic'}
                            ),
                        ], style={'marginBottom': '30px'}),
                        
                        # Section 6: Performance Metrics
                        html.H3('Performance Metrics', 
                               style={'color': '#1a1a1a', 'marginBottom': '15px', 'borderBottom': '2px solid rgba(236, 72, 153, 0.4)', 'paddingBottom': '10px'}),
                        html.P(
                            'ADD DESCRIPTION OF YOUR PERFORMANCE METRICS HERE.',
                            style={'fontSize': '16px', 'lineHeight': '1.8', 'marginBottom': '15px', 'color': '#1a1a1a'}
                        ),
                        
                        # Metrics Table/Box
                        html.Div([
                            html.Div([
                                html.Div([
                                    html.Strong('Accuracy:', style={'fontSize': '16px', 'color': '#1a1a1a'}),
                                    html.Span(' ADD YOUR ACCURACY VALUE', style={'fontSize': '16px', 'marginLeft': '10px', 'color': '#1a1a1a'})
                                ], style={'marginBottom': '10px'}),
                                html.Div([
                                    html.Strong('Precision:', style={'fontSize': '16px', 'color': '#1a1a1a'}),
                                    html.Span(' ADD YOUR PRECISION VALUE', style={'fontSize': '16px', 'marginLeft': '10px', 'color': '#1a1a1a'})
                                ], style={'marginBottom': '10px'}),
                                html.Div([
                                    html.Strong('Recall:', style={'fontSize': '16px', 'color': '#1a1a1a'}),
                                    html.Span(' ADD YOUR RECALL VALUE', style={'fontSize': '16px', 'marginLeft': '10px', 'color': '#1a1a1a'})
                                ], style={'marginBottom': '10px'}),
                                html.Div([
                                    html.Strong('F1-Score:', style={'fontSize': '16px', 'color': '#1a1a1a'}),
                                    html.Span(' ADD YOUR F1-SCORE VALUE', style={'fontSize': '16px', 'marginLeft': '10px', 'color': '#1a1a1a'})
                                ], style={'marginBottom': '10px'}),
                                # Add more metrics as needed
                            ], style={'padding': '20px'})
                        ], style={
                            'backgroundColor': 'rgba(236, 72, 153, 0.1)',
                            'backdropFilter': 'blur(10px)',
                            'borderRadius': '8px',
                            'border': '2px solid rgba(236, 72, 153, 0.3)',
                            'marginBottom': '30px',
                            'boxShadow': '0 4px 15px rgba(236, 72, 153, 0.15)'
                        }),
                        
                        # Graph 2: Confusion Matrix or ROC Curve
                        html.Div([
                            html.H4('Confusion Matrix / ROC Curve', style={'color': '#1a1a1a', 'marginBottom': '15px', 'textAlign': 'center'}),
                            # ADD YOUR GRAPH/IMAGE HERE
                            # html.Img(src='/assets/confusion_matrix.png', 
                            #          style={'width': '100%', 'maxWidth': '600px', 'display': 'block', 'margin': '0 auto'}),
                            
                            html.Div(
                                'ADD YOUR CONFUSION MATRIX OR ROC CURVE GRAPH HERE (Place image in /assets folder)',
                                style={
                                    'width': '100%',
                                    'height': '300px',
                                    'backgroundColor': 'rgba(59, 130, 246, 0.1)',
                                    'backdropFilter': 'blur(10px)',
                                    'display': 'flex',
                                    'alignItems': 'center',
                                    'justifyContent': 'center',
                                    'border': '2px dashed rgba(59, 130, 246, 0.3)',
                                    'borderRadius': '8px',
                                    'color': '#1a1a1a',
                                    'textAlign': 'center',
                                    'padding': '20px'
                                }
                            ),
                            html.P(
                                'ADD EXPLANATION OF THIS GRAPH HERE.',
                                style={'fontSize': '14px', 'color': '#666', 'marginTop': '10px', 'textAlign': 'center', 'fontStyle': 'italic'}
                            ),
                        ], style={'marginBottom': '30px'}),
                        
                        # Graph 3: Additional Results Graph
                        html.Div([
                            html.H4('Additional Results', style={'color': '#1a1a1a', 'marginBottom': '15px', 'textAlign': 'center'}),
                            # ADD YOUR GRAPH/IMAGE HERE
                            # html.Img(src='/assets/additional_results.png', 
                            #          style={'width': '100%', 'maxWidth': '700px', 'display': 'block', 'margin': '0 auto'}),
                            
                            html.Div(
                                'ADD ANOTHER RESULTS GRAPH HERE (e.g., validation metrics, comparison charts)',
                                style={
                                    'width': '100%',
                                    'height': '300px',
                                    'backgroundColor': 'rgba(59, 130, 246, 0.1)',
                                    'backdropFilter': 'blur(10px)',
                                    'display': 'flex',
                                    'alignItems': 'center',
                                    'justifyContent': 'center',
                                    'border': '2px dashed rgba(59, 130, 246, 0.3)',
                                    'borderRadius': '8px',
                                    'color': '#1a1a1a',
                                    'textAlign': 'center',
                                    'padding': '20px'
                                }
                            ),
                            html.P(
                                'ADD EXPLANATION OF THIS GRAPH HERE.',
                                style={'fontSize': '14px', 'color': '#666', 'marginTop': '10px', 'textAlign': 'center', 'fontStyle': 'italic'}
                            ),
                        ], style={'marginBottom': '30px'}),
                        
                        # Section 7: Key Findings
                        html.H3('Key Findings', 
                               style={'color': '#1a1a1a', 'marginBottom': '15px', 'borderBottom': '2px solid rgba(236, 72, 153, 0.4)', 'paddingBottom': '10px'}),
                        html.Ol([
                            html.Li('Key Finding 1: ADD YOUR FINDING', style={'marginBottom': '10px', 'color': '#1a1a1a'}),
                            html.Li('Key Finding 2: ADD YOUR FINDING', style={'marginBottom': '10px', 'color': '#1a1a1a'}),
                            html.Li('Key Finding 3: ADD YOUR FINDING', style={'marginBottom': '10px', 'color': '#1a1a1a'}),
                        ], style={'fontSize': '16px', 'lineHeight': '1.8', 'marginBottom': '25px', 'color': '#1a1a1a'}),
                        
                        # Section 8: Limitations
                        html.H3('Limitations', 
                               style={'color': '#1a1a1a', 'marginBottom': '15px', 'borderBottom': '2px solid rgba(236, 72, 153, 0.4)', 'paddingBottom': '10px'}),
                        html.P(
                            'ADD DISCUSSION OF MODEL LIMITATIONS HERE.',
                            style={'fontSize': '16px', 'lineHeight': '1.8', 'marginBottom': '25px', 'color': '#1a1a1a'}
                        ),
                        
                        # Section 9: Future Work
                        html.H3('Future Work', 
                               style={'color': '#1a1a1a', 'marginBottom': '15px', 'borderBottom': '2px solid rgba(236, 72, 153, 0.4)', 'paddingBottom': '10px'}),
                        html.P(
                            'ADD YOUR PLANS FOR FUTURE IMPROVEMENTS HERE.',
                            style={'fontSize': '16px', 'lineHeight': '1.8', 'marginBottom': '25px', 'color': '#1a1a1a'}
                        ),
                        
                        # ADD MORE SECTIONS AS NEEDED
                        
                        # Summary/Conclusion Box
                        html.Div([
                            html.H4('Summary', style={'color': '#1a1a1a', 'marginBottom': '10px'}),
                            html.P(
                                'ADD YOUR SUMMARY/CONCLUSION HERE.',
                                style={'fontSize': '15px', 'lineHeight': '1.6', 'margin': 0, 'color': '#1a1a1a'}
                            ),
                        ], style={
                            'backgroundColor': 'rgba(236, 72, 153, 0.1)',
                            'backdropFilter': 'blur(10px)',
                            'padding': '20px',
                            'borderRadius': '8px',
                            'border': '2px solid rgba(236, 72, 153, 0.3)',
                            'marginTop': '30px',
                            'boxShadow': '0 4px 15px rgba(236, 72, 153, 0.15)'
                        }),
                        
                        # ============================================
                        # END OF CONTENT SECTION
                        # ============================================
                        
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
                
            ], style={'padding': '40px'})
        ], className='main-container'),
    ])

def register_about_callbacks(app):
    # No callbacks needed for this page as it's read-only
    pass


# ============================================
# INSTRUCTIONS FOR ADDING IMAGES/GRAPHS:
# ============================================
# 
# To add your graph images:
# 1. Create an 'assets' folder in your project directory (same level as app.py)
# 2. Place your image files in the assets folder (e.g., training_loss_graph.png, confusion_matrix.png)
# 3. In the code above, uncomment the html.Img lines and update the src path
# 4. Remove or comment out the placeholder Div elements
#
# Example:
# html.Img(src='/assets/your_graph_name.png', 
#          style={'width': '100%', 'maxWidth': '700px', 'display': 'block', 'margin': '0 auto'})
#
# Supported image formats: PNG, JPG, JPEG, GIF, SVG
# ============================================
