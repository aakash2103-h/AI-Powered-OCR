# # from flask import Flask, render_template, request, send_file, redirect, url_for, flash
# # from PIL import Image, ImageEnhance
# # from paddleocr import PPStructure, PaddleOCR
# # import google.generativeai as genai
# # import pandas as pd
# # from deep_translator import GoogleTranslator
# # from io import BytesIO
# # import re
# # import os
# # import time
# # import uuid
# # import docx
# # from fpdf import FPDF

# # app = Flask(__name__)
# # app.config['UPLOAD_FOLDER'] = 'uploads'
# # app.secret_key = 'manuscript_secret_key'

# # os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# # os.makedirs('results', exist_ok=True)

# # # Initialize OCR engines
# # ocr_engine = PaddleOCR(use_angle_cls=True, lang='en', use_gpu=False)


# # genai.configure(api_key='AIzaSyCxCJoOU1A5JPDAwtmpt5nr-Q97jTqLNzg')  

# # # Available languages for translation
# # LANGUAGES = {
# #     'en': 'English',
# #     'hi': 'Hindi',
# #     'ta': 'Tamil',
# #     'te': 'Telugu',
# #     'ml': 'Malayalam',
# #     'kn': 'Kannada',
# #     'bn': 'Bengali',
# #     'fr': 'French',
# #     'es': 'Spanish',
# #     'de': 'German'
# # }

# # def enhance_image(image_path):
# #     """Enhance image for better OCR results"""
# #     original_image = Image.open(image_path)
# #     gray_image = original_image.convert('L')
    
# #     # Enhance contrast
# #     contrast_enhancer = ImageEnhance.Contrast(gray_image)
# #     contrast_img = contrast_enhancer.enhance(2.5)
    
# #     # Enhance sharpness
# #     sharpness_enhancer = ImageEnhance.Sharpness(contrast_img)
# #     enhanced_image = sharpness_enhancer.enhance(2.0)
    
# #     # Save enhanced image
# #     enhanced_path = image_path.replace('.', '_enhanced.')
# #     enhanced_image.save(enhanced_path)
    
# #     return enhanced_path

# # def extract_text_with_gemini(image_path):
# #     """Extract text from manuscript image using Gemini API"""
# #     img = Image.open(image_path)
# #     model = genai.GenerativeModel(model_name="gemini-1.5-flash")
    
# #     response = model.generate_content([
# #         img,
# #         """
# #         Extract all text from this old English manuscript image.
        
# #         Instructions:
# #         1. Carefully identify and transcribe all visible text in the image.
# #         2. Maintain the original spelling, punctuation, and capitalization.
# #         3. Preserve paragraph breaks where visible.
# #         4. If words are unclear, make your best guess and mark with [?].
# #         5. If text is completely illegible in some areas, indicate with [illegible].
# #         6. Focus on accuracy rather than modernizing the language.
# #         7. Present the output as plain text without any additional commentary.
        
# #         Remember, this is a historical document, so accuracy in transcription is essential.
# #         """
# #     ])
    
# #     return response.text

# # def translate_text(text, target_lang):
# #     """Translate text to target language"""
# #     if target_lang == 'en':  # No translation needed for English
# #         return text
        
# #     try:
# #         translator = GoogleTranslator(source='en', target=target_lang)
# #         # Split text into chunks to handle translator limitations
# #         chunks = [text[i:i+4500] for i in range(0, len(text), 4500)]
# #         translated_chunks = [translator.translate(chunk) for chunk in chunks]
# #         return ''.join(translated_chunks)
# #     except Exception as e:
# #         print(f"Translation error: {str(e)}")
# #         return text + "\n\n[Translation failed]"

# # def save_as_text(text, filename):
# #     """Save text to a file"""
# #     with open(filename, 'w', encoding='utf-8') as f:
# #         f.write(text)
# #     return filename

# # def save_as_pdf(text, filename):
# #     """Save text as PDF"""
# #     pdf = FPDF()
# #     pdf.add_page()
# #     pdf.set_auto_page_break(auto=True, margin=15)
    
# #     # Add unicode font for supporting multiple languages
# #     pdf.add_font('DejaVu', '', 'DejaVuSansCondensed.ttf', uni=True)
# #     pdf.set_font('DejaVu', '', 12)
    
# #     # Split text into lines and write to PDF
# #     for line in text.split('\n'):
# #         pdf.multi_cell(0, 10, line)
    
# #     pdf.output(filename)
# #     return filename

# # def save_as_docx(text, filename):
# #     """Save text as DOCX"""
# #     doc = docx.Document()
    
# #     # Add text paragraphs
# #     for paragraph in text.split('\n'):
# #         if paragraph:
# #             doc.add_paragraph(paragraph)
    
# #     doc.save(filename)
# #     return filename

# # @app.route("/", methods=["GET", "POST"])
# # def home():
# #     if request.method == "POST":
# #         if 'manuscript_image' not in request.files:
# #             flash('No file part', 'error')
# #             return redirect(request.url)
            
# #         file = request.files['manuscript_image']
        
# #         if file.filename == '':
# #             flash('No selected file', 'error')
# #             return redirect(request.url)
        
# #         if file:
# #             # Generate unique filename and save uploaded file
# #             unique_id = str(uuid.uuid4())
# #             filename = f"{unique_id}_{file.filename}"
# #             filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
# #             file.save(filepath)
            
# #             try:
# #                 # Enhance image for better OCR results
# #                 enhanced_path = enhance_image(filepath)
                
# #                 # Extract text using Gemini API
# #                 extracted_text = extract_text_with_gemini(enhanced_path)
                
# #                 # Return results with various options
# #                 return render_template(
# #                     "result.html",
# #                     extracted_text=extracted_text,
# #                     original_image=filename,
# #                     enhanced_image=os.path.basename(enhanced_path),
# #                     file_id=unique_id,
# #                     languages=LANGUAGES
# #                 )
            
# #             except Exception as e:
# #                 flash(f"Error processing image: {str(e)}", 'error')
# #                 return redirect(request.url)
    
# #     return render_template("index.html")

# # @app.route("/translate", methods=["POST"])
# # def translate():
# #     """Handle translation request"""
# #     text = request.form.get('text', '')
# #     target_lang = request.form.get('language', 'en')
# #     file_id = request.form.get('file_id', '')
    
# #     translated_text = translate_text(text, target_lang)
    
# #     return render_template(
# #         "result.html",
# #         extracted_text=text,
# #         translated_text=translated_text,
# #         translation_language=LANGUAGES.get(target_lang, 'Unknown'),
# #         original_image=request.form.get('original_image', ''),
# #         enhanced_image=request.form.get('enhanced_image', ''),
# #         file_id=file_id,
# #         languages=LANGUAGES
# #     )

# # @app.route("/download", methods=["POST"])
# # def download():
# #     """Handle download request"""
# #     text = request.form.get('text', '')
# #     file_format = request.form.get('format', 'txt')
# #     file_id = request.form.get('file_id', str(uuid.uuid4()))
# #     is_translated = request.form.get('is_translated', 'false')
    
# #     # Determine file prefix (original or translated)
# #     prefix = 'translated' if is_translated == 'true' else 'original'
    
# #     # Create file based on requested format
# #     if file_format == 'txt':
# #         filename = f"results/{file_id}_{prefix}.txt"
# #         save_as_text(text, filename)
# #         mimetype = 'text/plain'
# #     elif file_format == 'pdf':
# #         filename = f"results/{file_id}_{prefix}.pdf"
# #         save_as_pdf(text, filename)
# #         mimetype = 'application/pdf'
# #     elif file_format == 'docx':
# #         filename = f"results/{file_id}_{prefix}.docx"
# #         save_as_docx(text, filename)
# #         mimetype = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
# #     else:
# #         flash('Invalid format requested', 'error')
# #         return redirect(url_for('home'))
    
# #     # Send file to user
# #     return send_file(
# #         filename,
# #         as_attachment=True,
# #         download_name=os.path.basename(filename),
# #         mimetype=mimetype
# #     )

# # @app.route('/uploads/<filename>')
# # def uploaded_file(filename):
# #     """Serve uploaded files"""
# #     return send_file(os.path.join(app.config['UPLOAD_FOLDER'], filename))

# # if __name__ == "__main__":
# #     app.run(debug=True)
# # from flask import Flask, render_template, request, send_file, redirect, url_for, flash
# # from PIL import Image, ImageEnhance
# # from paddleocr import PPStructure, PaddleOCR
# # import google.generativeai as genai
# # import pandas as pd
# # from deep_translator import GoogleTranslator
# # from io import BytesIO
# # import re
# # import os
# # import time
# # import uuid
# # import docx
# # from fpdf import FPDF

# # app = Flask(__name__)
# # app.config['UPLOAD_FOLDER'] = 'uploads'
# # app.secret_key = 'manuscript_secret_key'

# # os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# # os.makedirs('results', exist_ok=True)

# # # Initialize OCR engines
# # ocr_engine = PaddleOCR(use_angle_cls=True, lang='en', use_gpu=False)

# # # Configure Google Generative AI
# # genai.configure(api_key='AIzaSyCxCJoOU1A5JPDAwtmpt5nr-Q97jTqLNzg')

# # # Available languages for translation
# # LANGUAGES = {
# #     'en': 'English',
# #     'hi': 'Hindi',
# #     'ta': 'Tamil',
# #     'te': 'Telugu',
# #     'ml': 'Malayalam',
# #     'kn': 'Kannada',
# #     'bn': 'Bengali',
# #     'fr': 'French',
# #     'es': 'Spanish',
# #     'de': 'German'
# # }

# # def enhance_image(image_path):
# #     """Enhance image for better OCR results"""
# #     original_image = Image.open(image_path)
# #     gray_image = original_image.convert('L')
    
# #     # Enhance contrast
# #     contrast_enhancer = ImageEnhance.Contrast(gray_image)
# #     contrast_img = contrast_enhancer.enhance(2.5)
    
# #     # Enhance sharpness
# #     sharpness_enhancer = ImageEnhance.Sharpness(contrast_img)
# #     enhanced_image = sharpness_enhancer.enhance(2.0)
    
# #     # Save enhanced image
# #     enhanced_path = image_path.replace('.', '_enhanced.')
# #     enhanced_image.save(enhanced_path)
    
# #     return enhanced_path

# # def extract_text_with_gemini(image_path):
# #     """Extract text from manuscript image using Gemini API"""
# #     img = Image.open(image_path)
# #     model = genai.GenerativeModel(model_name="gemini-1.5-flash")
    
# #     response = model.generate_content([
# #         img,
# #         """
# #         Extract all text from this old English manuscript image.
        
# #         Instructions:
# #         1. Carefully identify and transcribe all visible text in the image.
# #         2. Maintain the original spelling, punctuation, and capitalization.
# #         3. Preserve paragraph breaks where visible.
# #         4. If words are unclear, make your best guess and mark with [?].
# #         5. If text is completely illegible in some areas, indicate with [illegible].
# #         6. Focus on accuracy rather than modernizing the language.
# #         7. Present the output as plain text without any additional commentary.
        
# #         Remember, this is a historical document, so accuracy in transcription is essential.
# #         """
# #     ])
    
# #     return response.text

# # def translate_text(text, target_lang):
# #     """Translate text to target language"""
# #     if target_lang == 'en':  # No translation needed for English
# #         return text
    
# #     try:
# #         # Make sure text is not empty
# #         if not text or text.strip() == "":
# #             return "[No text to translate]"
        
# #         # Use deep_translator library for translation
# #         translator = GoogleTranslator(source='auto', target=target_lang)
        
# #         # Handle long texts by splitting into smaller chunks
# #         # (Google Translator has character limits)
# #         max_chunk_size = 4000  # Google's limit is around 5000
# #         chunks = []
        
# #         for i in range(0, len(text), max_chunk_size):
# #             chunk = text[i:i + max_chunk_size]
# #             chunks.append(chunk)
        
# #         translated_chunks = []
# #         for chunk in chunks:
# #             try:
# #                 translated_chunk = translator.translate(chunk)
# #                 translated_chunks.append(translated_chunk)
# #             except Exception as chunk_error:
# #                 print(f"Error translating chunk: {str(chunk_error)}")
# #                 translated_chunks.append(f"[Translation error: {str(chunk_error)}]")
        
# #         return ''.join(translated_chunks)
    
# #     except Exception as e:
# #         print(f"Translation error: {str(e)}")
# #         return f"{text}\n\n[Translation failed: {str(e)}]"

# # def save_as_text(text, filename):
# #     """Save text to a file"""
# #     with open(filename, 'w', encoding='utf-8') as f:
# #         f.write(text)
# #     return filename

# # def save_as_pdf(text, filename):
# #     """Save text as PDF"""
# #     pdf = FPDF()
# #     pdf.add_page()
# #     pdf.set_auto_page_break(auto=True, margin=15)
    
# #     # Use a standard font that comes with FPDF to avoid font issues
# #     pdf.set_font('Arial', '', 12)
    
# #     # Handle encoding issues by replacing problematic characters
# #     safe_text = text.encode('latin-1', 'replace').decode('latin-1')
    
# #     # Split text into lines and write to PDF
# #     for line in safe_text.split('\n'):
# #         pdf.multi_cell(0, 10, line)
    
# #     pdf.output(filename)
# #     return filename

# # def save_as_docx(text, filename):
# #     """Save text as DOCX"""
# #     doc = docx.Document()
    
# #     # Add text paragraphs
# #     for paragraph in text.split('\n'):
# #         if paragraph:
# #             doc.add_paragraph(paragraph)
    
# #     doc.save(filename)
# #     return filename

# # @app.route("/", methods=["GET", "POST"])
# # def home():
# #     if request.method == "POST":
# #         if 'manuscript_image' not in request.files:
# #             flash('No file part', 'error')
# #             return redirect(request.url)
            
# #         file = request.files['manuscript_image']
        
# #         if file.filename == '':
# #             flash('No selected file', 'error')
# #             return redirect(request.url)
        
# #         if file:
# #             # Generate unique filename and save uploaded file
# #             unique_id = str(uuid.uuid4())
# #             filename = f"{unique_id}_{file.filename}"
# #             filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
# #             file.save(filepath)
            
# #             try:
# #                 # Enhance image for better OCR results
# #                 enhanced_path = enhance_image(filepath)
                
# #                 # Extract text using Gemini API
# #                 extracted_text = extract_text_with_gemini(enhanced_path)
                
# #                 # Return results with various options
# #                 return render_template(
# #                     "result.html",
# #                     extracted_text=extracted_text,
# #                     original_image=filename,
# #                     enhanced_image=os.path.basename(enhanced_path),
# #                     file_id=unique_id,
# #                     languages=LANGUAGES
# #                 )
            
# #             except Exception as e:
# #                 flash(f"Error processing image: {str(e)}", 'error')
# #                 return redirect(request.url)
    
# #     return render_template("index.html")

# # @app.route("/translate", methods=["POST"])
# # def translate():
# #     """Handle translation request"""
# #     text = request.form.get('text', '')
# #     target_lang = request.form.get('language', 'en')
# #     file_id = request.form.get('file_id', '')
# #     original_image = request.form.get('original_image', '')
# #     enhanced_image = request.form.get('enhanced_image', '')
    
# #     # Log translation request details for debugging
# #     print(f"Translation requested: {len(text)} chars to language {target_lang}")
    
# #     # Perform translation
# #     translated_text = translate_text(text, target_lang)
    
# #     # Log translation result
# #     print(f"Translation completed: {len(translated_text)} chars")
    
# #     return render_template(
# #         "result.html",
# #         extracted_text=text,
# #         translated_text=translated_text,
# #         translation_language=LANGUAGES.get(target_lang, 'Unknown'),
# #         original_image=original_image,
# #         enhanced_image=enhanced_image,
# #         file_id=file_id,
# #         languages=LANGUAGES
# #     )

# # @app.route("/download", methods=["POST"])
# # def download():
# #     """Handle download request"""
# #     text = request.form.get('text', '')
# #     file_format = request.form.get('format', 'txt')
# #     file_id = request.form.get('file_id', str(uuid.uuid4()))
# #     is_translated = request.form.get('is_translated', 'false')
    
# #     # Determine file prefix (original or translated)
# #     prefix = 'translated' if is_translated == 'true' else 'original'
    
# #     # Create file based on requested format
# #     if file_format == 'txt':
# #         filename = f"results/{file_id}_{prefix}.txt"
# #         save_as_text(text, filename)
# #         mimetype = 'text/plain'
# #     elif file_format == 'pdf':
# #         filename = f"results/{file_id}_{prefix}.pdf"
# #         save_as_pdf(text, filename)
# #         mimetype = 'application/pdf'
# #     elif file_format == 'docx':
# #         filename = f"results/{file_id}_{prefix}.docx"
# #         save_as_docx(text, filename)
# #         mimetype = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
# #     else:
# #         flash('Invalid format requested', 'error')
# #         return redirect(url_for('home'))
    
# #     # Send file to user
# #     return send_file(
# #         filename,
# #         as_attachment=True,
# #         download_name=os.path.basename(filename),
# #         mimetype=mimetype
# #     )

# # @app.route('/uploads/<filename>')
# # def uploaded_file(filename):
# #     """Serve uploaded files"""
# #     return send_file(os.path.join(app.config['UPLOAD_FOLDER'], filename))

# # if __name__ == "__main__":
# #     app.run(debug=True)
# from flask import Flask, render_template, request, send_file, redirect, url_for, flash
# from PIL import Image, ImageEnhance
# from paddleocr import PPStructure, PaddleOCR
# import google.generativeai as genai
# import pandas as pd
# from deep_translator import GoogleTranslator
# from io import BytesIO
# import re
# import os
# import time
# import uuid
# import docx
# from fpdf import FPDF

# app = Flask(__name__)
# app.config['UPLOAD_FOLDER'] = 'uploads'
# app.secret_key = 'manuscript_secret_key'

# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# os.makedirs('results', exist_ok=True)

# # Initialize OCR engines
# ocr_engine = PaddleOCR(use_angle_cls=True, lang='en', use_gpu=False)

# # Configure Google Generative AI
# genai.configure(api_key='AIzaSyCxCJoOU1A5JPDAwtmpt5nr-Q97jTqLNzg')

# # Available languages for translation
# LANGUAGES = {
#     'en': 'English',
#     'hi': 'Hindi',
#     'ta': 'Tamil',
#     'te': 'Telugu',
#     'ml': 'Malayalam',
#     'kn': 'Kannada',
#     'bn': 'Bengali',
#     'fr': 'French',
#     'es': 'Spanish',
#     'de': 'German'
# }

# def enhance_image(image_path):
#     """Enhance image for better OCR results"""
#     original_image = Image.open(image_path)
#     gray_image = original_image.convert('L')
    
#     # Enhance contrast
#     contrast_enhancer = ImageEnhance.Contrast(gray_image)
#     contrast_img = contrast_enhancer.enhance(2.5)
    
#     # Enhance sharpness
#     sharpness_enhancer = ImageEnhance.Sharpness(contrast_img)
#     enhanced_image = sharpness_enhancer.enhance(2.0)
    
#     # Save enhanced image
#     enhanced_path = image_path.replace('.', '_enhanced.')
#     enhanced_image.save(enhanced_path)
    
#     return enhanced_path

# def extract_text_with_gemini(image_path):
#     """Extract text from manuscript image using Gemini API"""
#     img = Image.open(image_path)
#     model = genai.GenerativeModel(model_name="gemini-1.5-flash")
    
#     response = model.generate_content([
#         img,
#         """
#         Extract all text from this old English manuscript image.
        
#         Instructions:
#         1. Carefully identify and transcribe all visible text in the image.
#         2. Maintain the original spelling, punctuation, and capitalization.
#         3. Preserve paragraph breaks where visible.
#         4. If words are unclear, make your best guess and mark with [?].
#         5. If text is completely illegible in some areas, indicate with [illegible].
#         6. Focus on accuracy rather than modernizing the language.
#         7. Present the output as plain text without any additional commentary.
        
#         Remember, this is a historical document, so accuracy in transcription is essential.
#         """
#     ])
    
#     return response.text

# def convert_to_modern_english(old_english_text):
#     """Convert Old/Ancient English text to Modern English using Gemini"""
#     try:
#         if not old_english_text or old_english_text.strip() == "":
#             return "[No text to convert]"
        
#         model = genai.GenerativeModel(model_name="gemini-1.5-flash")
        
#         response = model.generate_content([
#             """
#             Convert the following old/ancient English text into modern English. Maintain the meaning and spirit 
#             of the original text, but make it understandable to a modern English speaker. Preserve paragraph 
#             structure and formatting. Keep proper nouns, place names, and key terminology intact where possible:
            
#             """,
#             old_english_text
#         ])
        
#         return response.text
#     except Exception as e:
#         print(f"Modern English conversion error: {str(e)}")
#         return f"{old_english_text}\n\n[Modernization failed: {str(e)}]"

# def translate_text(text, target_lang):
#     """Translate text to target language"""
#     if target_lang == 'en':  # No translation needed for English
#         return text
    
#     try:
#         # Make sure text is not empty
#         if not text or text.strip() == "":
#             return "[No text to translate]"
        
#         # Use deep_translator library for translation
#         translator = GoogleTranslator(source='en', target=target_lang)
        
#         # Handle long texts by splitting into smaller chunks
#         # (Google Translator has character limits)
#         max_chunk_size = 4000  # Google's limit is around 5000
#         chunks = []
        
#         for i in range(0, len(text), max_chunk_size):
#             chunk = text[i:i + max_chunk_size]
#             chunks.append(chunk)
        
#         translated_chunks = []
#         for chunk in chunks:
#             try:
#                 translated_chunk = translator.translate(chunk)
#                 translated_chunks.append(translated_chunk)
#             except Exception as chunk_error:
#                 print(f"Error translating chunk: {str(chunk_error)}")
#                 translated_chunks.append(f"[Translation error: {str(chunk_error)}]")
        
#         return ''.join(translated_chunks)
    
#     except Exception as e:
#         print(f"Translation error: {str(e)}")
#         return f"{text}\n\n[Translation failed: {str(e)}]"

# # def save_as_text(text, filename):
# #     """Save text to a file"""
# #     with open(filename, 'w', encoding='utf-8') as f:
# #         f.write(text)
# #     return filename

# # def save_as_pdf(text, filename):
# #     """Save text as PDF"""
# #     pdf = FPDF()
# #     pdf.add_page()
# #     pdf.set_auto_page_break(auto=True, margin=15)
    
# #     # Use a standard font that comes with FPDF to avoid font issues
# #     pdf.set_font('Arial', '', 12)
    
# #     # Handle encoding issues by replacing problematic characters
# #     safe_text = text.encode('latin-1', 'replace').decode('latin-1')
    
# #     # Split text into lines and write to PDF
# #     for line in safe_text.split('\n'):
# #         pdf.multi_cell(0, 10, line)
    
# #     pdf.output(filename)
# #     return filename

# # def save_as_docx(text, filename):
# #     """Save text as DOCX"""
# #     doc = docx.Document()
    
# #     # Add text paragraphs
# #     for paragraph in text.split('\n'):
# #         if paragraph:
# #             doc.add_paragraph(paragraph)
    
# #     doc.save(filename)
# #     return filename
# def save_as_text(text, filename):
#     """Save text to a file with UTF-8 encoding to support all languages"""
#     with open(filename, 'w', encoding='utf-8') as f:
#         f.write(text)
#     return filename

# def save_as_pdf(text, filename):
#     """
#     Save text as PDF with proper Unicode support for all languages
#     Using FPDF2 which has better unicode support than FPDF
#     """
#     try:
#         # Try to use FPDF2 which has better Unicode support
#         from fpdf import FPDF
        
#         class UnicodePDF(FPDF):
#             def header(self):
#                 pass
            
#             def footer(self):
#                 self.set_y(-15)
#                 self.set_font('NotoSans', '', 8)
#                 self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')
        
#         pdf = UnicodePDF()
#         pdf.set_auto_page_break(auto=True, margin=15)
        
#         # Add a Unicode font (must be installed on the system)
#         # First try to use Google's Noto fonts which support many languages
#         try:
#             pdf.add_font('NotoSans', '', 'NotoSans-Regular.ttf', uni=True)
#             pdf.set_font('NotoSans', '', 12)
#         except:
#             # Fallback to the built-in fonts with limited language support
#             pdf.set_font('Arial', '', 12)
#             print("Warning: NotoSans font not found, using Arial with limited language support")
        
#         pdf.add_page()
        
#         # Split text into lines and write to PDF
#         # Convert line breaks to spaces to avoid encoding issues
#         for paragraph in text.split('\n'):
#             if paragraph.strip():
#                 pdf.multi_cell(0, 10, paragraph)
#                 pdf.ln(5)  # Line break between paragraphs
        
#         pdf.output(filename)
#         return filename
    
#     except Exception as e:
#         print(f"Error creating PDF: {str(e)}")
        
#         # Fallback to a simpler PDF creation method
#         from reportlab.pdfgen import canvas
#         from reportlab.lib.pagesizes import letter
#         from reportlab.pdfbase import pdfmetrics
#         from reportlab.pdfbase.ttfonts import TTFont
#         from reportlab.lib.styles import getSampleStyleSheet
#         from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer
#         from reportlab.lib.units import inch
        
#         try:
#             # Try to register a Unicode font
#             try:
#                 pdfmetrics.registerFont(TTFont('NotoSans', 'NotoSans-Regular.ttf'))
#                 font_name = 'NotoSans'
#             except:
#                 # Use a default font if Noto Sans is not available
#                 font_name = 'Helvetica'
            
#             doc = SimpleDocTemplate(filename, pagesize=letter)
#             styles = getSampleStyleSheet()
#             story = []
            
#             # Create style with the appropriate font
#             style = styles['Normal']
#             style.fontName = font_name
            
#             # Add each paragraph to the document
#             for paragraph in text.split('\n'):
#                 if paragraph.strip():
#                     p = Paragraph(paragraph, style)
#                     story.append(p)
#                     story.append(Spacer(1, 0.2 * inch))
            
#             doc.build(story)
#             return filename
        
#         except Exception as fallback_error:
#             print(f"Fallback PDF creation also failed: {str(fallback_error)}")
            
#             # Last resort - create a basic text file
#             return save_as_text(text, filename.replace('.pdf', '.txt'))

# def save_as_docx(text, filename):
#     """Save text as DOCX with proper Unicode support for all languages"""
#     try:
#         from docx import Document
#         from docx.shared import Pt
        
#         doc = Document()
        
#         # Try to set a font that supports multiple languages
#         style = doc.styles['Normal']
#         try:
#             style.font.name = 'Noto Sans'
#         except:
#             # Fallback to a common font
#             style.font.name = 'Arial'
#         style.font.size = Pt(12)
        
#         # Add text paragraphs
#         for paragraph in text.split('\n'):
#             if paragraph.strip():
#                 doc.add_paragraph(paragraph)
        
#         doc.save(filename)
#         return filename
    
#     except Exception as e:
#         print(f"Error creating DOCX: {str(e)}")
#         # Fallback to text file if DOCX creation fails
#         return save_as_text(text, filename.replace('.docx', '.txt'))
# @app.route("/", methods=["GET", "POST"])
# def home():
#     if request.method == "POST":
#         if 'manuscript_image' not in request.files:
#             flash('No file part', 'error')
#             return redirect(request.url)
            
#         file = request.files['manuscript_image']
        
#         if file.filename == '':
#             flash('No selected file', 'error')
#             return redirect(request.url)
        
#         if file:
#             # Generate unique filename and save uploaded file
#             unique_id = str(uuid.uuid4())
#             filename = f"{unique_id}_{file.filename}"
#             filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#             file.save(filepath)
            
#             try:
#                 # Enhance image for better OCR results
#                 enhanced_path = enhance_image(filepath)
                
#                 # Extract text using Gemini API
#                 extracted_text = extract_text_with_gemini(enhanced_path)
                
#                 # Convert to modern English
#                 modern_text = convert_to_modern_english(extracted_text)
                
#                 # Return results with various options
#                 return render_template(
#                     "result.html",
#                     extracted_text=extracted_text,
#                     modern_text=modern_text,
#                     original_image=filename,
#                     enhanced_image=os.path.basename(enhanced_path),
#                     file_id=unique_id,
#                     languages=LANGUAGES
#                 )
            
#             except Exception as e:
#                 flash(f"Error processing image: {str(e)}", 'error')
#                 return redirect(request.url)
    
#     return render_template("index.html")

# @app.route("/translate", methods=["POST"])
# def translate():
#     """Handle translation request"""
#     text = request.form.get('text', '')  # This will be the modern English text
#     original_text = request.form.get('original_text', '')  # Original text extraction
#     target_lang = request.form.get('language', 'en')
#     file_id = request.form.get('file_id', '')
#     original_image = request.form.get('original_image', '')
#     enhanced_image = request.form.get('enhanced_image', '')
    
#     # Log translation request details for debugging
#     print(f"Translation requested: {len(text)} chars to language {target_lang}")
    
#     # Perform translation
#     translated_text = translate_text(text, target_lang)
    
#     # Log translation result
#     print(f"Translation completed: {len(translated_text)} chars")
    
#     return render_template(
#         "result.html",
#         extracted_text=original_text,
#         modern_text=text,
#         translated_text=translated_text,
#         translation_language=LANGUAGES.get(target_lang, 'Unknown'),
#         original_image=original_image,
#         enhanced_image=enhanced_image,
#         file_id=file_id,
#         languages=LANGUAGES
#     )

# @app.route("/download", methods=["POST"])
# def download():
#     """Handle download request"""
#     text = request.form.get('text', '')
#     file_format = request.form.get('format', 'txt')
#     file_id = request.form.get('file_id', str(uuid.uuid4()))
#     content_type = request.form.get('content_type', 'original')  # original, modern, or translated
    
#     # Create file based on requested format
#     if file_format == 'txt':
#         filename = f"results/{file_id}_{content_type}.txt"
#         save_as_text(text, filename)
#         mimetype = 'text/plain'
#     elif file_format == 'pdf':
#         filename = f"results/{file_id}_{content_type}.pdf"
#         save_as_pdf(text, filename)
#         mimetype = 'application/pdf'
#     elif file_format == 'docx':
#         filename = f"results/{file_id}_{content_type}.docx"
#         save_as_docx(text, filename)
#         mimetype = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
#     else:
#         flash('Invalid format requested', 'error')
#         return redirect(url_for('home'))
    
#     # Send file to user
#     return send_file(
#         filename,
#         as_attachment=True,
#         download_name=os.path.basename(filename),
#         mimetype=mimetype
#     )

# @app.route('/uploads/<filename>')
# def uploaded_file(filename):
#     """Serve uploaded files"""
#     return send_file(os.path.join(app.config['UPLOAD_FOLDER'], filename))

# if __name__ == "__main__":
#     app.run(debug=True)
from flask import Flask, render_template, request, send_file, redirect, url_for, flash
from PIL import Image, ImageEnhance
from paddleocr import PPStructure, PaddleOCR
import google.generativeai as genai
import pandas as pd
from deep_translator import GoogleTranslator
from io import BytesIO
import re
import os
import time
import uuid

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.secret_key = 'manuscript_secret_key'

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('results', exist_ok=True)

# Initialize OCR engines
ocr_engine = PaddleOCR(use_angle_cls=True, lang='en', use_gpu=False)

# Configure Google Generative AI
genai.configure(api_key='AIzaSyCxCJoOU1A5JPDAwtmpt5nr-Q97jTqLNzg')

# Available languages for translation
LANGUAGES = {
    'en': 'English',
    'hi': 'Hindi',
    'ta': 'Tamil',
    'te': 'Telugu',
    'ml': 'Malayalam',
    'kn': 'Kannada',
    'bn': 'Bengali',
    'fr': 'French',
    'es': 'Spanish',
    'de': 'German'
}

def enhance_image(image_path):
    """Enhance image for better OCR results"""
    original_image = Image.open(image_path)
    gray_image = original_image.convert('L')
    
    # Enhance contrast
    contrast_enhancer = ImageEnhance.Contrast(gray_image)
    contrast_img = contrast_enhancer.enhance(2.5)
    
    # Enhance sharpness
    sharpness_enhancer = ImageEnhance.Sharpness(contrast_img)
    enhanced_image = sharpness_enhancer.enhance(2.0)
    
    # Save enhanced image
    enhanced_path = image_path.replace('.', '_enhanced.')
    enhanced_image.save(enhanced_path)
    
    return enhanced_path

def extract_text_with_gemini(image_path):
    """Extract text from manuscript image using Gemini API"""
    img = Image.open(image_path)
    model = genai.GenerativeModel(model_name="gemini-1.5-flash")
    
    response = model.generate_content([
        img,
        """
        Extract all text from this old English manuscript image.
        
        Instructions:
        1. Carefully identify and transcribe all visible text in the image.
        2. Maintain the original spelling, punctuation, and capitalization.
        3. Preserve paragraph breaks where visible.
        4. If words are unclear, make your best guess and mark with [?].
        5. If text is completely illegible in some areas, indicate with [illegible].
        6. Focus on accuracy rather than modernizing the language.
        7. Present the output as plain text without any additional commentary.
        
        Remember, this is a historical document, so accuracy in transcription is essential.
        """
    ])
    
    return response.text

def convert_to_modern_english(old_english_text):
    """Convert Old/Ancient English text to Modern English using Gemini"""
    try:
        if not old_english_text or old_english_text.strip() == "":
            return "[No text to convert]"
        
        model = genai.GenerativeModel(model_name="gemini-1.5-flash")
        
        response = model.generate_content([
            """
            Dont ADD any additional comntent just translation dont add any disclaimer and all
            Convert the following old/ancient English text into modern English. Maintain the meaning and spirit 
            of the original text, but make it understandable to a modern English speaker. Preserve paragraph 
            structure and formatting. Keep proper nouns, place names, and key terminology intact where possible:
            
            """,
            old_english_text
        ])
        
        return response.text
    except Exception as e:
        print(f"Modern English conversion error: {str(e)}")
        return f"{old_english_text}\n\n[Modernization failed: {str(e)}]"

def translate_text(text, target_lang):
    """Translate text to target language"""
    if target_lang == 'en':  # No translation needed for English
        return text
    
    try:
        # Make sure text is not empty
        if not text or text.strip() == "":
            return "[No text to translate]"
        
        # Use deep_translator library for translation
        translator = GoogleTranslator(source='en', target=target_lang)
        
        # Handle long texts by splitting into smaller chunks
        # (Google Translator has character limits)
        max_chunk_size = 4000  # Google's limit is around 5000
        chunks = []
        
        for i in range(0, len(text), max_chunk_size):
            chunk = text[i:i + max_chunk_size]
            chunks.append(chunk)
        
        translated_chunks = []
        for chunk in chunks:
            try:
                translated_chunk = translator.translate(chunk)
                translated_chunks.append(translated_chunk)
            except Exception as chunk_error:
                print(f"Error translating chunk: {str(chunk_error)}")
                translated_chunks.append(f"[Translation error: {str(chunk_error)}]")
        
        return ''.join(translated_chunks)
    
    except Exception as e:
        print(f"Translation error: {str(e)}")
        return f"{text}\n\n[Translation failed: {str(e)}]"

def save_as_text(text, filename):
    """Save text to a file with UTF-8 encoding to support all languages"""
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(text)
    return filename

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        if 'manuscript_image' not in request.files:
            flash('No file part', 'error')
            return redirect(request.url)
            
        file = request.files['manuscript_image']
        
        if file.filename == '':
            flash('No selected file', 'error')
            return redirect(request.url)
        
        if file:
            # Generate unique filename and save uploaded file
            unique_id = str(uuid.uuid4())
            filename = f"{unique_id}_{file.filename}"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            try:
                # Enhance image for better OCR results
                enhanced_path = enhance_image(filepath)
                
                # Extract text using Gemini API
                extracted_text = extract_text_with_gemini(enhanced_path)
                
                # Convert to modern English
                modern_text = convert_to_modern_english(extracted_text)
                
                # Return results with various options
                return render_template(
                    "result.html",
                    extracted_text=extracted_text,
                    modern_text=modern_text,
                    original_image=filename,
                    enhanced_image=os.path.basename(enhanced_path),
                    file_id=unique_id,
                    languages=LANGUAGES
                )
            
            except Exception as e:
                flash(f"Error processing image: {str(e)}", 'error')
                return redirect(request.url)
    
    return render_template("index.html")

@app.route("/translate", methods=["POST"])
def translate():
    """Handle translation request"""
    text = request.form.get('text', '')  # This will be the modern English text
    original_text = request.form.get('original_text', '')  # Original text extraction
    target_lang = request.form.get('language', 'en')
    file_id = request.form.get('file_id', '')
    original_image = request.form.get('original_image', '')
    enhanced_image = request.form.get('enhanced_image', '')
    
    # Log translation request details for debugging
    print(f"Translation requested: {len(text)} chars to language {target_lang}")
    
    # Perform translation
    translated_text = translate_text(text, target_lang)
    
    # Log translation result
    print(f"Translation completed: {len(translated_text)} chars")
    
    return render_template(
        "result.html",
        extracted_text=original_text,
        modern_text=text,
        translated_text=translated_text,
        translation_language=LANGUAGES.get(target_lang, 'Unknown'),
        original_image=original_image,
        enhanced_image=enhanced_image,
        file_id=file_id,
        languages=LANGUAGES
    )

@app.route("/download", methods=["POST"])
def download():
    """Handle download request - text file only"""
    text = request.form.get('text', '')
    file_id = request.form.get('file_id', str(uuid.uuid4()))
    content_type = request.form.get('content_type', 'original')  # original, modern, or translated
    
    # Create text file with UTF-8 encoding
    filename = f"results/{file_id}_{content_type}.txt"
    save_as_text(text, filename)
    mimetype = 'text/plain'
    download_name = f"{content_type}_text.txt"
    
    # Send file to user
    return send_file(
        filename,
        as_attachment=True,
        download_name=download_name,
        mimetype=mimetype
    )

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    return send_file(os.path.join(app.config['UPLOAD_FOLDER'], filename))

if __name__ == "__main__":
    app.run(debug=True)