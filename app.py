from flask import Flask, render_template, request, jsonify, send_file
import os
import tempfile
from werkzeug.utils import secure_filename
import google.generativeai as genai
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from docx import Document
import io
import logging

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max file size

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

ALLOWED_EXTENSIONS = {'mp3', 'wav', 'm4a', 'ogg', 'flac', 'aac', 'mpeg', 'mpg'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def create_pdf(transcription_text):
    """Create PDF from transcription text"""
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    
    # Set up the page
    margin = inch
    text_width = width - 2 * margin
    text_height = height - 2 * margin
    
    # Title
    p.setFont("Helvetica-Bold", 16)
    p.drawString(margin, height - margin, "Transcription Audio")
    
    # Content
    p.setFont("Helvetica", 12)
    y_position = height - margin - 30
    
    # Split text into lines that fit the page width
    lines = []
    words = transcription_text.split()
    current_line = []
    
    for word in words:
        current_line.append(word)
        test_line = ' '.join(current_line)
        if p.stringWidth(test_line, "Helvetica", 12) > text_width:
            current_line.pop()
            lines.append(' '.join(current_line))
            current_line = [word]
    lines.append(' '.join(current_line))
    
    # Write lines to PDF
    for line in lines:
        if y_position < margin + 20:  # New page if needed
            p.showPage()
            y_position = height - margin
            p.setFont("Helvetica", 12)
        
        p.drawString(margin, y_position, line)
        y_position -= 15
    
    p.save()
    buffer.seek(0)
    return buffer

def create_docx(transcription_text):
    """Create Word document from transcription text"""
    doc = Document()
    
    # Add title
    title = doc.add_heading('Transcription Audio', 0)
    
    # Add transcription text
    doc.add_paragraph(transcription_text)
    
    # Save to buffer
    buffer = io.BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/transcribe', methods=['POST'])
def transcribe():
    try:
        # Check if API key is provided
        api_key = request.form.get('api_key')
        if not api_key:
            return jsonify({'error': 'Clé API Google Gemini requise'}), 400
        
        # Configure Gemini API key
        genai.configure(api_key=api_key)
        
        # Check if file is uploaded
        if 'audio_file' not in request.files:
            return jsonify({'error': 'Aucun fichier audio uploadé'}), 400
        
        file = request.files['audio_file']
        if file.filename == '':
            return jsonify({'error': 'Aucun fichier sélectionné'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Format de fichier non supporté. Formats supportés: mp3, wav, m4a, ogg, flac, aac'}), 400
        
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as temp_file:
            file.save(temp_file.name)
            temp_filename = temp_file.name
        
        try:
            # Transcribe audio using Google Gemini
            logger.info(f"Starting transcription of {file.filename}")
            
            # Upload audio file to Gemini
            model = genai.GenerativeModel('gemini-2.5-flash')
            
            with open(temp_filename, 'rb') as audio_file:
                audio_data = audio_file.read()
            
            # Create a prompt for transcription
            prompt = "Transcris cet audio en français. Retourne uniquement le texte transcrit sans aucun commentaire."
            
            response = model.generate_content([
                prompt,
                {"mime_type": "audio/mpeg", "data": audio_data}
            ])
            
            transcription_text = response.text.strip()
            logger.info("Transcription completed successfully")
            
            # Create PDF and Word documents
            pdf_buffer = create_pdf(transcription_text)
            docx_buffer = create_docx(transcription_text)
            
            # Save files temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as pdf_file:
                pdf_file.write(pdf_buffer.getvalue())
                pdf_filename = pdf_file.name
            
            with tempfile.NamedTemporaryFile(delete=False, suffix='.docx') as docx_file:
                docx_file.write(docx_buffer.getvalue())
                docx_filename = docx_file.name
            
            return jsonify({
                'success': True,
                'transcription': transcription_text,
                'pdf_ready': True,
                'pdf_filename': os.path.basename(pdf_filename),
                'docx_ready': True,
                'docx_filename': os.path.basename(docx_filename)
            })
            
        except Exception as e:
            logger.error(f"Transcription error: {str(e)}")
            return jsonify({'error': f'Erreur lors de la transcription: {str(e)}'}), 500
        
        finally:
            # Clean up temporary audio file
            if os.path.exists(temp_filename):
                os.unlink(temp_filename)
    
    except Exception as e:
        logger.error(f"General error: {str(e)}")
        return jsonify({'error': f'Erreur serveur: {str(e)}'}), 500

@app.route('/download/<filename>')
def download_file(filename):
    try:
        # Find the file in temp directory
        temp_dir = tempfile.gettempdir()
        file_path = os.path.join(temp_dir, filename)
        
        if os.path.exists(file_path):
            # Determine download name based on file extension
            if filename.endswith('.pdf'):
                download_name = 'transcription.pdf'
            elif filename.endswith('.docx'):
                download_name = 'transcription.docx'
            else:
                download_name = filename
            
            return send_file(file_path, as_attachment=True, download_name=download_name)
        else:
            return jsonify({'error': 'Fichier non trouvé'}), 404
    
    except Exception as e:
        return jsonify({'error': f'Erreur lors du téléchargement: {str(e)}'}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
