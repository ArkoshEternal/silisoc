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
