# ==================== NLP ENGINE ====================
import re
import os
from skills_data import SKILLS_DB, JOB_ROLES, CATEGORIES

class NLPEngine:
    def __init__(self):
        self.nlp = None
        try:
            import spacy
            self.nlp = spacy.load("en_core_web_sm")
            print("spaCy model loaded successfully.")
        except ImportError:
            print("Warning: spaCy not installed. Using regex fallback.")
        except Exception as e:
            print(f"Warning: spaCy model could not be loaded ({e}). Using regex fallback.")

    def extract_text_from_file(self, file_path):
        ext = os.path.splitext(file_path)[1].lower()
        if ext == '.pdf':
            return self.extract_text_from_pdf(file_path)
        elif ext in ['.docx', '.doc']:
            return self.extract_text_from_docx(file_path)
        elif ext == '.txt':
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    return f.read()
            except:
                with open(file_path, 'r', encoding='latin-1') as f:
                    return f.read()
        return ""

    def extract_text_from_pdf(self, file_path):
        text = ""
        try:
            import pdfplumber
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""
        except ImportError:
            print("Error: pdfplumber not installed.")
        except Exception as e:
            print(f"Error reading PDF: {e}")
        return text

    def extract_text_from_docx(self, file_path):
        text = ""
        try:
            import docx
            doc = docx.Document(file_path)
            for para in doc.paragraphs:
                text += para.text + "\n"
        except ImportError:
            print("Error: python-docx not installed.")
        except Exception as e:
            print(f"Error reading DOCX: {e}")
        return text

    def extract_resume_data(self, text):
        normalized_text = text.lower()
        lines = [l.strip() for l in text.split('\n') if l.strip()]

        return {
            'skills': self.extract_skills(normalized_text),
            'education': self.extract_education(normalized_text, lines),
            'experience': self.extract_experience(normalized_text, lines),
            'yearsOfExperience': self.extract_years_of_experience(normalized_text),
            'summary': self.extract_summary(lines),
            'rawText': text
        }

    def extract_skills(self, text):
        found_skills = set()
        
        # Regex-based skill matching (very robust)
        for skill in SKILLS_DB:
            # Use word boundaries
            pattern = rf'(?<![a-z0-9]){re.escape(skill.lower())}(?![a-z0-9])'
            if re.search(pattern, text):
                found_skills.add(skill)

        # Common aliases
        alias_map = {
            'js': 'javascript', 'ts': 'typescript', 'py': 'python',
            'node': 'node.js', 'nodejs': 'node.js', 'react.js': 'react',
            'reactjs': 'react', 'vuejs': 'vue', 'vue.js': 'vue',
            'angularjs': 'angular', 'k8s': 'kubernetes', 'ml': 'machine learning',
            'ai': 'artificial intelligence', 'dl': 'deep learning', 'nlp': 'nlp'
        }
        for alias, canonical in alias_map.items():
            pattern = rf'(?<![a-z0-9]){re.escape(alias)}(?![a-z0-9])'
            if re.search(pattern, text):
                found_skills.add(canonical)

        return sorted(list(found_skills))

    def extract_education(self, text, lines):
        education_entries = []
        degree_map = {
            'phd': 'PhD / Doctorate', 'doctorate': 'PhD / Doctorate',
            'mtech': "Master's", 'msc': "Master's", 'master': "Master's",
            'btech': "Bachelor's", 'be': "Bachelor's", 'bachelor': "Bachelor's",
            'bsc': "Bachelor's", 'bca': 'BCA', 'mba': 'MBA', 'mca': 'MCA'
        }
        
        field_patterns = [
            'computer science', 'information technology', 'software engineering',
            'electronics', 'data science', 'mathematics', 'physics', 'finance'
        ]

        for i, line in enumerate(lines):
            lower = line.lower()
            degree = ''
            field = ''
            
            # Check for degrees
            for key, val in degree_map.items():
                if key in lower.replace('.', ''):
                    degree = val
                    break
            
            if not degree: continue

            # Field detection
            for f in field_patterns:
                if f in lower:
                    field = f.title()
                    break
            if not field and i + 1 < len(lines):
                for f in field_patterns:
                    if f in lines[i+1].lower():
                        field = f.title()
                        break
            
            year_match = re.search(r'\b(19|20)\d{2}\b', line)
            year = year_match.group(0) if year_match else ''

            education_entries.append({
                'degree': degree,
                'field': field or 'Not specified',
                'year': year
            })

        seen = set()
        dedup = []
        for e in education_entries:
            key = f"{e['degree']}_{e['field']}"
            if key not in seen:
                seen.add(key)
                dedup.append(e)
        return dedup

    def extract_experience(self, text, lines):
        experiences = []
        role_keywords = ['developer','engineer','analyst','manager','lead','architect','designer']
        
        for i, line in enumerate(lines):
            lower = line.lower()
            if any(r in lower for r in role_keywords) and len(line) > 5:
                year_matches = re.findall(r'\b(19|20)\d{2}\b', line)
                duration = f"{year_matches[0]} - {year_matches[1]}" if len(year_matches) >= 2 else ""
                if not duration and 'present' in lower:
                    duration = f"{year_matches[0]} - Present" if year_matches else "Present"
                
                experiences.append({
                    'title': line,
                    'duration': duration,
                    'company': lines[i+1] if i+1 < len(lines) else ""
                })
        return experiences[:5]

    def extract_years_of_experience(self, text):
        pattern = r'(\d+)\+?\s*years?\s+(?:of\s+)?experience'
        match = re.search(pattern, text, re.I)
        if match: return int(match.group(1))
        
        years = [int(y) for y in re.findall(r'\b(19|20)\d{2}\b', text)]
        if len(years) >= 2:
            return max(years) - min(years)
        return None

    def extract_summary(self, lines):
        summary_headers = ['summary', 'objective', 'profile', 'about']
        for i, line in enumerate(lines):
            if any(h in line.lower() for h in summary_headers) and i+1 < len(lines):
                return lines[i+1]
        return ""

    def analyze_gap(self, resume_skills, job_skills, job_role=None):
        resume_set = {s.lower() for s in resume_skills}
        job_set = {s.lower() for s in job_skills}

        matched = [s for s in resume_skills if s.lower() in job_set]
        missing = [s for s in job_skills if s.lower() not in resume_set]
        extra = [s for s in resume_skills if s.lower() not in job_set]

        score = round((len(matched) / len(job_skills) * 100)) if job_skills else 0
        
        recommendations = self.generate_recommendations(missing)
        
        return {
            'matchedSkills': matched,
            'missingSkills': missing,
            'extraSkills': extra,
            'matchScore': score,
            'recommendations': recommendations
        }

    def generate_recommendations(self, missing_skills):
        recs = []
        for skill in missing_skills[:8]:
            priority = 'high' if skill.lower() in ['python', 'aws', 'docker', 'sql', 'react'] else 'medium'
            recs.append({
                'skill': skill,
                'action': f"Learn {skill} fundamentals through online courses or official documentation.",
                'priority': priority
            })
        return recs
