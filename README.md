# SiliSoC
Enabling [Silicon Compiler](https://github.com/siliconcompiler/siliconcompiler)'s ingestion of [FuseSoC](https://github.com/olofk/fusesoc)'s EDAM file format. 

## Overview
Bringing up fusesoc -> siliconcompiler for (https://github.com/olofk/serv)[https://github.com/olofk/serv] as a proof of concept, with an initial focus on: 

  - Vivado Synthesis and Elaboration
  - Verilator Simulation
  - Yosys Synthesis

with an iterative model of adding new tools. 

## Initial Exclusions
  - modifications to edam file format
  - proprietary simulators
  - proprietary pdks
