from zipfile import ZipFile

# load password list
with open("Ashley-Madison.txt", "r", encoding="latin-1") as f:
    passwords = f.read().splitlines()

print(f"Loaded {len(passwords)} passwords.")

for i, password in enumerate(passwords):
    try:
        with ZipFile("whitehouse_secrets.zip") as zf:
            zf.extractall(pwd=password.encode("ascii"))

        print("FOUND PASSWORD:", password)
        break

    except:
        if i % 10000 == 0:
            print(f"Trying #{i}: {password}")