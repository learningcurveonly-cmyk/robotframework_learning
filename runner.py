import os
import sys
from robot import run
import libraries.analyzer_ollama as ai_analyzer

if __name__ == "__main__":
    # Example: run all tests in the "tests" folder
    test_dir = os.path.join(os.path.dirname(__file__), "tests", "ui")
    result_dir = os.path.join(os.path.dirname(__file__), "results")
    rt = run(test_dir,outputdir=result_dir)
    
    print("################# Running analyzer now...#####################")
    ai_analyzer.main()
    
    sys.exit(rt)
    