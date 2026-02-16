import json
import os
from datetime import datetime



#Creates a json file with a the data from a dictionary. 
def dataToJson(data: dict, name : str) -> None: 
        with open(f'{name}.json', "w") as f: 
            json.dump(data, f, indent=4)

def createFolder(path: str) -> None:
    os.makedirs(path, exist_ok= True)

def dateToString() -> str:
    now = datetime.now()
    month = now.month
    day = now.day
    year = now.year
    hour = now.hour
    minute = now.minute
    second = now.second

    return f'{month}-{day}-{year} at {hour}-{minute}-{second}'


# Contains all the information about a run with its limits, maximums and whether it passed or not as well as a description to why it passed or not.
class Run:
    def __init__(self, version, q_limit_pa: float, g_limit: float, q_max_pa: float, g_max: float, passed: bool, description: str):
        self.schemaVersion = version
        self.q_limit_pa = q_limit_pa
        self.g_limit = g_limit
        self.q_max_pa = q_max_pa
        self.g_max = g_max
        self.passed = passed
        self.description = description
    schemaVersion : float
    q_limit_pa: float
    g_limit: float
    q_max_pa: float
    g_max: float
    passed: bool
    description: str
    path: str
    
    
    # Summarizes a run into a json file and stores the path of the file
    def summarizeRun(self) -> None:
        data : dict = {"schemaVersion" : self.schemaVersion,
                    "q_limit_pa": self.q_limit_pa,
                    "g_limit": self.g_limit,
                    "q_max_pa": self.q_max_pa,
                    "g_max": self.g_max,
                    "passed": self.passed,
                    "description": self.description}
        self.path = f'runs/Run{dateToString()}'
        createFolder(self.path)

        dataToJson(data, f'{self.path}/summary')

    def __str__(self) -> str:
        return f'{self.schemaVersion}, {self.q_limit_pa}, {self.g_limit}, {self.q_max_pa}, {self.g_max}, {self.passed}, {self.description}'
    
# Extracts a summary from a run into a run object    
def extractFromSummaryToRun(run:Run, path:str) -> dict:
        dic: dict
        with open(f'{path}/summary.json', "r") as f:
            dic = json.load(f)
            run.schemaVersion = dic.get("schemaVersion", 0)
            run.q_limit_pa = dic.get("q_limit_pa", 0)
            run.g_limit = dic.get("g_limit", 0)
            run.q_max_pa = dic.get("q_max_pa", 0)
            run.g_max = dic.get("g_max", 0)
            run.passed = dic.get("passed", False)
            run.description = dic.get("description", "")
        return dic
def extractFromSummary(path :str) -> dict:
    dic: dict
    with open(f'{path}/summary.json', "r") as f:
        dic = json.load(f)
    return dic



def main():
    print("Init")
    run = Run(1.0,3,3,33,3,True,"test")
    run.summarizeRun()
    input()
    run2 = Run(0,0,0,0,0,False,"nuuuu")
    extractFromSummaryToRun(run2, run.path)
    print(run2)

    

if __name__ == "__main__":
    main()




