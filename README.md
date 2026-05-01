# SiliSoC
Enabling [FuseSoC](https://github.com/olofk/fusesoc) with [SiliconCompiler](https://github.com/siliconcompiler/siliconcompiler)'s backend

## Overview
Bringing up fusesoc -> siliconcompiler for <https://github.com/olofk/serv> as a proof of concept, with an initial focus on:

  - Vivado Synthesis and Elaboration
  - Verilator Simulation
  - Verilator Lint

with an iterative model of adding new tools. 


## Initial Exclusions
  - modifications to edam file format
  - proprietary simulators
  - proprietary pdks

## Long Term Support 

This project serves as a proof of concept in enabling resource sharing between multiple flow tools, but is not meant to be the long term home 
of any potential solutions
