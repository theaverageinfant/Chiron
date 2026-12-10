def intake_output(request, enable, has_piece):
    if not enable:
        return "Disabled: 0.0"
    if has_piece and request > 0:
        return "Enabled: 0.4"
    return request

print(intake_output(0.5, True, True))
print(intake_output(0.5, True, False))
print(intake_output(-0.5, True, True))
print(intake_output(-0.5, False, True))