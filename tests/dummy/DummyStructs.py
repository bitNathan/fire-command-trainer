from fire_command_trainer.simulation import models

emptyStruct = models.Structure()

default_mat = models.Material(
    "default",
    1.0
)

kitchen = models.Room(
    "kitchen",
    [
        (0.0, 0.0),
        (1.0, 0.0),
        (0.0, 1.0),
    ],
    default_mat,
    default_mat,
)

living_room = models.Room(
    "living_room",
    [
        (2.0, 0.3),
        (17.0, 0.0),
        (0.0, 14.0),
    ],
    default_mat,
    default_mat,
)

minimalStruct = models.Structure(
    rooms={
        "kitchen": kitchen,
        "living_room": living_room
    }
)