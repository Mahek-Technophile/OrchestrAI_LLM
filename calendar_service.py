from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
import datetime

def get_calendar_service():
    creds = Credentials.from_authorized_user_file('token.json', [
        'https://www.googleapis.com/auth/calendar'
    ])
    return build('calendar', 'v3', credentials=creds)

def create_meet_event(summary, start_time, end_time, attendees):
    service = get_calendar_service()

    event = {
        'summary': summary,
        'start': {'dateTime': start_time, 'timeZone': 'Asia/Kolkata'},
        'end': {'dateTime': end_time, 'timeZone': 'Asia/Kolkata'},
        'attendees': [{'email': email} for email in attendees],
        'conferenceData': {
            'createRequest': {
                'conferenceSolutionKey': {'type': 'hangoutsMeet'},
                'requestId': 'sample123'
            }
        }
    }

    event = service.events().insert(calendarId='primary', body=event, conferenceDataVersion=1).execute()
    return event.get('hangoutLink')
