import anthropic
import os
from dotenv import load_dotenv
from scorers import SCORERS
from prompts import PROMPTS

load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def run_prompt(version: str, text: str) -> str:
    template = PROMPTS[version]
    prompt = template.format(text=text)
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=50,
        temperature=0.0,
        messages=[{"role": "user", "content":prompt}]
    )
    return response.content[0].text

def evaluate_version(version: str, test_cases:list, scorer_name:str = "exact") ->dict:
    scorer = SCORERS[scorer_name]
    passed=0
    details=[]
    for case in test_cases:
        actual = run_prompt(version,case["input"])
        expected = case["expected"]
        ok =scorer(actual,expected)
        if ok:
            passed+=1
        details.append({
            "input" :case["input"],
            "expected":expected,
            "actual":actual.strip(),
            "passed":ok
        })
    return {
          "version":version,
          "passed":passed,
          "total_cases":len(test_cases),
          "accuracy":passed/len(test_cases),
          "details":details
    }
def evaluate_all(test_cases:list, scorer_name:str = "exact")-> list:
    return [evaluate_version(v, test_cases,scorer_name) for v in PROMPTS]

        

