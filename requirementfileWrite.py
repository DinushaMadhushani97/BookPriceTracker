# if there is no file, it will create it
# "w" is the write mode (it replaces old content)
with open("requirements.txt", "w", encoding="utf-8") as f:
    f.write("requests\n")
    f.write("beautifulsoup4\n")

# read it back to check
with open("requirements.txt", encoding="utf-8") as f:
    print(f.read())