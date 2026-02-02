"""
Core Importer is a utility module for converting a fusesoc
core into a SiliconCompiler library. 

It generates an EDAM file for the specified core and target, then
ingests that EDAM into a SiliconCompiler Design Schema object and returns it.
"""
from siliconcompiler import Config
from fusesoc.fusesoc import Fusesoc
from siliconcompiler import  Design

def import_core(core_name: str) -> Design:
    from silisoc.main import generate_edam, siliconcompiler_ingest

    edam = generate_edam()
    design = siliconcompiler_ingest(edam)
    return design



