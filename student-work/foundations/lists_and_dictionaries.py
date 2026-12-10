# Lists and dictionaries
# Store `[0.2, 0.8, 0.4, 0.9]` in a list. Build a new list containing only requests above 0.5. Print both lists and their lengths. Then put the limit and the filtered list in a dictionary with descriptive keys.
# Write your attempt below. See the course page for expected results.
readings = [False, False, True]
detected_count = 0
for detected in readings:
    if detected:
        detected_count = detected_count + 1
print("Samples:", len(readings))
print("Detected samples:", detected_count)

inputs = {"request": 0.5, "enabled": True}
print("Requested output:", inputs["request"])

high_requests = [0.2, 0.8, 0.4, 0.9]

if high_requests <= 0.5:
    high_requests.append
    print("Sufficient values:", high_requests)