import random
import re
import urllib.request
import requests

@service
def radio_naukowe(entity_id=None):
    url = 'https://www.spreaker.com/show/4638772/episodes/feed'
    resp = task.executor(requests.get, url)
    
    episodes = re.findall(r'<enclosure url="([^"]*)"', resp.text)

    random_episode = random.choice(episodes)
    
    log.warning(f'Playing {random_episode} on {entity_id}')

    service.call(
        "media_player", 
        "play_media", 
        entity_id=entity_id, 
        media_content_id=random_episode, 
        media_content_type='music'
    )
    
    log.warning('media_player')
