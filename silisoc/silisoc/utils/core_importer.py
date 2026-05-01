"""
Core Importer is a utility module for converting a fusesoc
core into a simple Python data structure.

It loads the core using FuseSoC and extracts its metadata.
"""

from fusesoc.config import Config
from fusesoc.fusesoc import Fusesoc

# cores for which we've already created a design object,
# to avoid creating multiple design objects for the same core
core_lib = {}


def _initialize_fusesoc(config_path: str | None = None) -> Fusesoc:
    return Fusesoc(Config(config_path))


class SimpleDesign:
    """A simple design object that mimics DesignSchema interface for basic compatibility."""

    def __init__(self, name: str = None):
        self.name = name
        self.version = None
        self.filesets = {}
        self.subdesigns = []

    def add_fileset(self, name: str):
        """Add a fileset to this design."""
        if name not in self.filesets:
            self.filesets[name] = {"files": []}

    def add_file(self, filepath: str, fileset: str = "default"):
        """Add a file to a fileset."""
        if fileset not in self.filesets:
            self.add_fileset(fileset)
        self.filesets[fileset]["files"].append(filepath)

    def add_subdesign(self, design):
        """Add a sub-design dependency."""
        self.subdesigns.append(design)


def _create_design_from_core(core) -> SimpleDesign:
    print(core.name.sanitized_name)
    design = SimpleDesign(core.name.sanitized_name.split("_")[0])
    design.version = core.name.version

    # Get export files from the core
    export_files = core.export_files
    if export_files:
        design.add_fileset("default")
        for file_info in export_files:
            # SiliconCompiler doesn't support VLT files
            if file_info.get("file_type") == "vlt":
                continue
            design.add_file(file_info.get("name"), fileset="default")

    # Add dependencies as sub-designs
    for dep in core.direct_deps:
        dep_core = dep
        if dep_core.name.sanitized_name not in core_lib:
            core_lib[dep_core.name.sanitized_name] = _create_design_from_core(dep_core)
        design.add_subdesign(core_lib[dep_core.name.sanitized_name])

    return design


def core_to_design(core_vlnv: str, config_path: str | None = None) -> SimpleDesign:
    fs = _initialize_fusesoc(config_path)
    core = fs.get_core(core_vlnv)

    # search depedency tree and create a design object for
    # each core, bottom up

    design = _create_design_from_core(core)
    display_design_tree(design)
    return design


def display_design_tree(design: SimpleDesign, indent: int = 0):
    print(" " * indent + f"{design.name} (version {design.version})")
    for subdesign in design.subdesigns:
        display_design_tree(subdesign, indent + 4)
