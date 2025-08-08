from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# ✅ SCOPES – Add all Google APIs you need
SCOPES = [
    'https://www.googleapis.com/auth/drive',
    'https://www.googleapis.com/auth/calendar'
]

def main():
    # 🔹 Load OAuth client credentials (from Google Cloud Console)
    flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)

    # 🔹 Open browser for Google Login & ask for consent
    creds = flow.run_local_server(port=0)

    # 🔹 Save token.json locally (so you don’t log in every time)
    with open('token.json', 'w') as token:
        token.write(creds.to_json())

    print("✅ token.json created successfully with Drive + Calendar access!")

if __name__ == "__main__":
    main()
