import re

pattern = "\[(\w{3} \w{3} \d{1,2} \d{2}:\d{2}:\d{2} \d{4})\] \[error\] \[client (\d+).\d+.\d+.\d+\] (.*)"

def getFiles(file):
    try:
        with open(file, 'r') as f:
            log_file_lines = f.readlines()
            for line in log_file_lines:
                match = re.match(pattern, line)
                if match:
                    match_text = match.group()
                    print(f'Match Text: {match_text}')
        return log_file_lines

    except FileNotFoundError as e:
         print(f"File not found: {e}")
         return []
    except Exception as e:
         print(f"An error occurred: {e}")
         return []

if __name__ == "__main__":
    nameFile = input("Enter Path to Log File: ")
    getFiles(nameFile)