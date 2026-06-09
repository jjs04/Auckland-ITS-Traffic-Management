import traci

# START SUMO

sumoCmd = [
    "sumo-gui",
    "-c",
    "../config/simulation.sumocfg"
]

traci.start(sumoCmd)

# SIMULATION LOOP

step = 0
total_queue = 0

while step < 600:

    traci.simulationStep()
    north_queue = traci.edge.getLastStepHaltingNumber("N2C")
    south_queue = traci.edge.getLastStepHaltingNumber("S2C")

    east_queue = traci.edge.getLastStepHaltingNumber("E2C")
    west_queue = traci.edge.getLastStepHaltingNumber("W2C")

    ns_queue = north_queue + south_queue
    ew_queue = east_queue + west_queue

    total_queue += ns_queue + ew_queue

    step += 1

average_queue = total_queue / 600

print("Fixed Average Queue:", average_queue)

traci.close()