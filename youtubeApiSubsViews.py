import urllib.request
import json
import apiKey #save api key to another file

#YouTube Data API info https://developers.google.com/youtube/v3/docs/channels
#Obtaining authorization credentials https://developers.google.com/youtube/registering_an_application

print("loading data from YouTube")

channel="Your Channel Name"
youtubeKey = apiKey.youtube_api

result = urllib.request.urlopen("https://www.googleapis.com/youtube/v3/channels?part=statistics&forUsername="+channel+"&key="+youtubeKey).read()
subs = str(json.loads(result)["items"][0]["statistics"]["subscriberCount"])
views = str(json.loads(result)["items"][0]["statistics"]["viewCount"])

print(channel)
print(subs)
print(views)