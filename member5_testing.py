
import time
from datetime import datetime

# =====================================
# DEPLOYWISE-AI
# MEMBER 5 - SOFTWARE TESTING
# =====================================

def line():
    print("=" * 55)

def heading():
    line()
    print("          DEPLOYWISE-AI")
    print("       MEMBER 5 - TESTING MODULE")
    line()
    print("Testing Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    line()

# Example test cases for demonstration
test_cases = [
    ("TC01", "Homepage loading", True),
    ("TC02", "Login button response", True),
    ("TC03", "Input validation", True),
    ("TC04", "Output verification", True),
    ("TC05", "Error handling", False),
    ("TC06", "User interface testing", True),
]

def run_testing():
    passed = 0
    failed = 0
    bug_reports = []

    print("\nSTARTING SOFTWARE TESTING...\n")
    time.sleep(1)

    for test_id, test_name, demo_result in test_cases:
        print(f"Running {test_id}: {test_name}")
        time.sleep(1)

        if demo_result:
            print("Result: PASS\n")
            passed += 1
        else:
            print("Result: FAIL")
            print("Bug identified: Example validation issue\n")
            failed += 1
            bug_reports.append(test_name)

    return passed, failed, bug_reports

def show_bug_reports(bugs):
    line()
    print("             BUG REPORTS")
    line()

    if not bugs:
        print("No bugs found.")
    else:
        for number, bug in enumerate(bugs, start=1):
            print(f"Bug {number}: {bug}")
            print("Status: Example - Reported")
            print("-" * 55)

def summary(passed, failed):
    total = passed + failed

    line()
    print("            TEST SUMMARY")
    line()
    print("Total Test Cases :", total)
    print("Passed           :", passed)
    print("Failed           :", failed)

    if total:
        print("Pass Percentage  :", round(passed / total * 100, 2), "%")

    line()
    print("TESTING DEMONSTRATION COMPLETED")
    print("Member 5 - Software Testing")
    line()

if __name__ == "__main__":
    heading()

    passed, failed, bugs = run_testing()

    show_bug_reports(bugs)

    summary(passed, failed)
