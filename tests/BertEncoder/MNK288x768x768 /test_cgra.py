"""
Copyright (c) 2025 ADORA
All rights reserved.

This module contains a cocotb testbench for running a CGRA kernel with pytest

"""
import itertools
import logging
import os
import random

########### 
## Import from cocotb
###########
import os
import logging
from typing import List
import numpy as np
from numpy import ndarray
# import tensorflow as tf
import torch

import cocotb
# from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer
from cocotb.regression import TestFactory
from cocotb.utils import get_sim_time
# from cocotbext.axi import AxiBus, AxiMaster, AxiLiteBus, AxiLiteMaster, AxiRam

## set path for  cgra_test_pylib
from test_runif import (
    DeviceInfo,
    DeviceData,
    DeviceConfig,
    DeviceStream,
    DeviceRuntime,
    Axi4LiteTb,
)
import test_runif

## ================================
## Import from kernel function py
## ================================
# @zwzhong
from matmul_0 import matmul_0 as CGRA_call_function
# from matmul_0 import matmul_1 as CGRA_call_function

tests_dir = os.path.dirname(__file__)

# ==============================
# Main cocotb coroutine
# ==============================


def random_init_bf16(shape):
    size = torch.prod(torch.tensor(shape)).item()
    data = torch.arange(size, dtype=torch.int32) % 256
    bf16_tensor = data.reshape(shape).to(torch.bfloat16)
    return bf16_tensor.view(torch.uint16).cpu().numpy()

# ==============================
# Main cocotb coroutine
# ==============================
async def cgra_run_top(dut) -> None:
    """
    Run a CGRA kernel test.

    Args:
        dut: cocotb DUT object (Design Under Test).
    """
    # Reset DUT
    axibus = Axi4LiteTb(dut)
    await axibus.cycle_reset()
    axibus.log.info("[ADORA] Starting CGRA kernel test (matmul)")

    # set log level
    # axibus.log.setLevel(logging.WARNING)
    # logging.getLogger("cocotb.test_cgra.axi").disabled = True
    logging.getLogger("cocotb.test_cgra.axi").setLevel(logging.INFO)
    logging.getLogger("cocotb.test_cgra.axil").disabled = True
    # logging.getLogger("cocotb.test_cgra.axil").setLevel(logging.WARNING)
    # axibus.log.setLevel(logging.DEBUG)
    # logging.getLogger("cocotb.test_cgra.axil").setLevel(logging.INFO)
    # logging.getLogger("cocotb.test_cgra.axil").disabled = True

    # Prepare test data
    a = random_init_bf16((576, 768))
    b = random_init_bf16((768, 768))
    c = random_init_bf16((576, 768))

    # @zwzhong
    # Register device
    # device1 = DeviceInfo(
    #     unit_num=1,
    #     unit_iob_regs=4,
    #     unit_pe_address=0x20000,
    #     unit_spm_address=0x10000,
    #     config_start_address=0x40000,
    #     config_end_address=0x40400,
    #     reg_cfg_en=2,
    #     reg_exe_start=7,
    #     reg_exe_done=8
    # )
    base_dir = os.path.dirname(os.path.abspath(__file__))
    reg_json_path = os.path.join(base_dir, "../../../../rtl/spec/axilite_spec.json")
    adg_json_path = os.path.join(base_dir, "../../../../rtl/spec/vitra_cgra_adg.json")
    device1 = test_runif.create_device_info_factory(reg_json_path=reg_json_path,adg_json_path=adg_json_path)

    runtime = DeviceRuntime(
        dut=dut,
        axi=axibus.axi,
        axil=axibus.axil,
        axi_size=axibus.axi.write_if.max_burst_size
        )

    runtime.add_device(device1)

    # Start kernel execution
    start_time = get_sim_time(units="ns")
    await CGRA_call_function(runtime, a, b, c)

    await runtime.synchronize_all()  
    await RisingEdge(dut.clk)

    end_time = get_sim_time(units="ns")
    axibus.log.info(f"Sim time: {end_time - start_time} ns")
    # @zwzhong
    # axibus.log.info(f"output_vec: {output_vec}")


# ==============================
# TestFactory registration
# ==============================
if cocotb.SIM_NAME:
    factory = TestFactory(cgra_run_top)
    factory.generate_tests()

# if __name__ == "__main__":
#     cgra_run_top
    