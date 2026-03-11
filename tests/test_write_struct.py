from fire_command_trainer.simulation.io import write_structure
from dummy.DummyStructs import emptyStruct, minimalStruct
from fire_command_trainer.simulation.models import Structure, Room

def assert_data_equals_object(data:dict, obj:Structure):

    assert data["id"] == obj.id
    assert len(data["rooms"]) == len(obj.rooms)
    assert data["adjacency"] == obj.adjacency
    assert data["fire"] == obj.fire
    assert data["metadata"] == obj.metadata


def test_writing_empty_struct():
    assert_data_equals_object(
        emptyStruct.to_dict(),
        emptyStruct
    )


def test_writing_minimal_struct():
    assert_data_equals_object(
        minimalStruct.to_dict(),
        minimalStruct
    )
