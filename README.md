# MatrixMeld: Tensor Dataflow Optimization on a CGRA-Overlayed DNN Accelerator
MatrixMeld is a framework for exploring and optimizing tensor dataflows on a coarse-grained reconfigurable array (CGRA) overlay for DNN workloads. It includes a lightweight compiler toolchain, RTL for an AXI-connected CGRA, and cocotb-based tests.

## Directories:
- **`rtl`**
RTL implementation of an 8×16 CGRA with an AXI interface.

- **`test`**
Cocotb-based testbenches and example workloads for the CGRA.

- **`toolchain`**
Parses ONNX/Linalg or C programs, lowers them to a CDFG, performs mapping to the CGRA, and emits an executable/binary for the fabric.

#### If you have any issues related to this repository, please don't hesitate to get in touch!

## Build
Prerequisites: python, pip, GNU Make

- **Verilator:** v5.041 (development revision)
- or **Icarus Verilog:** No strict version limit (newer versions are recommended)

Python package:

```
pip install cocotbext-axi==0.1.26 cocotb==1.9.2
```
Note: You can run the tests with the RTL under rtl/ without installing the compiler.

You can run 'test' directly with the architecture in 'rtl' dir, without compiler installed.
If you want to run compiling flow, go to 'toolchain/cgra-compiler', install by reading readme.md in cgra-toolchain repo.



## Run

### Option A: Run Tests Only (no compiler)

#### 1.Install the AXI cocotb extension:
```
pip install cocotbext-axi==0.1.24
```

#### 2.Source the test environment:
```
cd test
source env.sh
```

#### 3.Run any test by cd into its directory and invoking make. For example:

```
cd BertEncoder/MNK8X768X768/Explore
make
```
Waveforms (.vcd) are generated under sim_build/.



### Option B: Full Flow with MLIR Compiler

#### Install the CGRA toolchain as described in its README:
``` 
toolchain/cgra-toolchain
```
Follow the instructions in that repository to complete the installation.

#### Follow the local README/instructions here

Run the MLIR → CGRA compilation for the provided example, then simulate:
```
cd test/BertEncoder/MNK8X768X768/MLIR
bash scripts.sh
cd ..
make
```