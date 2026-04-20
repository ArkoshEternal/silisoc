import pytest
import os
import sys
sys.path.append("/home/arkosh/repos/silisoc/silisoc/utils")
from coretodesign import core_to_design, display_design_tree

def test_core_importer_serv():
    
    core_vlnv = "::serv:1.3.0"
    os.chdir("/home/arkosh/repos/silisoc/")
    design = core_to_design(core_vlnv)
    display_design_tree(design)

def test_core_import_opentitan(): 
    core_vlnv = "lowrisc:systems:chip_earlgrey_asic:0.1"
    os.chdir("/home/arkosh/repos/silisoc/")
    design = core_to_design(core_vlnv)
    display_design_tree(design)