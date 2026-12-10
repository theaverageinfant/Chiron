readings = [False, True]
alias = readings
separate = readings.copy()
readings.append(False)
print("Original:", readings)
print("Alias:", alias)
print("Separate copy:", separate)

readings.append(True)
print("Length now:", len(readings))