import traci

# START SUMO

sumoCmd = [
    "sumo-gui",
    "-c",
    "../config/simulation.sumocfg"
]

traci.start(sumoCmd)

# INITIAL STEP

traci.simulationStep()
# TRAFFIC LIGHT ID

tls_id = "C"

# SIMULATION LOOP

step = 0
total_queue = 0

while step < 600:

    traci.simulationStep()

    # GET QUEUE LENGTHS

    north_queue = traci.edge.getLastStepHaltingNumber("N2C")
    south_queue = traci.edge.getLastStepHaltingNumber("S2C")

    east_queue = traci.edge.getLastStepHaltingNumber("E2C")
    west_queue = traci.edge.getLastStepHaltingNumber("W2C")

    ns_queue = north_queue + south_queue
    ew_queue = east_queue + west_queue
    total_queue += ns_queue + ew_queue

    # CURRENT SIGNAL PHASE

    current_phase = traci.trafficlight.getPhase(tls_id)

    # SIMPLE ADAPTIVE CONTROL

    # PHASE 0 = NORTH-SOUTH GREEN
    # PHASE 2 = EAST-WEST GREEN

    if ns_queue > ew_queue + 5:

        traci.trafficlight.setPhase(tls_id, 0)

    elif ew_queue > ns_queue + 5:

        traci.trafficlight.setPhase(tls_id, 2)

    step += 1


average_queue = total_queue / 600

print("Adaptive Average Queue:", average_queue)

traci.close()