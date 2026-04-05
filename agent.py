import random

# 🧠 Agent 1: Planner
def planner_agent(text):
    text = text.lower()

    if "scrape" in text or "scraping" in text:
        return {
            "type": "scraping",
            "tools": ["BeautifulSoup", "Selenium"],
            "goal": "extract structured data like product details, reviews, and ratings from websites",
            "output": "CSV file or database"
        }

    elif "website" in text or "web" in text:
        return {
            "type": "web",
            "tools": ["HTML", "CSS", "JavaScript"],
            "goal": "build a responsive and modern website",
            "output": "fully functional website"
        }

    elif "machine learning" in text or "model" in text:
        return {
            "type": "ml",
            "tools": ["Python", "scikit-learn"],
            "goal": "build and train a machine learning model",
            "output": "trained ML model with predictions"
        }

    elif "data" in text or "analysis" in text:
        return {
            "type": "data",
            "tools": ["Python", "Pandas", "Matplotlib"],
            "goal": "analyze data and generate insights",
            "output": "reports and visualizations"
        }

    else:
        return {
            "type": "general",
            "tools": ["Python"],
            "goal": "complete the given project efficiently",
            "output": "final deliverable as required"
        }


# ✍️ Agent 2: Proposal Generator
def proposal_agent(plan, description):

    openings = [
        "Hello, I am an experienced developer.",
        "Hi, I would love to work on your project.",
        "Greetings! I have strong experience in this field."
    ]

    closings = [
        "I can deliver high-quality work on time.",
        "I am confident I can meet your requirements.",
        "Looking forward to working with you."
    ]

    tools = ", ".join(plan["tools"])

    proposal = f"""
{random.choice(openings)}

Regarding your project:
"{description}"

I understand your goal is to {plan['goal']}.

I will use tools like {tools} to complete your project efficiently.

The final output will be delivered as {plan['output']}.

{random.choice(closings)}

Best regards,  
Freelancer
"""

    return proposal


# 🎯 Main Controller (Multi-Agent System)
def generate_proposal(project_description):
    plan = planner_agent(project_description)
    return proposal_agent(plan, project_description)