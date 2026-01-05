from ai2thor.controller import Controller
from PIL import Image

controller = Controller(scene="FloorPlan1")

event = controller.step(action="MoveAhead")
print(event.metadata["agent"]["position"])
rgb = event.frame  # numpy array
Image.fromarray(rgb).save("frame1.png")

event = controller.step(action="RotateLeft")
print(event.metadata["agent"]["position"])
rgb = event.frame  # numpy array
Image.fromarray(rgb).save("frame2.png")

controller.stop()


