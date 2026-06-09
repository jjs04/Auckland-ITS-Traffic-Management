import traci
import random

# START SUMO

sumoCmd = [
    "sumo-gui",
    "-c",
    "../config/simulation.sumocfg"
]

traci.start(sumoCmd)

# TRAFFIC LIGHT ID

tls_id = "C"

# SIMPLE Q TABLE

Q = {
    "NS": 0,
    "EW": 0
}

# LEARNING PARAMETERS

alpha = 0.1
gamma = 0.9

# METRICS

step = 0
total_queue = 0

while step < 600:

    traci.simulationStep()

    # GET QUEUES

    north_queue = traci.edge.getLastStepHaltingNumber("N2C")
    south_queue = traci.edge.getLastStepHaltingNumber("S2C")

    east_queue = traci.edge.getLastStepHaltingNumber("E2C")
    west_queue = traci.edge.getLastStepHaltingNumber("W2C")

    ns_queue = north_queue + south_queue
    ew_queue = east_queue + west_queue

    total_queue += ns_queue + ew_queue

    # STATE

    if ns_queue > ew_queue:
        state = "NS"
    else:
        state = "EW"

    # ACTION SELECTION

    if Q["NS"] > Q["EW"]:
        action = "NS"
    else:
        action = "EW"

    # APPLY ACTION

    if action == "NS":
        traci.trafficlight.setPhase(tls_id, 0)

    else:
        traci.trafficlight.setPhase(tls_id, 2)

    # REWARD

    reward = -(ns_queue + ew_queue)

    # Q UPDATE

    Q[action] = (
        Q[action]
        + alpha * (
            reward
            + gamma * max(Q.values())
            - Q[action]
        )
    )

    step += 1

# RESULTS

average_queue = total_queue / 600

print("RL Average Queue:", average_queue)

print("Q Table:", Q)

traci.close()