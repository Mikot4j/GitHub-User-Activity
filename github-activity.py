import sys, json, urllib.request, urllib.error

url="https://api.github.com/users/{}/events"

def handle_create(event):
    return f"- Created {event['repo']['name']}"

def handle_delete(event):
    return f"- Deleted {event['repo']['name']}"

def handle_watch(event):
    return f"- Starred {event['repo']['name']}"

def handle_push(event):
    commits = event.get("payload", {}).get("commits", [])
    return f"- Pushed {len(commits)} commits to {event['repo']['name']}"

HANDLERS = {
    "CreateEvent": handle_create,
    "DeleteEvent": handle_delete,
    "WatchEvent": handle_watch,
    "PushEvent": handle_push,
}

def main():
    
    lst=sys.argv
    if len(lst)<2:
        print('Missing username')
        return 

    #one username
    data=fetch(lst[1])
    if data!=None:
        display(data)
    else:
        print('API Error')
    return 

def fetch(u_name):
    try:
        with urllib.request.urlopen(url.format(u_name)) as response:
            response_bytes=response.read()
            text=response_bytes.decode()
            data=json.loads(text)
    except urllib.error.HTTPError:
        print(f"Error 404: {u_name} not found")
        return None

    except urllib.error.URLError:
        print(f'Failed to reach server')
        return None

    return data

def format_event(event):
    event_type = event.get("type")

    handler = HANDLERS.get(event_type)

    if handler:
        return handler(event)

    return f"- Did {event_type} on {event.get('repo', {}).get('name')}"




def display(events=None):
    if not events:
        print('No events found')
        return 
    else:

        for event in events:
            #print(event["type"], event["repo"]["name"])
            print(format_event(event))
    
    


#main code
if __name__=='__main__':
    main()