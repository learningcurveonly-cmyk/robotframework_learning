import xml.etree.ElementTree as ET
import requests
import json

def parse_robot_results(xml_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()

    summary = {"passed": 0, "failed": 0, "tests": []}

    for test in root.iter("test"):
        name = test.attrib.get("name")
        status = test.find("status").attrib.get("status")
        summary["tests"].append((name, status, test.find("status").text))
        
        if status == "PASS":
            summary["passed"] += 1
        else:
            summary["failed"] += 1

    return summary

def query_ollama(prompt, model="gemma:2b"):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": model, "prompt": prompt},
        stream=True
    )

    output = ""
    for line in response.iter_lines():
        if line:
            data = json.loads(line.decode("utf-8"))
            if "response" in data:
                output += data["response"]
            if data.get("done", False):
                break
    return output.strip()

def main():
    
    results = parse_robot_results("./results/output.xml")
    summary_text = (
        f"Total tests: {len(results['tests'])}, "
        f"Passed: {results['passed']}, Failed: {results['failed']}. "
        f"Details: {results['tests']}"
    )

    #print("Test Summary:\n", summary_text)
    
    ai_summary = query_ollama(
        f"Ignore giving summary about Passed testcases. only focus to analyze only on failed testcases for why failure occurred and dont give summary about Passed tests:\n{summary_text}",
        model="gemma:2b"  # or "phi:2"
    )

    print("AI Summary:\n", ai_summary)