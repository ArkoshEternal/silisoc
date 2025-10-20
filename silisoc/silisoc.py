"""
Program which translates a fusesoc target into 
instructions for a siliconcompiler run.
"""
import os
import sys
import argparse
import siliconcompiler
import fusesoc
import subprocess
import git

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
    home_dir = git.Repo('.', search_parent_directories=True).working_tree_dir

    # Temporary Behavior to Validate Imports
    p = subprocess.run(["fusesoc", "run", f"--target={args.fusesoc_target}", args.fusesoc_core], capture_output=True, text=True, cwd=home_dir)
    if p.returncode != 0:
        print("Fusesoc run failed:")
        print(p.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()