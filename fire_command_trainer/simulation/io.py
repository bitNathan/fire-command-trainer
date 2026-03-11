from . import models
import os
import errno
import yaml


def load_structure(path: str):
    """load a Structure object"""
    if not os.path.exists(path):
        raise FileNotFoundError(
            errno.ENOENT, os.strerror(errno.ENOENT), path
        )
    with open(path, "r") as f:
        data = yaml.safe_load(f)

    return models.Structure.from_dict(data)


def write_structure(struct: models.Structure, path: str):
    """Write a Structure object to a YAML file."""
    with open(path, "w") as f:
        yaml.safe_dump(struct.to_dict(), f)
