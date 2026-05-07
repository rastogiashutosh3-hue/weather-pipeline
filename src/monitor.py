import os

class Monitor:

    def __init__(self, log_file):
        self.log_file = log_file

    def check_logs(self):

        if os.path.exists(self.log_file):
            print("System logs available")
        else:
            print("Log file missing")