import importlib
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
UTILS_DIR = REPO_ROOT / "silisoc" / "silisoc" / "utils"

sys.path.insert(0, str(UTILS_DIR))

core_importer = importlib.import_module("core_importer")
core_to_design = core_importer.core_to_design
display_design_tree = core_importer.display_design_tree


@pytest.fixture
def test_config(tmp_path):
    config_path = tmp_path / "fusesoc.conf"
    config_path.write_text(
        "\n".join(
            [
                "[library.serv]",
                f"location = {REPO_ROOT / 'serv'}",
                f"sync-uri = {REPO_ROOT / 'serv'}",
                "sync-type = local",
                "auto-sync = true",
                "",
                "[library.opentitan]",
                f"location = {REPO_ROOT / 'opentitan'}",
                f"sync-uri = {REPO_ROOT / 'opentitan'}",
                "sync-type = local",
                "auto-sync = true",
                "",
            ]
        )
    )
    return config_path


def test_core_importer_serv(test_config):
    core_vlnv = "::serv:1.3.0"
    design = core_to_design(core_vlnv, config_path=str(test_config))
    display_design_tree(design)


def test_core_import_opentitan(test_config):
    core_vlnv = "lowrisc:systems:chip_earlgrey_asic:0.1"
    design = core_to_design(core_vlnv, config_path=str(test_config))
    display_design_tree(design)