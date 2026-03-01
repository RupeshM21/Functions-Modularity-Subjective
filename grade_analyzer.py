students = {
    "Rupesh": [85, 90, 78, 80],
    "Rajesh": [70, 88, 92, 90],
    "Rakesh": [100, 95, 95, 95]
}


def process_scores(students):
    result = {}
    
    for name, scores in students.items():
        if len(scores) > 0:
            average = round(sum(scores) / len(scores), 2)
        else:
            average = 0.00  # Handle empty score list
        
        result[name] = average
    
    return result

averages = process_scores(students)


def classify_grades(averages):
    gradingThreshold = {}

    for name, score in averages.items():
        if score < 60:
            grade = "F"
        elif score < 70:
            grade = "D"
        elif score < 80:
            grade = "C"
        elif score < 90:
            grade = "B"
        else:
            grade = "A"

        gradingThreshold[name] = (score,grade)

    return gradingThreshold

classified = classify_grades(averages)


def generate_report(classified, passing_avg=70):
    print("===== Student Grade Report =====")
    
    total_students = len(classified)
    passed = 0
    failed = 0

    for name, (avg, grade) in classified.items():
        status = "PASS" if avg >= passing_avg else "FAIL"
        
        if status == "PASS":
            passed += 1
        else:
            failed += 1

        # Formatting with alignment
        print(f"{name:<10} | Avg: {avg:6.2f} | Grade: {grade} | Status: {status}")

    print("================================")
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")

    return passed

generate_report(classified, passing_avg=70)