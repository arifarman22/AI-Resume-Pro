import os
import logging
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv
from ai.generator import AIGenerator
from ai.deepseek_generator import DeepSeekGenerator
from ai.gemini_generator import GeminiGenerator
from config import Config

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__, static_folder='static', template_folder='templates')
app.config.from_object(Config)
app.secret_key = app.config['SECRET_KEY']

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('app.log')
    ]
)
logger = logging.getLogger(__name__)

# Initialize AI Generators
generators = {}
try:
    for provider in app.config['AI_PROVIDER_ORDER']:
        try:
            if provider == 'deepseek' and app.config['DEEPSEEK_API_KEY']:
                generators['deepseek'] = DeepSeekGenerator(app.config['DEEPSEEK_API_KEY'])
                logger.info(f"Initialized DeepSeek generator")
            elif provider == 'gemini' and app.config['GEMINI_API_KEY']:
                generators['gemini'] = GeminiGenerator(app.config['GEMINI_API_KEY'])
                logger.info(f"Initialized Gemini generator")
            elif provider == 'openai' and app.config['OPENAI_API_KEY']:
                generators['openai'] = AIGenerator(app.config['OPENAI_API_KEY'])
                logger.info(f"Initialized OpenAI generator")
        except Exception as e:
            logger.warning(f"Failed to initialize {provider}: {str(e)}")
            
    if not generators:
        raise Exception("No available AI providers")
        
except Exception as e:
    logger.error(f"AI initialization failed: {str(e)}")
    generators = None

@app.route('/')
def index():
    try:
        return render_template('index.html')
    except Exception as e:
        logger.error(f"Error rendering index template: {str(e)}")
        flash("Failed to load the page. Please try again.", "danger")
        return render_template('error.html', error_message=str(e))

@app.route('/generate', methods=['POST'])
def generate():
    if not generators or not isinstance(generators, dict):
        flash("AI services are currently unavailable", "danger")
        return redirect(url_for('index'))

    try:
        form_data = {
            'name': request.form.get('name', '').strip(),
            'role': request.form.get('role', '').strip(),
            'skills': request.form.get('skills', '').strip(),
            'experience': request.form.get('experience', '').strip(),
            'education': request.form.get('education', '').strip(),
            'company': request.form.get('company', '').strip(),
            'motivation': request.form.get('motivation', '').strip(),
            'experience_years': request.form.get('experience_years', '0-2')
        }

        # Validate required fields
        if not all([form_data['name'], form_data['role'], form_data['skills']]):
            flash("Name, Role, and Skills are required fields", "warning")
            return redirect(url_for('index'))

        # Try each available generator
        last_error = None
        for provider_name, generator in generators.items():
            try:
                resume = generator.generate_resume(**form_data)
                cover_letter = generator.generate_cover_letter(**form_data)
                
                if resume and cover_letter:
                    logger.info(f"Successfully generated documents using {provider_name}")
                    return render_template('result.html',
                                        resume=resume,
                                        cover_letter=cover_letter,
                                        user_data=form_data,
                                        provider_used=provider_name)
            except Exception as e:
                last_error = e
                logger.warning(f"{provider_name} failed: {str(e)}")
                continue

        raise last_error if last_error else Exception("All providers failed")

    except Exception as e:
        logger.error(f"Generation failed: {str(e)}", exc_info=True)
        flash("We encountered an error generating your documents. Please try again.", "danger")
        return render_template('error.html', error_message=str(e))

@app.route('/health')
def health_check():
    """Endpoint to verify server is running"""
    return {
        "status": "running",
        "ai_providers": list(generators.keys()) if generators else [],
        "ai_ready": bool(generators),
        "debug_mode": app.debug
    }, 200

def print_startup_message():
    """Print server startup information"""
    print("\n" + "="*50)
    print(f"{' Flask Server Startup Info ':=^50}")
    print(f"• Debug Mode: {'ON' if app.debug else 'OFF'}")
    print(f"• Static Folder: {Path(app.static_folder).resolve()}")
    print(f"• Templates Folder: {Path(app.template_folder).resolve()}")
    print(f"• Available AI Providers: {list(generators.keys()) if generators else 'NONE'}")
    print(f"• Access URLs:")
    print(f"  - Local: http://127.0.0.1:{app.config.get('PORT', 5000)}")
    print(f"  - Network: http://{os.getenv('HOST', '0.0.0.0')}:{app.config.get('PORT', 5000)}")
    print(f"  - Health Check: http://127.0.0.1:{app.config.get('PORT', 5000)}/health")
    print("="*50 + "\n")

if __name__ == '__main__':
    print_startup_message()
    app.run(
        host=os.getenv('HOST', '0.0.0.0'),
        port=int(os.getenv('PORT', 5000)),
        debug=os.getenv('FLASK_DEBUG', 'False') == 'True'
    )