def decide(event):
    # Add the occupied-route check here.
    if event['route_occupied']:
             return {"action": "HOLD", "reason": "OCCUPIED"}

    return {"action": "MOVE", "reason": "CLEAR"}
