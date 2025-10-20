"""
Python script takes in a fusesoc target and core and then 
builds a siliconcompiler command to run it
"""
import os
import sys
import argparse
import siliconcompiler
import fusesoc
from fusesoc.coremanager import CoreManager
from fusesoc.provider import get_providers
from fusesoc import utils
from fusesoc import config
from fusesoc import error

def parse_args(): 
    """ 
    Expects positional arguments like so: 
    silisoc.py <fusesoc_target> <fusesoc_core> 
    """
    argparser = argparse.ArgumentParser(description='Run siliconcompiler with fusesoc core and target')
    argparser.add_argument('fusesoc_target', type=str, help='fusesoc target to use')
    argparser.add_argument('fusesoc_core', type=str, help='fusesoc core to use')

    return argparser.parse_args()

def main():
    """ 
    Main function to parse args, setup fusesoc and siliconcompiler, and run the flow
    """
    args = parse_args()

    


if __name__ == "__main__":
    main()