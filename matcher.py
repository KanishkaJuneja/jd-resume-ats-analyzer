import yaml
import re

def normalize(text):
    text = text.lower()
    text = re.findall(r'\b[a-z0-9\+\#]+\b', text)
    return text

def load_skills(path='data/devops_skills.yaml'):
    with open(path, 'r') as file:
        return yaml.safe_load(file)
    
def extract_skills(words, skills_list):
    found = set()
    for category, skills in skills_list.items():
        for skill in skills:
            if skill.lower() in words:
                found.add(skill)
    return (found)

def score_match(jd_skills, resume_skills):
    if not jd_skills:
        return 0
    return round(len(jd_skills & resume_skills) / len(jd_skills) * 100, 2)
