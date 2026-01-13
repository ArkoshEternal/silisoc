from fusesoc.config import Config
from fusesoc.fusesoc import Fusesoc
from fusesoc.main import _get_core
from fusesoc.utils import yaml_fread
from pprint import pprint

from siliconcompiler import DesignSchema

from pathlib import Path

ROOT_DIR = Path(__file__).parents[1]
WORK_ROOT = ROOT_DIR / "fusesoc_work_root"

def generate_edam() -> dict:
    CORE_NAME = "serv"
    TARGET = "lint"

    config = Config()

    setattr(config, "args_cores_root", [CORE_NAME])
    setattr(config, "args_work_root", WORK_ROOT)
    config.no_export = True

    fs = Fusesoc(config)

    core = _get_core(fs, "serv")

    flags = { "target": TARGET }

    flags = dict(core.get_flags(flags["target"]), **flags)

    # This isn't the nicest way to get an EDAM,
    # but it works for now
    edam_file, _ = fs.get_backend(core, flags, [])
    return yaml_fread(edam_file)


def siliconcompiler_ingest(edam: dict):

    design = DesignSchema("serv")

    SERV_ROOT = ROOT_DIR / "serv"
    design.set_dataroot("serv_root", str(SERV_ROOT))
    design.set_topmodule(edam["toplevel"], fileset = "core")


    with design.active_dataroot("serv_root"), design.active_fileset("core"):
        files = (
            file_info["name"] for file_info in edam["files"]
            # SiliconCompiler doesn't support VLT files
            if file_info["file_type"] != "vlt"
        )
        for file in files:
            path = (WORK_ROOT / file).resolve().relative_to(SERV_ROOT)
            design.add_file(path)

    design.write_manifest("manifest.json")


def main():
    edam = generate_edam()
    pprint(edam)
    siliconcompiler_ingest(edam)

if __name__ == "__main__":
    main()
