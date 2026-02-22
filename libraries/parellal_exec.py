import os
import sys
from pabot.pabot import main as pabot_main 
import analyzer_ollama

def main():
    result_dir = os.path.join(os.getcwd(), "results")
    os.makedirs(result_dir, exist_ok=True)
    test_suite = "tests" 
    pabot_main([
        "--processes", "4",         
        "--outputdir", result_dir,  
        test_suite
    ])
    print("###################################### Running analyzer now...")
    analyzer_ollama.main()

if __name__ == "__main__":
    
    exit_code = main()
    sys.exit(exit_code)
