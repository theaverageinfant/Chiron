from Intake import Intake

class Robot:
    def __init__(self):
        self.intake = Intake()

robot = Robot()
robot.intake.output = 0.4
robot.intake.stop()
print("Robot intake:", robot.intake.output)