import google.generativeai as genai
from typing import Optional

class GeminiGenerator:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        # Update to the latest model name
        self.model = genai.GenerativeModel('gemini-1.0-pro')
        
    def generate_content(self, prompt: str) -> str:
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            raise Exception(f"Gemini API error: {str(e)}")

    def generate_resume(self, **kwargs) -> str:
        prompt = f"""Create a professional resume with these details:
        Name: {kwargs.get('name')}
        Target Role: {kwargs.get('role')}
        Skills: {kwargs.get('skills')}
        Experience: {kwargs.get('experience', 'Not specified')}
        Experience Years: {kwargs.get('experience_years', 'Not specified')}
        Education: {kwargs.get('education', 'Not specified')}"""
        return self.generate_content(prompt)

    def generate_cover_letter(self, **kwargs) -> str:
        prompt = f"""Write a professional cover letter:
        Applicant: {kwargs.get('name')}
        Position: {kwargs.get('role')}
        Company: {kwargs.get('company', 'a company')}
        Motivation: {kwargs.get('motivation', 'Not specified')}"""
        return self.generate_content(prompt)