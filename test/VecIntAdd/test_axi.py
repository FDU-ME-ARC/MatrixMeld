"""

Copyright (c) 2020 Alex Forencich

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE.

"""

from test_runif import DeviceInfo, DeviceData, DeviceConfig, DeviceStream, DeviceRuntime
from typing import List
import numpy
import asyncio
import itertools
import logging
import os
import random

import cocotb_test.simulator
import pytest

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer
from cocotb.regression import TestFactory

from cocotbext.axi import AxiBus, AxiMaster, AxiLiteBus, AxiLiteMaster, AxiRam

def split_16bit(value):
    return [value & 0xFF, value >> 8]

def get_halfword(value):
    if not isinstance(value, int):
        raise TypeError("Input must be an integer")

    result = []
    while value > 0:
        result.append(value & 0xFFFF)
        value >>= 16

    if not result:
        result.append(0x0000) 

    # byte_list = []
    # for halfword in result:
    #     byte_list.append((halfword >> 8) & 0xFF)  # high byte
    #     byte_list.append(halfword & 0xFF)         # low byte

    if(len(result) == 1):
        result.append(0x00)
        result.reverse()

    return bytearray(result)

def get32bByteArray(int_list):
    if not isinstance(int_list, list):
        raise TypeError("Input must be a list of integers")

    result = bytearray()
    for val in int_list:
        if not isinstance(val, int):
            raise TypeError("All elements in the list must be integers")
        result.extend(val.to_bytes(4, byteorder='little', signed=False))

    return result

def get32bFromByteArray(byte_array):
    if not isinstance(byte_array, (bytearray, bytes)):
        raise TypeError("Input must be a bytearray or bytes")

    if len(byte_array) % 4 != 0:
        raise ValueError("Length of byte array must be a multiple of 4")

    result = []
    for i in range(0, len(byte_array), 4):
        val = int.from_bytes(byte_array[i:i+4], byteorder='little', signed=False)
        result.append(val)

    return result

def ConvertConfigToByteArray(config_values):
    config = bytearray()
    for value in config_values:
        config.extend(split_16bit(value))

    return config 


class TB:
    def __init__(self, dut):
        self.dut = dut

        self.log = logging.getLogger("cocotb.tb")
        self.log.setLevel(logging.DEBUG)

        cocotb.start_soon(Clock(dut.clk, 2, units="ns").start())

        self.axi = AxiMaster(AxiBus.from_prefix(dut, "axi"), dut.clk, dut.rst)
        self.axil = AxiLiteMaster(AxiLiteBus.from_prefix(dut, "axil"), dut.clk, dut.rst)
        # self.axi_ram = AxiRam(AxiBus.from_prefix(dut, "axi"), dut.clk, dut.rst, size=2**16)

        # self.axi_ram.write_if.log.setLevel(logging.DEBUG)
        # self.axi_ram.read_if.log.setLevel(logging.DEBUG)

    def set_idle_generator(self, generator=None):
        if generator:
            self.axi.write_if.aw_channel.set_pause_generator(generator())
            self.axi.write_if.w_channel.set_pause_generator(generator())
            self.axi.read_if.ar_channel.set_pause_generator(generator())

            self.axil.write_if.aw_channel.set_pause_generator(generator())
            self.axil.write_if.w_channel.set_pause_generator(generator())
            self.axil.read_if.ar_channel.set_pause_generator(generator())


    def set_backpressure_generator(self, generator=None):
        if generator:
            self.axi.write_if.b_channel.set_pause_generator(generator())
            self.axi.read_if.r_channel.set_pause_generator(generator())
            self.axil.write_if.b_channel.set_pause_generator(generator())
            self.axil.read_if.r_channel.set_pause_generator(generator())


    async def cycle_reset(self):
        self.dut.rst.setimmediatevalue(0)
        await RisingEdge(self.dut.clk)
        await RisingEdge(self.dut.clk)
        self.dut.rst.value = 1
        await RisingEdge(self.dut.clk)
        await RisingEdge(self.dut.clk)
        self.dut.rst.value = 0
        await RisingEdge(self.dut.clk)
        await RisingEdge(self.dut.clk)

"""
dtype
i int32
I uint32
f fp32
更多见struct.pack(fmt)
"""

async def aux_stream1(stream: DeviceStream, config: List[DeviceConfig], ptrs: List[DeviceData], data: List):
    await stream.apply(config)
    await stream.config(config_id=0)
    await stream.memcpyHostToDevice(d_data=ptrs[0], h_data=data[0])
    await stream.memcpyHostToDevice(d_data=ptrs[1], h_data=data[1])
    # h_data是list时，dtype必要， size=None 默认传输全部h_data，效率最高(没有切片开销)
    # await stream.memcpyHostToDevice(d_data=ptrs[0], h_data=data[0], size = None, dtype='i')
    # await stream.memcpyHostToDevice(d_data=ptrs[1], h_data=data[1], size = None, dtype='i')
    await stream.execution_start()
    # await stream.execution_finish()
    await stream.memcpyDeviceToHost(d_data=ptrs[2], h_data=data[2], size=80)
    await stream.release()
    return

async def aux_stream2(stream: DeviceStream, config_id:int, ptrs: List[DeviceData], data: List):
    await stream.config(config_id=0)
    await stream.memcpyHostToDevice(d_data=ptrs[0], h_data=data[0])
    await stream.memcpyHostToDevice(d_data=ptrs[1], h_data=data[1])
    # h_data是list时，dtype必要， size=None 默认传输全部h_data，效率最高(没有切片开销)
    # await stream.memcpyHostToDevice(d_data=ptrs[0], h_data=data[0], size = None, dtype='i')
    # await stream.memcpyHostToDevice(d_data=ptrs[1], h_data=data[1], size = None, dtype='i')
    await stream.execution_start()
    # await stream.execution_finish()
    await stream.memcpyDeviceToHost(d_data=ptrs[2], h_data=data[2], size=80)
    return


async def test_CGRA(dut, idle_inserter=None, backpressure_inserter=None, size=None):

    if size is None:
        size = max_burst_size

    tb = TB(dut)
    await tb.cycle_reset()

    # tb.log.debug("debug1  %d",size)
    # tb.log.info("info1 %d",size)
    device1 = DeviceInfo(
        unit_num=1,
        unit_iob_regs=2,
        unit_pe_address=0x20000,
        unit_spm_address=0x10000,
        config_start_address=0x20000,
        config_end_address=0x30000,
        reg_cfg_en=2,
        reg_exe_start=5,
        reg_exe_done=6
    )

    runtime = DeviceRuntime(
        dut=dut,
        axi=tb.axi,
        axil=tb.axil,
        axi_size=size
        )
    runtime.add_device(device1)

    config_values = [
        0x0001, 0x0120, 0x0261,
  		0x0000, 0x0000, 0x02a8,
  		0x0002, 0x0000, 0x02b0,

  		0x2800, 0x5000, 0x02e8,
  		0x0000, 0x0000, 0x02e9,
  		0x0000, 0x0000, 0x02ea,
  		0x0000, 0x0882, 0x02eb,
  		0x0020, 0x0000, 0x02ec,

  		0x2000, 0x5000, 0x02f0,
  		0x0000, 0x0000, 0x02f1,
  		0x0000, 0x0000, 0x02f2,
  		0x0000, 0x0002, 0x02f3,

  		0x2000, 0x5000, 0x02f8,
  		0x0000, 0x0000, 0x02f9,
  		0x0000, 0x0000, 0x02fa,
  		0x0000, 0x0002, 0x02fb,]

    config_ping = [ 
        0x0020, 0x0000, 0x02ec,
        0x0000, 0x0002, 0x02f3,
        0x0000, 0x0002, 0x02fb,
    ]   

    config_pong = [ 
        0x1020, 0x0000, 0x02ec,
        0x1000, 0x0002, 0x02f3,
        0x1000, 0x0002, 0x02fb,
    ]   
 
    data_ptr1 = DeviceData(0x18000,256)
    data_ptr2 = DeviceData(0x10000,256)
    data_ptr3 = DeviceData(0x12000,256)


    config1 = DeviceConfig(
        config_values=config_values,
        iob_en=[0x00,0x1c],
        data_ptr=[data_ptr1,data_ptr2,data_ptr3]
    )
    # a = get32bByteArray([x % 256 for x in range(20)])
    # b = get32bByteArray([x % 256 for x in range(20,40)])
    
    a = numpy.array([x % 256 for x in range(80)], dtype=numpy.int32)
    b = numpy.array([x % 256 for x in range(80,160)], dtype=numpy.int32)
    c = numpy.zeros(80,dtype=numpy.int32)
    print("a",a.shape,a.dtype,a)
    print("b",b.shape,b.dtype,b)
    print("c",c.shape,c.dtype,c)

    streams = []

    #情况一，创建流后，每次apply，release之间只执行一次
    for i in range(2):
        streams.append(runtime.create_stream())
        # a.append([x % 256 for x in range(i*40,i*40+20)])
        # b.append([x % 256 for x in range(i*40+20,i*40+40)])
        t1=i*20
        await aux_stream1(
            stream=streams[i],
            config=[config1],
            ptrs=[data_ptr1,data_ptr2,data_ptr3],
            data=[a[t1:t1+20],b[t1:t1+20],c[t1:t1+20]]
        )

    for stream in streams:
        await stream.synchronize()

    #情况二，创建单个流，每次apply，release之间执行多次
    stream_tmp = runtime.create_stream()
    await stream_tmp.apply([config1, config2, config3])
    for i in range(2,4):
        t1=i*20
        await aux_stream2(
            stream=stream_tmp,
            config_id=1+i%2,
            ptrs=[data_ptr1,data_ptr2,data_ptr3],
            data=[a[t1:t1+20],b[t1:t1+20],c[t1:t1+20]]
        )
    await stream_tmp.release()
    await stream_tmp.synchronize()



    print("a",a.shape,a.dtype,a)
    print("b",b.shape,b.dtype,b)
    print("c",c.shape,c.dtype,c)

    await RisingEdge(dut.clk)
    await RisingEdge(dut.clk)


def cycle_pause():
    return itertools.cycle([1, 1, 1, 0])


if cocotb.SIM_NAME:
    data_width = len(cocotb.top.axi_wdata)
    byte_lanes = data_width // 8
    max_burst_size = (byte_lanes-1).bit_length()
    print("[mion] data_width: %d", data_width)
    print("[mion] byte_lanes: %d", byte_lanes)
    print("[mion] max_burst_size: %d", max_burst_size)

    factory = TestFactory(test_CGRA)
    factory.generate_tests()

    # for test in [test_CGRA]:
    #     factory = TestFactory(test)
    #     factory.add_option("idle_inserter", [None, cycle_pause])
    #     factory.add_option("backpressure_inserter", [None, cycle_pause])
    #     factory.add_option("size", [None]+list(range(max_burst_size)))
    #     factory.generate_tests()

    # for test in [run_test_write, run_test_read]:
    # for test in [run_test_write]:
    #     factory = TestFactory(test)
    #     factory.add_option("idle_inserter", [None, cycle_pause])
    #     factory.add_option("backpressure_inserter", [None, cycle_pause])
    #     factory.add_option("size", [None]+list(range(max_burst_size)))
    #     factory.generate_tests()

    # for test in [run_test_write_words, run_test_read_words]:
    # # for test in [run_test_read_words]:
    #     factory = TestFactory(test)
    #     factory.generate_tests()

    # factory = TestFactory(run_stress_test)
    # factory.generate_tests()


# cocotb-test

tests_dir = os.path.dirname(__file__)


# @pytest.mark.parametrize("data_width", [8, 16, 32])
@pytest.mark.parametrize("data_width", [64])
def test_axi(request, data_width):
    dut = "test_axi"
    tram = "TramWithAxi"
    module = os.path.splitext(os.path.basename(__file__))[0]
    toplevel = dut

    verilog_sources = [
        os.path.join(tests_dir, f"{dut}.v"),
        os.path.join(tests_dir, f"{tram}.v"),
    ]

    parameters = {}

    parameters['DATA_WIDTH'] = data_width
    parameters['ADDR_WIDTH'] = 18
    parameters['STRB_WIDTH'] = parameters['DATA_WIDTH'] // 8
    parameters['ID_WIDTH'] = 6
    parameters['AWUSER_WIDTH'] = 1
    parameters['WUSER_WIDTH'] = 1
    parameters['BUSER_WIDTH'] = 1
    parameters['ARUSER_WIDTH'] = 1
    parameters['RUSER_WIDTH'] = 1

    parameters['AXIL_DATA_WIDTH'] = 8
    parameters['AXIL_DATA_WIDTH'] = 8


    extra_env = {f'PARAM_{k}': str(v) for k, v in parameters.items()}

    sim_build = os.path.join(tests_dir, "sim_build",
        request.node.name.replace('[', '-').replace(']', ''))

    cocotb_test.simulator.run(
        python_search=[tests_dir],
        verilog_sources=verilog_sources,
        toplevel=toplevel,
        module=module,                  
        parameters=parameters,
        sim_build=sim_build,
        extra_env=extra_env,
    )
