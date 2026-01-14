import sys
import os
import logging

# Add the project root to sys.path so we can import app.py
# This is necessary because this file is deep in netlify/functions/
root_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
sys.path.append(root_path)

# Configure logging to see errors in Netlify logs
logging.basicConfig(level=logging.INFO)

try:
    from app import app
    import serverless_wsgi

    def handler(event, context):
        return serverless_wsgi.handle_request(app, event, context)
        
except ImportError as e:
    logging.error(f"Import Error: {e}")
    # Fallback response if imports fail (helps debugging)
    def handler(event, context):
        return {
            'statusCode': 500,
            'body': f'Import Error: {str(e)} -- sys.path: {sys.path}'
        }
except Exception as e:
    logging.error(f"Setup Error: {e}")
    def handler(event, context):
        return {
            'statusCode': 500,
            'body': f'Setup Error: {str(e)}'
        }
