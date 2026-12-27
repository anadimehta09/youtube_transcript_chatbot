
from youtube_transcript_api import YouTubeTranscriptApi

usr_input= input("enter the 11 character of yt video id : ")
video_id = usr_input


yt_api = YouTubeTranscriptApi()

transcript = yt_api.fetch(video_id,languages=["en", "hi"])


transcript_text = " ".join(snippet.text for snippet in transcript)

print(transcript_text)
print("Total characters:", len(transcript_text))
