@'
def hello():
    return "Hello from Jenkins!"

if __name__ == "__main__":
    print(hello())
'@ | Set-Content .\app\app.py