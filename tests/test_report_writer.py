from src.report_writer import print_report, save_report

# Test 1: print report
print_report("This is a test report.")

# Test 2: save report from a file path
save_report("This is a test report.", "agents/analyzer.py")

# Test 3: save report from a directory path
save_report("This is a test report.", "src/")