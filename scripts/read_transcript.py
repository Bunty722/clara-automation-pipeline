import os

# Path to demo transcript
file_path = "../dataset/demo_calls/demo_001.txt"

def read_transcript(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            content = file.read()
            print("\nTranscript Content:\n")
            print(content)
    except FileNotFoundError:
        print("File not found. Please check the path.")

if __name__ == "__main__":
    read_transcript(file_path)