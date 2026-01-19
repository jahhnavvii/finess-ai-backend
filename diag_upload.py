import requests
import io

URL = "http://127.0.0.1:8000/upload"

def diag_upload():
    print("Testing Empty File...")
    files = {'file': ('empty.csv', b'', 'text/csv')}
    r = requests.post(URL, files=files)
    print(f"Empty File Result: {r.json()}\n")

    print("Testing Invalid CSV...")
    files = {'file': ('bad.csv', b'this,is,not,a,csv\nbut,it,has,no,header\nmapping', 'text/csv')}
    r = requests.post(URL, files=files)
    print(f"Bad CSV Structure Result: {r.json()}\n")

    print("Testing Image as CSV...")
    files = {'file': ('image.jpg', b'dummy-image-content', 'image/jpeg')}
    r = requests.post(URL, files=files)
    print(f"Non-CSV Result: {r.json()}\n")

if __name__ == "__main__":
    diag_upload()