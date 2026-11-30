from pywr.core import Model
from pywr.nodes import Input, Output
from pywr.recorders import NumpyArrayNodeRecorder

# Create the model
model = Model(
    start = "2020-01-01",
    end = "2020-01-05", 
    timestep = 1
)

# Create the river node
river = Input(
    model,
    name="River",
    max_flow = 5
)

# Create the town demand node
town = Output(
    model,
    name = "Town",
    max_flow = 8,
    cost = -10
)

# Connect the nodes
river.connect (town)

#Record water supplied to the town
recorder = NumpyArrayNodeRecorder (
    model,
    town,
    name = "Town Supply"
)

# Run the model
model.run()

# Display the resutls
print("Daily water supply (ML/day):")
print(recorder.data)

assert (abs(recorder.data - 5.0) < 1e-6).all()

print("Pywr solver test passed.")