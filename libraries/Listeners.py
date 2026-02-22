ROBOT_LISTENER_API_VERSION = 3

class ListenerClass:
    def __init__(self):
        self.ROBOT_LIBRARY_LISTENER = self

    def start_suite(self, name, attrs):
        print(f"Suite started: {name}")

    def end_suite(self, name, attrs):
        print(f"Suite ended: {name}")

    def start_test(self, name, attrs):
        print(f"Test started: {name}")

    def end_test(self, name, attrs):
        print(f"Test ended: {name} - Status: {attrs['status']}")

    def log_message(self, message):
        print(f"LOG: {message['message']}")