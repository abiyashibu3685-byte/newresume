# ==================== FLASK APP ====================
import os
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from nlp_engine import NLPEngine
from skills_data import SKILLS_DB, JOB_ROLES

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB limit

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

nlp = NLPEngine()

@app.route('/')
def index():
    return render_template('index.html', roles=JOB_ROLES.keys())

@app.route('/analyze', methods=['POST'])
def analyze():
    # Either get text from form or from file
    resume_text = request.form.get('resume_text', '')
    jd_text = request.form.get('jd_text', '')
    selected_role = request.form.get('selected_role', '')

    # Check for file upload
    if 'resume_file' in request.files:
        file = request.files['resume_file']
        if file.filename != '':
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Extract text from file
            extracted_text = nlp.extract_text_from_file(filepath)
            if extracted_text:
                resume_text = extracted_text
            
            # Cleanup
            # os.remove(filepath) 

    if not resume_text:
        return jsonify({'error': 'No resume text or file provided'}), 400

    # Process NLP
    resume_data = nlp.extract_resume_data(resume_text)
    
    # Get JD skills
    job_skills = []
    if jd_text:
        job_skills = nlp.extract_skills(jd_text.lower())
    
    # Augment with role skills if provided
    if selected_role in JOB_ROLES:
        role_data = JOB_ROLES[selected_role]
        role_skills = role_data['required'] + role_data['preferred'] + role_data['nice']
        for s in role_skills:
            if s not in job_skills:
                job_skills.append(s)

    if not job_skills:
        return jsonify({'error': 'Please provide a job description or select a role'}), 400

    # Gap analysis
    analysis = nlp.analyze_gap(resume_data['skills'], job_skills, selected_role)
    
    return jsonify({
        'resumeData': resume_data,
        'analysis': analysis
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
