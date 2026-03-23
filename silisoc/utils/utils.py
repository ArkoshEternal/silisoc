""" Utility Functions for Silisoc """

from fusesoc.fusesoc import Fusesoc
from fusesoc.config import Config
from pathlib import Path

def initialize_fusesoc(config_path: str | None = None) -> Fusesoc:
    """Initialize and return a Fusesoc instance with default configuration."""
    config = Config(path=config_path)
    fs = Fusesoc(config)
    return fs 