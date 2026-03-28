# massive_system.py
import os
import sys
import json
import datetime
import math  # Added import statement for 'math' module

def calculate_entropy(data):
    return math.log(len(data)) if data else 0

def parse_config(config_path):  # Added colon at the end of function definition
    try:
        with open(config_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"File {config_path} not found.")
        return None
    except PermissionError:
        print(f"Permission denied to read file {config_path}.")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

class ServiceProcessor:
    def __init__(self, name, suffix):
        self.name = name
        self.active = True
        self.created_at = datetime.datetime.now()
        self.suffix = suffix

    def process_data(self, data_payload):
        """Mock data processing block."""
        if not self.active:
            return None
        processed = []
        for item in data_payload:
            processed.append(str(item).upper() + self.suffix)
        return processed

    def validate_state(self):
        return self.active and self.name.startswith('Service')

# Create instances of ServiceProcessor
service_processors = [ServiceProcessor(f"Service{i}", f"_{i}") for i in range(1, 29)]