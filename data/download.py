import requests 
url = "https://storage.googleapis.com/qvault-webapp-dynamic-assets/course_assets/course-rag-movies.json"

response = requests.get(url)

# Always check if the request was successful (status code 200)
if response.status_code == 200:
    with open("movies.json", "wb") as f:
        f.write(response.content)
    print("Download complete!")
else:
    print(f"Failed to download: {response.status_code}") 
