from calendar_service import create_meet_event

# TEST DATA
summary = "Test LLM Meeting"
start_time = "2025-08-03T20:00:00+05:30"  # change to 5 mins ahead of your current time
end_time = "2025-08-03T20:30:00+05:30"
attendees = ["mahekrutuja@gmail.com"]   # add your own email or a test email

meet_link = create_meet_event(summary, start_time, end_time, attendees)
print("✅ Meet Created! Link:", meet_link)
