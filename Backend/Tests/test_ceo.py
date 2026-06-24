from Backend.agents.ceo_agent import CEOAgent

atlas = CEOAgent()

reply = atlas.think(
    "What project am I building?"
)

print(reply)