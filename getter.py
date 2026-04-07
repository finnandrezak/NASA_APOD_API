import requests
from datetime import date

date_iso = date.today().isoformat()

while (True):
    date_input = input("enter a date for which to view the APOD (YYYY-MM-DD), press enter if you want to see todays: ")
    if date_input:
        try:
            parsed_date = date.fromisoformat(date_input)
        except ValueError:
            print("Incorrect data format, should be YYYY-MM-DD. Try again.")
            continue

        if parsed_date > date.today():
            print("date must be less or equal to current date. Try again")
            continue
        date_iso = parsed_date.isoformat()
        break
    else:
        date_iso = date.today().isoformat()
        break

API_URL: str = "https://api.nasa.gov/planetary/apod"
PARAMS = {
    "api_key": "DEMO_KEY",
    "date": date_iso
}

with requests.get(API_URL, params=PARAMS) as response:
    data = response.json()

    if response.status_code == 429:
        print("Request Limit for Temp_KEY reached, use your own key, or try again later")
        print(data)
        raise SystemExit(1)
    elif response.status_code != 200:
        print(f"API Error: code {response.status_code}")
        print(data)
        raise SystemExit(1)

data_title = data['title']
data_date = data['date']
data_explanation = data['explanation']
data_url = data['url']
data_mediatype = data['media_type']

print(response.status_code)
print(data_title)
print(data_date)
print(data_explanation)
print(data_url)

if data_mediatype == "image":
    clean_title = data_title.strip().replace(" ", "_")
    image_url = requests.get(data_url)

    if image_url.status_code == 200:
        image = image_url.content

        import os
        extension = os.path.splitext(data_url)[1]
        filename = f"{clean_title}{extension}"

        with open(filename, "wb") as file:
            file.write(image)

        print("download successfull")
    else:
        print(f"Error fetching image: code {image_url.status_code}")
else:
    print("APOD is a video, not downloading...")
