from google import genai
import os

def format_notes_with_gemini(raw_text: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "Error: GEMINI_API_KEY is not set in the .env file"
        
    # The new SDK uses a Client object
    client = genai.Client(api_key=api_key)
    
    prompt = f"""
    You are an expert note-taker for a university student.
    I am going to give you a raw transcript of a lecture. The professor speaks in Hinglish (a mix of Hindi and English).
    
    Your job is to turn this messy transcript into highly structured, clean Markdown study notes.
    
    Follow these rules:
    1. Extract the main topic and create a clear # Heading.
    2. Group related concepts using bullet points and sub-headings.
    3. Use **bold text** to highlight important technical terms or formulas.
    4. Ignore filler words, stutters, and hallucinated punctuation (like repeated commas).
    5. Keep the explanations clear and academic.
    
    Here is the transcript:
    {raw_text}
    """
    
    # Call the generate_content method via the client using the updated model name
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
    )
    
    return response.text