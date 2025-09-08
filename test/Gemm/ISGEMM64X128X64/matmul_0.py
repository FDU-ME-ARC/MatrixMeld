
"""
Copyright (c) 2025 ADORA
All rights reserved.
Automatically generated file for pytest/cocotb based CGRA call function from ADORA.
Generated on: 2025-09-05 00:45:36

"""
from test_runif import DeviceData, DeviceConfig, DeviceStream, DeviceRuntime
from typing import List
from numpy import ndarray

async def aux_stream(
    stream: DeviceStream, config: List[DeviceConfig], 
    iptrs: List[DeviceData], idata: List, 
    optrs: List[DeviceData], odata: List, olen: List):
    """
    Execute a device stream workflow.

    Parameters
    ----------
    stream : DeviceStream
        The device stream instance to operate on.
    config : List[DeviceConfig]
        Configuration objects to apply before execution.
    iptrs : List[DeviceData]
        Device pointers for input buffers.
    idata : List
        Host-side input data corresponding to `iptrs`.
    optrs : List[DeviceData]
        Device pointers for output buffers.
    odata : List
        Host-side output data containers corresponding to `optrs`.
    olen : List[int]
        Expected output lengths for each output buffer.
    """
    # ------------------------------
    # 1. Apply stream configuration
    # ------------------------------
    await stream.apply(config)
    await stream.config(config_id=0)
    # ------------------------------
    # 2. Host -> Device transfer
    # ------------------------------
    for i in range(len(iptrs)):
        await stream.memcpyHostToDevice(d_data=iptrs[i], h_data=idata[i], size=len(idata[i]))
    # ------------------------------
    # 3. Execute on device
    # ------------------------------
    await stream.execution_start()
    await stream.execution_finish()
    # ------------------------------
    # 4. Device → Host transfer
    # ------------------------------
    for i in range(len(optrs)):
        await stream.memcpyDeviceToHost(d_data=optrs[i], h_data=odata[i], size=olen[i], dtype='i')

    ## await stream.release()
    return

def DeviceData_Pong(ptr : DeviceData) -> DeviceData:
    new_ptr = DeviceData(ptr.address+ptr.size, ptr.size)
    return new_ptr
  
async def aux_stream_pingpong(
    stream: DeviceStream, 
    # config: List[DeviceConfig], 
    config_id:int,
    iptrs: List[DeviceData], idata: List[ndarray], 
    optrs: List[DeviceData], odata: List, olen: List, 
    pingpong: bool):
    """
    Execute a device stream workflow.

    Parameters
    ----------
    stream : DeviceStream
        The device stream instance to operate on.
    config : List[DeviceConfig]
        Configuration objects to apply before execution.
    iptrs : List[DeviceData]
        Device pointers for input buffers.
    idata : List
        Host-side input data corresponding to `iptrs`.
    optrs : List[DeviceData]
        Device pointers for output buffers.
    odata : List
        Host-side output data containers corresponding to `optrs`.
    olen : List[int]
        Expected output lengths for each output buffer.
    pingpong : bool
        Indicates the pingpong phase(ping-phase or pong-phase)
    """
    # ------------------------------
    # 1. Apply stream configuration
    # ------------------------------     
    await stream.config(config_id=config_id)
        # ------------------------------
    # 2. Host -> Device transfer
    # ------------------------------
    for i in range(len(iptrs)):
        if(pingpong == 0):
            await stream.memcpyHostToDevice(d_data=iptrs[i], h_data=idata[i], size=len(idata[i]), depend_type=2)
        else:
            await stream.memcpyHostToDevice(DeviceData_Pong(iptrs[i]), h_data=idata[i], size=len(idata[i]), depend_type=2)

    # ------------------------------
    # 3. Execute on device
    # ------------------------------
    await stream.execution_start()
    await stream.execution_finish()
    # ------------------------------
    # 4. Device → Host transfer
    # ------------------------------
    for i in range(len(optrs)):
        if(pingpong == 0):
            await stream.memcpyDeviceToHost(d_data=optrs[i], h_data=odata[i], size=olen[i])
        else :
            await stream.memcpyDeviceToHost(DeviceData_Pong(optrs[i]), h_data=odata[i], size=olen[i])
    
    # await stream.synchronize()

    # await stream.release()
    return

async def aux_stream_pingpong_init(
    stream: DeviceStream, config: List[DeviceConfig]
    ):
    """
    Apply stream configuration
    """
    cfg_copy = list(config)
    await stream.apply(cfg_copy)  
    await stream.config(config_id=0)
    
    # await stream.release()
    return

## ===----------------------------------------------------------------------===//
## Configuration Data 
## ===----------------------------------------------------------------------===//
""" kernel: GEMMIS,  cfgNum: 287"""
cfgbit_GEMMIS = [
		0xc000, 0x0000, 0x0010,
		0x0104, 0x0080, 0x0011,
		0x0000, 0x0000, 0x0012,
		0x0000, 0x2b88, 0x0013,
		0x0080, 0x0000, 0x0014,
		0xb000, 0x0000, 0x0018,
		0x0104, 0x0080, 0x0019,
		0x0000, 0x0000, 0x001a,
		0x0000, 0x0588, 0x001b,
		0xa000, 0x0000, 0x0020,
		0xc104, 0x009f, 0x0021,
		0x0000, 0x0000, 0x0022,
		0x0000, 0x0288, 0x0023,
		0xd000, 0x0000, 0x0030,
		0x0104, 0x0080, 0x0031,
		0x0000, 0x0000, 0x0032,
		0x0000, 0x2b88, 0x0033,
		0x0000, 0x0000, 0x0034,
		0x8000, 0x0000, 0x0038,
		0x0500, 0x0080, 0x0039,
		0x0000, 0x0000, 0x003a,
		0x0000, 0x0008, 0x003b,
		0x9000, 0x0000, 0x0040,
		0xc104, 0x009f, 0x0041,
		0x0000, 0x0000, 0x0042,
		0x0000, 0x0008, 0x0043,
		0x8000, 0x0000, 0x0048,
		0x0104, 0x0080, 0x0049,
		0x0000, 0x0000, 0x004a,
		0x0000, 0x0688, 0x004b,
		0xa000, 0x0000, 0x0050,
		0x0104, 0x0080, 0x0051,
		0x0000, 0x0000, 0x0052,
		0x0000, 0x3008, 0x0053,
		0x0000, 0x0000, 0x0054,
		0x9000, 0x0000, 0x0068,
		0x0104, 0x0080, 0x0069,
		0x0000, 0x0000, 0x006a,
		0x0000, 0x0788, 0x006b,
		0x0003, 0x0010, 0x00a0,
		0x0000, 0x0010, 0x00a8,
		0x0000, 0x0004, 0x00b0,
		0x0030, 0x0038, 0x00b8,
		0x0000, 0x0020, 0x00c0,
		0x0000, 0x0010, 0x00c8,
		0x0000, 0x0010, 0x00d0,
		0x0030, 0x0030, 0x00d8,
		0x0000, 0x0002, 0x00e0,
		0x0000, 0x0002, 0x00e8,
		0x0000, 0x0000, 0x00f0,
		0x0000, 0x100a, 0x0130,
		0x0c00, 0x0000, 0x0131,
		0x0000, 0x00f5, 0x0148,
		0x0300, 0x0000, 0x0149,
		0x0010, 0x0044, 0x014a,
		0x0004, 0x0000, 0x014b,
		0x0000, 0x0100, 0x01b0,
		0x0062, 0x0000, 0x01b1,
		0x0000, 0x2000, 0x01b8,
		0x0001, 0x0000, 0x01c0,
		0x0060, 0x0000, 0x01c1,
		0x0000, 0x3000, 0x01c8,
		0x000c, 0x0000, 0x01c9,
		0x8200, 0x0100, 0x01d0,
		0x0000, 0x3002, 0x01d8,
		0x000c, 0x0000, 0x01d9,
		0x0000, 0x2000, 0x01e0,
		0x0040, 0x0000, 0x01e1,
		0x0000, 0x0000, 0x01e8,
		0x0062, 0x0000, 0x01e9,
		0x0000, 0xa00a, 0x0230,
		0x1400, 0x0000, 0x0231,
		0x0000, 0x500c, 0x0250,
		0x1300, 0x0000, 0x0251,
		0x0000, 0x100c, 0x0258,
		0x2100, 0x0000, 0x0259,
		0x0000, 0x400a, 0x0260,
		0x0900, 0x0000, 0x0261,
		0x0001, 0x0000, 0x02c0,
		0x0062, 0x0000, 0x02c1,
		0x4000, 0x3000, 0x02c8,
		0x0000, 0x4000, 0x02d0,
		0x006c, 0x0000, 0x02d1,
		0x0300, 0x0001, 0x02d8,
		0x0080, 0x0000, 0x02d9,
		0x0000, 0x1000, 0x02e0,
		0x0020, 0x0000, 0x02e1,
		0x0008, 0x0100, 0x02e8,
		0x0060, 0x0000, 0x02e9,
		0x0000, 0x4000, 0x02f0,
		0x000c, 0x0000, 0x02f1,
		0x0000, 0x8000, 0x02f8,
		0x0040, 0x0000, 0x02f9,
		0x0000, 0x500c, 0x0350,
		0x2100, 0x0000, 0x0351,
		0x0000, 0x000a, 0x0360,
		0x0c00, 0x0000, 0x0361,
		0x0000, 0x020c, 0x0368,
		0x1300, 0x0000, 0x0369,
		0x0000, 0xa00c, 0x0378,
		0x1300, 0x0000, 0x0379,
		0x0000, 0x0002, 0x03d0,
		0x0010, 0x0000, 0x03d1,
		0x0028, 0x0000, 0x03d9,
		0x0008, 0x8000, 0x03e0,
		0x0069, 0x0000, 0x03e1,
		0x0000, 0x3002, 0x03e8,
		0x0001, 0x0000, 0x03e9,
		0x0002, 0x3000, 0x03f0,
		0x0070, 0x0000, 0x03f1,
		0x4000, 0xc000, 0x03f8,
		0x0061, 0x0000, 0x03f9,
		0x0300, 0xa100, 0x0400,
		0x0080, 0x0000, 0x0401,
		0x0000, 0x2000, 0x0408,
		0x0004, 0x0000, 0x0409,
		0x0040, 0x0000, 0x0411,
		0x0000, 0x500c, 0x0458,
		0x0c00, 0x0000, 0x0459,
		0x0000, 0x050c, 0x0470,
		0x0b00, 0x0000, 0x0471,
		0x0000, 0x400a, 0x0480,
		0x1100, 0x0000, 0x0481,
		0x0000, 0x090c, 0x0488,
		0x1c00, 0x0000, 0x0489,
		0x0000, 0x0000, 0x04e0,
		0x0002, 0x0000, 0x04e1,
		0x0001, 0x0000, 0x04e8,
		0x000c, 0x0000, 0x04e9,
		0x0000, 0x3000, 0x04f0,
		0x006a, 0x0000, 0x04f1,
		0x0300, 0x3000, 0x04f8,
		0x0028, 0x0000, 0x04f9,
		0x0000, 0x1000, 0x0500,
		0x006a, 0x0000, 0x0501,
		0x0000, 0x8000, 0x0508,
		0x0069, 0x0000, 0x0509,
		0x0000, 0xc100, 0x0510,
		0x0060, 0x0000, 0x0511,
		0x0002, 0x3000, 0x0518,
		0x0000, 0x2000, 0x0520,
		0x0000, 0x030c, 0x0568,
		0x2400, 0x0000, 0x0569,
		0x0000, 0x070c, 0x0588,
		0x1c00, 0x0000, 0x0589,
		0x0000, 0x0a0c, 0x0590,
		0x1400, 0x0000, 0x0591,
		0x0010, 0x0000, 0x05e9,
		0x0000, 0x0000, 0x05f0,
		0x002a, 0x0000, 0x05f1,
		0x0006, 0x0000, 0x05f8,
		0x0008, 0x0000, 0x05f9,
		0x0000, 0x1000, 0x0600,
		0x000a, 0x0000, 0x0601,
		0x0000, 0x0100, 0x0608,
		0x004e, 0x0000, 0x0609,
		0x0000, 0x1000, 0x0610,
		0x0086, 0x0000, 0x0611,
		0x4002, 0x3100, 0x0618,
		0x0060, 0x0000, 0x0619,
		0x0001, 0x2000, 0x0620,
		0x0002, 0x0000, 0x0621,
		0x0000, 0xc000, 0x0628,
		0x0000, 0x0000, 0x0629,
		0x0000, 0x100a, 0x0680,
		0x1300, 0x0000, 0x0681,
		0x0000, 0x000c, 0x0688,
		0x1300, 0x0000, 0x0689,
		0x0000, 0x010c, 0x0690,
		0x1300, 0x0000, 0x0691,
		0x0000, 0x200a, 0x0698,
		0x1400, 0x0000, 0x0699,
		0x0000, 0x400c, 0x06a0,
		0x2100, 0x0000, 0x06a1,
		0x0000, 0x300a, 0x06a8,
		0x1b00, 0x0000, 0x06a9,
		0x0010, 0x0000, 0x06f0,
		0x0000, 0x0000, 0x06f8,
		0x0042, 0x0000, 0x06f9,
		0x0000, 0x0002, 0x0700,
		0x0010, 0x0000, 0x0701,
		0x0200, 0x0000, 0x0708,
		0x0010, 0x0000, 0x0709,
		0x0000, 0x8000, 0x0710,
		0x0051, 0x0000, 0x0711,
		0x0100, 0x10c0, 0x0718,
		0x004e, 0x0000, 0x0719,
		0x0000, 0x3000, 0x0720,
		0x000a, 0x0000, 0x0721,
		0x8002, 0xa000, 0x0728,
		0x0028, 0x0000, 0x0729,
		0x0300, 0x0000, 0x0730,
		0x0002, 0x0000, 0x0731,
		0x0000, 0x0000, 0x0738,
		0x0002, 0x0000, 0x0739,
		0x0000, 0x010c, 0x0788,
		0x0b00, 0x0000, 0x0789,
		0x0000, 0x300a, 0x0790,
		0x1c00, 0x0000, 0x0791,
		0x0000, 0x500a, 0x0798,
		0x1a00, 0x0000, 0x0799,
		0x0000, 0x300a, 0x07a0,
		0x1300, 0x0000, 0x07a1,
		0x0000, 0x000a, 0x07a8,
		0x2400, 0x0000, 0x07a9,
		0x0000, 0x400a, 0x07b0,
		0x2100, 0x0000, 0x07b1,
		0x0008, 0x0000, 0x0800,
		0x0000, 0x8080, 0x0808,
		0x0011, 0x0000, 0x0809,
		0x0200, 0xc000, 0x0810,
		0x0011, 0x0000, 0x0811,
		0x0000, 0x3000, 0x0818,
		0x000a, 0x0000, 0x0819,
		0x0000, 0x10c0, 0x0820,
		0x000a, 0x0000, 0x0821,
		0x0300, 0x3081, 0x0828,
		0x0004, 0x0000, 0x0829,
		0x0000, 0x3040, 0x0830,
		0x0008, 0x0000, 0x0831,
		0x0001, 0x2000, 0x0838,
		0x0009, 0x0000, 0x0839,
		0x4004, 0x3100, 0x0840,
		0x0006, 0x0000, 0x0841,
		0x0000, 0x4100, 0x0848,
		0x0001, 0x0000, 0x0849,
		0x0000, 0x4000, 0x0850,
		0x0000, 0x00f5, 0x0888,
		0x0200, 0x0000, 0x0889,
		0x0010, 0x0045, 0x088a,
		0x0004, 0x0000, 0x088b,
		0x0000, 0x500c, 0x08a0,
		0x1200, 0x0000, 0x08a1,
		0x0000, 0x00f5, 0x08a8,
		0x0200, 0x0000, 0x08a9,
		0x0010, 0x0045, 0x08aa,
		0x0004, 0x0000, 0x08ab,
		0x0000, 0x000a, 0x08b0,
		0x0a00, 0x0000, 0x08b1,
		0x0000, 0x00f5, 0x08b8,
		0x0400, 0x0000, 0x08b9,
		0x0010, 0x0043, 0x08ba,
		0x0004, 0x0000, 0x08bb,
		0x0000, 0x820a, 0x08c0,
		0x1300, 0x0000, 0x08c1,
		0x0000, 0x400a, 0x08c8,
		0x1100, 0x0000, 0x08c9,
		0x0000, 0x0000, 0x0910,
		0x0000, 0x000c, 0x0918,
		0x0000, 0x0027, 0x0920,
		0x0100, 0x0027, 0x0928,
		0x0000, 0x0023, 0x0930,
		0x0000, 0x002b, 0x0938,
		0x0000, 0x0023, 0x0940,
		0x0020, 0x0023, 0x0948,
		0x0000, 0x0008, 0x0950,
		0x0000, 0x0000, 0x0958,
		0x0000, 0x0004, 0x0960,
		0xa000, 0x0000, 0x0998,
		0x0500, 0x0080, 0x0999,
		0x0000, 0x0000, 0x099a,
		0x0000, 0x0008, 0x099b,
		0xb000, 0x0000, 0x09a0,
		0xc104, 0x009f, 0x09a1,
		0x0000, 0x0000, 0x09a2,
		0x0000, 0x0108, 0x09a3,
		0xc000, 0x0000, 0x09a8,
		0x0104, 0x0080, 0x09a9,
		0x0000, 0x0000, 0x09aa,
		0x0000, 0x0508, 0x09ab,
		0xd000, 0x0000, 0x09b0,
		0x0104, 0x0080, 0x09b1,
		0x0000, 0x0000, 0x09b2,
		0x0000, 0x2a88, 0x09b3,
		0x0000, 0x0000, 0x09b4,
		0x9000, 0x0000, 0x09b8,
		0x0500, 0x0080, 0x09b9,
		0x0000, 0x0000, 0x09ba,
		0x0000, 0x0008, 0x09bb,
		0x8000, 0x0000, 0x09d0,
		0x0500, 0x0080, 0x09d1,
		0x0000, 0x0000, 0x09d2,
		0x0000, 0x0008, 0x09d3,
		0x8000, 0x0000, 0x09e0,
		0xc104, 0x009f, 0x09e1,
		0x0000, 0x0000, 0x09e2,
		0x0000, 0x0108, 0x09e3,
	]


""" kernel: GEMMIS, ping-phase"""
cfgbit_GEMMIS_ping = [
		0xc000, 0x0000, 0x0010,
		0xb000, 0x0000, 0x0018,
		0xa000, 0x0000, 0x0020,
		0xd000, 0x0000, 0x0030,
		0x8000, 0x0000, 0x0038,
		0x9000, 0x0000, 0x0040,
		0x8000, 0x0000, 0x0048,
		0xa000, 0x0000, 0x0050,
		0x9000, 0x0000, 0x0068,
		0xa000, 0x0000, 0x0998,
		0xb000, 0x0000, 0x09a0,
		0xc000, 0x0000, 0x09a8,
		0xd000, 0x0000, 0x09b0,
		0x9000, 0x0000, 0x09b8,
		0x8000, 0x0000, 0x09d0,
		0x8000, 0x0000, 0x09e0,
	]

""" kernel: GEMMIS, pong-phase"""

cfgbit_GEMMIS_pong = [
		0xc200, 0x0000, 0x0010,
		0xb200, 0x0000, 0x0018,
		0xa080, 0x0000, 0x0020,
		0xd200, 0x0000, 0x0030,
		0x8020, 0x0000, 0x0038,
		0x9080, 0x0000, 0x0040,
		0x8200, 0x0000, 0x0048,
		0xa200, 0x0000, 0x0050,
		0x9200, 0x0000, 0x0068,
		0xa020, 0x0000, 0x0998,
		0xb080, 0x0000, 0x09a0,
		0xc200, 0x0000, 0x09a8,
		0xd200, 0x0000, 0x09b0,
		0x9020, 0x0000, 0x09b8,
		0x8020, 0x0000, 0x09d0,
		0x8080, 0x0000, 0x09e0,
	]


async def matmul_0(runtime: DeviceRuntime, arg_0: ndarray, arg_1: ndarray, arg_2: ndarray):
    # runtime.log.info("[ADORA] Starting CGRA call (matmul_0)")
    iptrs, idata = [],[]
    optrs, odata, olen = [],[],[]
    configs, data_ptr = [],[]
    #######################################
    ### Emit GemmOp: %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "InputStationary", tile_size = array<i64: 4, 64, 4, 4>} : (memref<64x128xbf16>, memref<128x64xbf16>, memref<64x64xbf16>) -> memref<64x64xbf16>
    #######################################
    ptrs_ping, ptrs_pong = [], []
    ### Pingpong DataBlockLoadOp: %15 = ADORA.BlockLoad %arg2 [%arg4, %arg5] : memref<64x64xbf16> -> memref<4x64xbf16> , stride [4, 1] {ADORAGemm, Id = "8", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x28000, 512))
    ptrs_pong.append(DeviceData(0x28000+512, 512))
    ### Pingpong DataBlockLoadOp: %8 = ADORA.BlockLoad %arg1 [%arg3, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {ADORAGemm, Id = "4", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x2000, 128))
    ptrs_pong.append(DeviceData(0x2000+128, 128))
    ### Pingpong DataBlockLoadOp: %1 = ADORA.BlockLoad %arg0 [%arg4, %arg3] : memref<64x128xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "0", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x0, 32))
    ptrs_pong.append(DeviceData(0x0+32, 32))
    ### Pingpong LocalMemAllocOp: %19 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x8000, 512))
    ptrs_pong.append(DeviceData(0x8000+512, 512))
    ### Pingpong LocalMemAllocOp: %16 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x2a000, 512))
    ptrs_pong.append(DeviceData(0x2a000+512, 512))
    ### Pingpong LocalMemAllocOp: %22 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0xa000, 512))
    ptrs_pong.append(DeviceData(0xa000+512, 512))
    ### Pingpong LocalMemAllocOp: %25 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMIS", Pingpong}
    ptrs_ping.append(DeviceData(0x14000, 512))
    ptrs_pong.append(DeviceData(0x14000+512, 512))
    pingpong = False
    stream = runtime.create_stream(enable_prior_heap = True)
    config_GEMMIS = DeviceConfig(config_values=cfgbit_GEMMIS, iob_en=[0xee,0x13,0x9f,0x02], data_ptr=data_ptr)
    config_GEMMIS_ping = DeviceConfig(config_values=cfgbit_GEMMIS_ping, iob_en=[0xee,0x13,0x9f,0x02], data_ptr=ptrs_ping)
    config_GEMMIS_pong = DeviceConfig(config_values=cfgbit_GEMMIS_pong, iob_en=[0xee,0x13,0x9f,0x02], data_ptr=ptrs_pong)
    await aux_stream_pingpong_init(stream, [config_GEMMIS, config_GEMMIS_ping, config_GEMMIS_pong])

    print("arg_0",arg_0.shape,arg_0)
    print("arg_1",arg_1.shape,arg_1)
    print("arg_2",arg_2.shape,arg_2)
    # for int_3 in range(0, 128, 4):
    # # for int_3 in range(0, 128, 64):
    #     for int_4 in range(0, 64, 16):
    #         for int_5 in range(0, 64, 64):
    for int_3 in range(0, 4, 4):
    # for int_3 in range(0, 128, 64):
        for int_4 in range(0, 16, 16):
            for int_5 in range(0, 64, 64):
                runtime.log.info(f"[ADORA] (matmul_0) int_3 {int_3} int_4 {int_4}")
                ## %1 = ADORA.BlockLoad %arg0 [%arg4, %arg3] : memref<64x128xbf16> -> memref<4x4xbf16> , stride [4, 1] {ADORAGemm, Id = "0", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_0[int_4:int_4+16:4,int_3:int_3+4:1])
                iptrs.append(DeviceData(0x0+32 if pingpong else 0x0, 32))

                int_6 = int_4 + 1
                
                ## %3 = ADORA.BlockLoad %arg0 [%2, %arg3] : memref<64x128xbf16> -> memref<4x4xbf16>  {Id = "1", KernelName = "GEMMIS"}
                idata.append(arg_0[int_6:int_6+4,int_3:int_3+4])
                iptrs.append(DeviceData(0x20000+32 if pingpong else 0x20000, 32))

                int_7 = int_4 + 2
                
                ## %5 = ADORA.BlockLoad %arg0 [%4, %arg3] : memref<64x128xbf16> -> memref<4x4xbf16>  {Id = "2", KernelName = "GEMMIS"}
                idata.append(arg_0[int_7:int_7+4,int_3:int_3+4])
                iptrs.append(DeviceData(0x22000+32 if pingpong else 0x22000, 32))

                int_8 = int_4 + 3
                
                ## %7 = ADORA.BlockLoad %arg0 [%6, %arg3] : memref<64x128xbf16> -> memref<4x4xbf16>  {Id = "3", KernelName = "GEMMIS"}
                idata.append(arg_0[int_8:int_8+4,int_3:int_3+4])
                iptrs.append(DeviceData(0x24000+32 if pingpong else 0x24000, 32))

                
                ## %8 = ADORA.BlockLoad %arg1 [%arg3, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {ADORAGemm, Id = "4", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_1[int_3:int_3+1,int_5:int_5+64])
                iptrs.append(DeviceData(0x2000+128 if pingpong else 0x2000, 128))

                int_9 = int_3 + 1
                
                ## %10 = ADORA.BlockLoad %arg1 [%9, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {Id = "5", KernelName = "GEMMIS"}
                idata.append(arg_1[int_9:int_9+1,int_5:int_5+64])
                iptrs.append(DeviceData(0x4000+128 if pingpong else 0x4000, 128))

                int_10 = int_3 + 2
                
                ## %12 = ADORA.BlockLoad %arg1 [%11, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {Id = "6", KernelName = "GEMMIS"}
                idata.append(arg_1[int_10:int_10+1,int_5:int_5+64])
                iptrs.append(DeviceData(0x26000+128 if pingpong else 0x26000, 128))

                int_11 = int_3 + 3
                
                ## %14 = ADORA.BlockLoad %arg1 [%13, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {Id = "7", KernelName = "GEMMIS"}
                idata.append(arg_1[int_11:int_11+1,int_5:int_5+64])
                iptrs.append(DeviceData(0x30000+128 if pingpong else 0x30000, 128))

                
                ## %15 = ADORA.BlockLoad %arg2 [%arg4, %arg5] : memref<64x64xbf16> -> memref<4x64xbf16> , stride [4, 1] {ADORAGemm, Id = "8", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_2[int_4:int_4+16:4,int_5:int_5+64:1])
                iptrs.append(DeviceData(0x28000+512 if pingpong else 0x28000, 512))

                
                ## %16 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMIS", Pingpong}
                data_ptr.append(DeviceData(0x2a000+512 if pingpong else 0x2a000, 512))
                int_12 = int_4 + 1
                
                ## %18 = ADORA.BlockLoad %arg2 [%17, %arg5] : memref<64x64xbf16> -> memref<4x64xbf16>  {Id = "10", KernelName = "GEMMIS"}
                idata.append(arg_2[int_12:int_12+4,int_5:int_5+64])
                iptrs.append(DeviceData(0x6000+512 if pingpong else 0x6000, 512))

                
                ## %19 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMIS", Pingpong}
                data_ptr.append(DeviceData(0x8000+512 if pingpong else 0x8000, 512))
                int_13 = int_4 + 2
                
                ## %21 = ADORA.BlockLoad %arg2 [%20, %arg5] : memref<64x64xbf16> -> memref<4x64xbf16>  {Id = "12", KernelName = "GEMMIS"}
                idata.append(arg_2[int_13:int_13+4,int_5:int_5+64])
                iptrs.append(DeviceData(0x10000+512 if pingpong else 0x10000, 512))

                
                ## %22 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMIS", Pingpong}
                data_ptr.append(DeviceData(0xa000+512 if pingpong else 0xa000, 512))
                int_14 = int_4 + 3
                
                ## %24 = ADORA.BlockLoad %arg2 [%23, %arg5] : memref<64x64xbf16> -> memref<4x64xbf16>  {Id = "14", KernelName = "GEMMIS"}
                idata.append(arg_2[int_14:int_14+4,int_5:int_5+64])
                iptrs.append(DeviceData(0x12000+512 if pingpong else 0x12000, 512))

                
                ## %25 = ADORA.LocalMemAlloc memref<4x64xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMIS", Pingpong}
                data_ptr.append(DeviceData(0x14000+512 if pingpong else 0x14000, 512))
                
                ### GEMMIS
                data_ptr.append(iptrs)
                config_GEMMIS= DeviceConfig(
                	config_values=cfgbit_GEMMIS,
                	iob_en=[0xee,0x13,0x9f,0x02],
                	data_ptr=data_ptr
                )
                configs.append(config_GEMMIS)
                

                
                ## ADORA.BlockStore %16, %arg2 [%arg4, %arg5] : memref<4x64xbf16> -> memref<64x64xbf16> , stride [4, 1] {ADORAGemm, Id = "9", KernelName = "GEMMIS", Pingpong}
                odata.append(arg_2[int_4:int_4+16:4,int_5:int_5+64:1])
                optrs.append(DeviceData(0x2a000+512 if pingpong else 0x2a000, 512))
                olen.append(512)

                int_15 = int_4 + 1
                
                ## ADORA.BlockStore %19, %arg2 [%26, %arg5] : memref<4x64xbf16> -> memref<64x64xbf16>  {Id = "11", KernelName = "GEMMIS"}
                odata.append(arg_2[int_15:int_15+4,int_5:int_5+64])
                optrs.append(DeviceData(0x8000+512 if pingpong else 0x8000, 512))
                olen.append(512)

                int_16 = int_4 + 2
                
                ## ADORA.BlockStore %22, %arg2 [%27, %arg5] : memref<4x64xbf16> -> memref<64x64xbf16>  {Id = "13", KernelName = "GEMMIS"}
                odata.append(arg_2[int_16:int_16+4,int_5:int_5+64])
                optrs.append(DeviceData(0xa000+512 if pingpong else 0xa000, 512))
                olen.append(512)

                int_17 = int_4 + 3
                
                ## ADORA.BlockStore %25, %arg2 [%28, %arg5] : memref<4x64xbf16> -> memref<64x64xbf16>  {Id = "15", KernelName = "GEMMIS"}
                odata.append(arg_2[int_17:int_17+4,int_5:int_5+64])
                optrs.append(DeviceData(0x14000+512 if pingpong else 0x14000, 512))
                olen.append(512)

                await aux_stream_pingpong(stream=stream,
                	config_id = 1 if pingpong==False else 2,
                	iptrs=iptrs, idata=idata,
                	optrs=optrs, odata=odata, olen =olen,
                	pingpong=pingpong
                )

                iptrs.clear(), idata.clear()
                optrs.clear(), odata.clear(), olen.clear()

                pingpong = not pingpong



    #######################################
    ### End of GemmOp:%0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "InputStationary", tile_size = array<i64: 4, 64, 4, 4>} : (memref<64x128xbf16>, memref<128x64xbf16>, memref<64x64xbf16>) -> memref<64x64xbf16>
    #######################################

    await stream.synchronize()
    print("arg_0",arg_0.shape,arg_0)
    print("arg_1",arg_1.shape,arg_1)
    print("arg_2",arg_2.shape,arg_2)
