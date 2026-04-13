class TrafficAgent:
    def __init__(self, intersection):
        self.intersection = intersection

    def sense_and_act(self):
        # 1. Perception: Get car counts from the intersection
        data = self.intersection.lanes
        
        # 2. Reasoning: Simple logic to decide if we should switch
        # If East-West has way more cars than North-South, switch
        if (data["E"] + data["W"]) > (data["N"] + data["S"]) + 5:
            return "EW_GREEN"
        else:
            return "NS_GREEN"

class OverseerAgent:
    def __init__(self, agents):
        self.agents = agents # List of all intersection clones

    def coordinate(self):
        # Future: Logic for the "Green Wave"
        # Example: If Agent 1 is Green, tell Agent 2 to prepare for Green in T+10s
        pass