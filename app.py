from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated data
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}

# In-memory "database"
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]

# TODO: Task 1 - Define the Problem
# Create a new event from JSON input
@app.route("/events", methods=["POST"])
def create_event():
    # TODO: Task 2 - Design and Develop the Code
    
    # TODO: Task 3 - Implement the Loop and Process Each Element

    # TODO: Task 4 - Return and Handle Results
    data = request.get_json()
    if data.get(id) is None:
        return jsonify("404 not found")
    event_id = max((e.id for e in events))+1
    new_event = Event(id=event_id, title=data["title"])
    events.append(new_event)
    
    return jsonify(new_event.to_dict())

# TODO: Task 1 - Define the Problem
# Update the title of an existing event
@app.route("/events/<int:event_id>", methods=["PATCH"])
def update_event(event_id):
    # TODO: Task 2 - Design and Develop the Code

    # TODO: Task 3 - Implement the Loop and Process Each Element

    # TODO: Task 4 - Return and Handle Results
    data = request.get_json()
    event = next((e for e in events if e.id == event_id), None)
    if data.get(id) is None:
        return jsonify("404 not found")
    event.title = data["title"]

    return jsonify(event.to_dict())

# TODO: Task 1 - Define the Problem
# Remove an event from the list
@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    # TODO: Task 2 - Design and Develop the Code

    # TODO: Task 3 - Implement the Loop and Process Each Element

    # TODO: Task 4 - Return and Handle Results
    data = request.get_json()
    if data.get(id) is None:
            return jsonify("404 not found")
    event = next((e for e in events if e.id == event_id), None)
    events.remove(event)

    return jsonify("Successfully deleted")

if __name__ == "__main__":
    app.run(debug=True)
