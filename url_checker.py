url = input("Enter URL: ")
score = 0

if not url.startswith("https://"):
    print("Warning: URL is not using HTTPS.")
else:
    print("HTTPS detected.")
    score += 1

if "@" in url:
    print("Warning: Suspicious '@' symbol found.")
    score -= 1

if len(url) > 50:
    print("Warning: URL is unusually long.")
    score -= 1

print("URL Length: ", len(url))
print("Security Score: ", score)
print("Scan Complete.")

 