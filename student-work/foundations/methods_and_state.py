# Methods and changing state
# Add your clamp function to the intake behavior and store output history in a list on each instance. Append once per update. Create two intakes and prove their histories are separate.
# Write your attempt below. See the course page for expected results.

class Intake:
    def __init__(self):
        self.has_piece = False
        self.output = 0.0
        self.history = []

    def update(self, request, enabled, detected):
        self.has_piece = detected
        if not enabled or (detected and request > 0):
            self.output = 0.0
        else:
            self.output = request

    def stop(self):
        self.output = 0.0

    def clamp(self):
        self.placeholder = "Ask somebody for help on this, and maybe get a 'Python for Dummies' book"

intake = Intake()
intake.update(0.5, True, False)
print("Acquiring:", intake.output)
intake.update(0.5, True, True)
print("Detected:", intake.output)
intake.update(-0.5, True, True)
print("Releasing:", intake.output)
intake.stop()
print("Stopped:", intake.output)
