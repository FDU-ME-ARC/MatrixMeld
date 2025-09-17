# MatrixMeld : Tensor dataflow optimization framework on CGRA-overlayed DNN accelerator


## Directories:
- **`compiler`**

To handle onnx/linlag tensor format or C format applications for CGRA, to CDFG, mapping and emit executable file.

- **`rtl`**

hardware rtl of CGRA with AXI interface

- **`test`**

Cocotb based tests on CGRA.

#### If you have any issues related to this repository, please don't hesitate to get in touch!

# Build

You can run 'test' directly with the architecture in 'rtl' dir, without compiler installed.
If you want to run compiling flow, go to 'toolchain/cgra-compiler', install by reading readme.md in cgra-toolchain repo.

### test
You must install "cocotb-axi" package with following scripts:
`
pip install cocotbext-axi==0.1.24
`


### mlir compiler

go to compiler/adora-compiler, and install following its instructions


### rtl

A 8x16 CGRA's rtl is already in "rtl" dir.

# Run a test
Make sure you have installed "cocotb-axi" python package.

### Step 1: Set Up Environment Variables
source env:
```
cd test
source env.sh
```

### make to run cocotb-sim
then, you can run any tests in the dir by go into the dir and through 'make', for example:

```
cd BertEncoder/MNK8X768X768/Explore
make
```

The vcd waveform is in "sim_build" dir

If you want to compile the test from mlir, you must install the cgra-toolchain successfully.
Then go to 'MLIR' dir:
```
cd test/BertEncoder/MNK8X768X768/MLIR
bash scripts.sh
cd ..
make
```