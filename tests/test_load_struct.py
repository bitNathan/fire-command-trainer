from fire_command_trainer.simulation.io import load_structure
import os
import pytest

def test_load_minimal_struct():
    p = os.path.join(os.getcwd(), "fire_command_trainer", "data", "minimal-struct.yaml")
    struct = load_structure(p)
    
    assert len(struct.rooms) == 2
    assert type(struct.id) == str
    assert struct.adjacency  # check is initialized / not empty

    assert "kitchen" in struct.rooms
    assert "living_room" in struct.rooms
    
    assert not struct.fire.burning_ids  # nothing is burning yet


def test_fail_to_load_file():
    with pytest.raises(expected_exception=FileNotFoundError):
        load_structure("fake_file.txt")
