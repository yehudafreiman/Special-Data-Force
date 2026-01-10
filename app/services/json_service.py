import json 

class JsonFile:
    def __init__(self, filename) -> None:
        self.filename = f"{filename}.json" 
    
    def load_json_file(self) -> str: 
        """load data from json file and return it as str"""
        with open(self.filename) as file:
            file_data = json.load(file)
            return file_data
