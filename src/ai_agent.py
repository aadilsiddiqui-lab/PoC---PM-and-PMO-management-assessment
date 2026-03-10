from llm_interface import LLMInterface

llm = LLMInterface()

def generate_risk_explanation(project, score, risk_level):

    prompt = f"""
    You are an expert PMO risk analyst.

    Project: {project}
    Risk Score: {score}
    Risk Level: {risk_level}

    Explain why this project might have this risk level.
    Provide 3 possible risk drivers and 3 mitigation actions.
    Keep it short, concise and professional. Give me a good summary.
    """

    return llm.generate(prompt)