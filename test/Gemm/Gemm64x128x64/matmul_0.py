
"""
Copyright (c) 2025 ADORA
All rights reserved.
Automatically generated file for pytest/cocotb based CGRA call function from ADORA.
Generated on: 2025-09-02 14:40:17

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
    # @zwzhong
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
            await stream.memcpyHostToDevice(d_data=iptrs[i], h_data=idata[i], size=len(idata[i]))
        else:
            await stream.memcpyHostToDevice(DeviceData_Pong(iptrs[i]), h_data=idata[i], size=len(idata[i]))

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
    await stream.apply(config)  
    await stream.config(config_id=0)
    
    # await stream.release()
    return

## ===----------------------------------------------------------------------===//
## Configuration Data 
## ===----------------------------------------------------------------------===//
""" kernel: GEMMIS,  cfgNum: 291"""
cfgbit_GEMMIS = [
		0x8000, 0x0000, 0x0020,
		0xc104, 0x005f, 0x0021,
		0x0000, 0x0000, 0x0022,
		0x0000, 0x0188, 0x0023,
		0x9000, 0x0000, 0x0030,
		0x0104, 0x0040, 0x0031,
		0x0000, 0x0000, 0x0032,
		0x0000, 0x2c88, 0x0033,
		0x0000, 0x0000, 0x0034,
		0xa000, 0x0000, 0x0058,
		0xc104, 0x005f, 0x0059,
		0x0000, 0x0000, 0x005a,
		0x0000, 0x0088, 0x005b,
		0x8000, 0x4000, 0x0060,
		0x0100, 0x0040, 0x0061,
		0x0000, 0x0000, 0x0062,
		0x0000, 0x0008, 0x0063,
		0x9000, 0x4000, 0x0070,
		0x0100, 0x0040, 0x0071,
		0x0000, 0x0000, 0x0072,
		0x0000, 0x0008, 0x0073,
		0x0000, 0x0000, 0x00b0,
		0x0230, 0x0028, 0x00b8,
		0x0200, 0x0008, 0x00c0,
		0x0000, 0x0008, 0x00c8,
		0x0000, 0x0008, 0x00d0,
		0x0200, 0x0030, 0x00d8,
		0x0000, 0x0000, 0x00e0,
		0x0000, 0x0010, 0x00e8,
		0x0000, 0x0010, 0x00f8,
		0x0000, 0x500a, 0x0140,
		0x0c00, 0x0000, 0x0141,
		0x0000, 0x500a, 0x0148,
		0x0c00, 0x0000, 0x0149,
		0x0000, 0x000a, 0x0160,
		0x0c00, 0x0000, 0x0161,
		0x0000, 0x200a, 0x0170,
		0x1c00, 0x0000, 0x0171,
		0x0000, 0x0000, 0x01c8,
		0x0062, 0x0000, 0x01c9,
		0x0001, 0x0000, 0x01d0,
		0x0002, 0x3000, 0x01d8,
		0x0000, 0x0000, 0x01d9,
		0x0000, 0x4000, 0x01e0,
		0x0000, 0x0002, 0x01e8,
		0x006c, 0x0000, 0x01e9,
		0x0001, 0x00c0, 0x01f0,
		0x0008, 0x0000, 0x01f1,
		0x8000, 0x1000, 0x01f8,
		0x0080, 0x0000, 0x01f9,
		0x0000, 0x1000, 0x0200,
		0x0000, 0x0000, 0x0201,
		0x0000, 0x0080, 0x0208,
		0x0000, 0x000c, 0x0258,
		0x2100, 0x0000, 0x0259,
		0x0000, 0x500a, 0x0268,
		0x1300, 0x0000, 0x0269,
		0x0000, 0x300a, 0x0270,
		0x0a00, 0x0000, 0x0271,
		0x0000, 0x050c, 0x0278,
		0x2100, 0x0000, 0x0279,
		0x0000, 0x00f5, 0x0280,
		0x0100, 0x0000, 0x0281,
		0x0010, 0x0044, 0x0282,
		0x0004, 0x0000, 0x0283,
		0x0000, 0x00f5, 0x0288,
		0x0200, 0x0000, 0x0289,
		0x0010, 0x0044, 0x028a,
		0x0004, 0x0000, 0x028b,
		0x0000, 0x0000, 0x02d8,
		0x0062, 0x0000, 0x02d9,
		0x0008, 0x8000, 0x02e8,
		0x000d, 0x0000, 0x02e9,
		0x0300, 0x3000, 0x02f0,
		0x0042, 0x0000, 0x02f1,
		0x0000, 0x3000, 0x02f8,
		0x0060, 0x0000, 0x02f9,
		0x0000, 0x3000, 0x0300,
		0x0020, 0x0000, 0x0301,
		0x0004, 0x2000, 0x0308,
		0x0020, 0x0000, 0x0309,
		0x0000, 0x4000, 0x0310,
		0x002c, 0x0000, 0x0311,
		0x0040, 0x0000, 0x0319,
		0x0000, 0x090c, 0x0378,
		0x2200, 0x0000, 0x0379,
		0x0000, 0x080c, 0x0380,
		0x1900, 0x0000, 0x0381,
		0x0000, 0x0000, 0x03e8,
		0x0060, 0x0000, 0x03e9,
		0x0000, 0x00c0, 0x03f0,
		0x0000, 0x3000, 0x03f8,
		0x0062, 0x0000, 0x03f9,
		0x8000, 0x3000, 0x0400,
		0x0022, 0x0000, 0x0401,
		0x0404, 0x0000, 0x0408,
		0x0064, 0x0000, 0x0409,
		0x0000, 0x4001, 0x0410,
		0x0060, 0x0000, 0x0411,
		0x0064, 0x0000, 0x0419,
		0x0000, 0x0001, 0x0420,
		0x0062, 0x0000, 0x0421,
		0x0000, 0x0080, 0x0428,
		0x0000, 0x500c, 0x0470,
		0x1a00, 0x0000, 0x0471,
		0x0000, 0x000c, 0x0488,
		0x2100, 0x0000, 0x0489,
		0x0000, 0x040c, 0x0498,
		0x0b00, 0x0000, 0x0499,
		0x0000, 0x050c, 0x04a8,
		0x0a00, 0x0000, 0x04a9,
		0x0010, 0x0000, 0x04e1,
		0x0008, 0x0000, 0x04e9,
		0x0008, 0x0000, 0x04f1,
		0x0000, 0x0002, 0x04f8,
		0x0080, 0x0000, 0x0501,
		0x0000, 0x3000, 0x0508,
		0x0062, 0x0000, 0x0509,
		0x0000, 0x2040, 0x0510,
		0x0006, 0x0000, 0x0511,
		0x0004, 0x0080, 0x0518,
		0x000a, 0x0000, 0x0519,
		0x0300, 0xb040, 0x0520,
		0x0008, 0x0000, 0x0521,
		0x0000, 0x4080, 0x0528,
		0x0068, 0x0000, 0x0529,
		0x0000, 0x0000, 0x0530,
		0x006a, 0x0000, 0x0531,
		0x0040, 0x0000, 0x0539,
		0x0000, 0x100a, 0x0580,
		0x0c00, 0x0000, 0x0581,
		0x0000, 0x070c, 0x0590,
		0x1a00, 0x0000, 0x0591,
		0x0000, 0x020a, 0x0598,
		0x2200, 0x0000, 0x0599,
		0x0000, 0x060c, 0x05a0,
		0x1200, 0x0000, 0x05a1,
		0x0000, 0x400a, 0x05a8,
		0x1a00, 0x0000, 0x05a9,
		0x0000, 0x500c, 0x05b0,
		0x2200, 0x0000, 0x05b1,
		0x0000, 0x0000, 0x05f0,
		0x0002, 0x0000, 0x05f1,
		0x0001, 0x0000, 0x0610,
		0x0070, 0x0000, 0x0611,
		0x0000, 0x3000, 0x0618,
		0x0066, 0x0000, 0x0619,
		0x0000, 0x1000, 0x0620,
		0x0042, 0x0000, 0x0621,
		0x0000, 0x0000, 0x0628,
		0x0006, 0x0000, 0x0629,
		0x4400, 0x8000, 0x0630,
		0x0011, 0x0000, 0x0631,
		0x0000, 0x1001, 0x0638,
		0x0062, 0x0000, 0x0639,
		0x0004, 0x0080, 0x0640,
		0x0062, 0x0000, 0x0641,
		0x0000, 0x4000, 0x0648,
		0x004c, 0x0000, 0x0649,
		0x4000, 0x0000, 0x0650,
		0x0000, 0x100c, 0x0698,
		0x2100, 0x0000, 0x0699,
		0x0000, 0x00f5, 0x06a8,
		0x0400, 0x0000, 0x06a9,
		0x0010, 0x0044, 0x06aa,
		0x0004, 0x0000, 0x06ab,
		0x0000, 0x300a, 0x06b8,
		0x1900, 0x0000, 0x06b9,
		0x0000, 0x300a, 0x06c0,
		0x0a00, 0x0000, 0x06c1,
		0x0000, 0x500c, 0x06d8,
		0x2100, 0x0000, 0x06d9,
		0x0000, 0x0000, 0x0700,
		0x0002, 0x0000, 0x0701,
		0x0000, 0x0000, 0x0720,
		0x0062, 0x0000, 0x0721,
		0x0008, 0x8000, 0x0728,
		0x000d, 0x0000, 0x0729,
		0x0000, 0xc002, 0x0730,
		0x0028, 0x0000, 0x0731,
		0x0002, 0x00c1, 0x0738,
		0x0000, 0x0000, 0x0739,
		0x0400, 0x0000, 0x0740,
		0x0002, 0x0000, 0x0741,
		0x0000, 0x8000, 0x0748,
		0x000d, 0x0000, 0x0749,
		0x4000, 0x4000, 0x0750,
		0x0060, 0x0000, 0x0751,
		0x0000, 0x0000, 0x0758,
		0x0062, 0x0000, 0x0759,
		0x0020, 0x0000, 0x0761,
		0x0008, 0x0000, 0x0768,
		0x0000, 0x00f5, 0x07b0,
		0x0300, 0x0000, 0x07b1,
		0x0010, 0x0044, 0x07b2,
		0x0004, 0x0000, 0x07b3,
		0x0000, 0x030c, 0x07b8,
		0x0a00, 0x0000, 0x07b9,
		0x0000, 0x060c, 0x07c0,
		0x0c00, 0x0000, 0x07c1,
		0x0000, 0x800a, 0x07d8,
		0x1900, 0x0000, 0x07d9,
		0x0000, 0x0000, 0x0810,
		0x0002, 0x0000, 0x0811,
		0x0000, 0x8080, 0x0830,
		0x0001, 0x0000, 0x0831,
		0x0300, 0x3000, 0x0838,
		0x0000, 0x0000, 0x0839,
		0x0000, 0x0080, 0x0840,
		0x0000, 0x0000, 0x0841,
		0x0000, 0x0000, 0x0848,
		0x000a, 0x0000, 0x0849,
		0x4000, 0x0000, 0x0850,
		0x0002, 0x0000, 0x0851,
		0x0010, 0x0000, 0x0859,
		0x8400, 0x0001, 0x0860,
		0x0000, 0x0000, 0x0861,
		0x0000, 0x0000, 0x0868,
		0x0062, 0x0000, 0x0869,
		0x0060, 0x0000, 0x0871,
		0x0000, 0x0000, 0x0878,
		0x0002, 0x0000, 0x0879,
		0x0000, 0xa00c, 0x08b0,
		0x1a00, 0x0000, 0x08b1,
		0x0000, 0x300a, 0x08c0,
		0x2200, 0x0000, 0x08c1,
		0x0000, 0x400a, 0x08c8,
		0x2100, 0x0000, 0x08c9,
		0x0000, 0x500a, 0x08d8,
		0x2100, 0x0000, 0x08d9,
		0x0000, 0x600a, 0x08e8,
		0x0900, 0x0000, 0x08e9,
		0x0000, 0x0004, 0x0920,
		0x0000, 0x0010, 0x0930,
		0x0100, 0x0000, 0x0938,
		0x0000, 0x0000, 0x0948,
		0x0002, 0x0000, 0x0950,
		0x0002, 0x0007, 0x0958,
		0x0000, 0x0003, 0x0960,
		0x0000, 0x0001, 0x0968,
		0x0000, 0x0004, 0x0970,
		0x0300, 0x0004, 0x0978,
		0x0300, 0x0000, 0x0980,
		0x0000, 0x0000, 0x0988,
		0x9000, 0x0000, 0x09a0,
		0x0104, 0x0040, 0x09a1,
		0x0000, 0x0000, 0x09a2,
		0x0000, 0x0608, 0x09a3,
		0xa000, 0x0000, 0x09b0,
		0x0104, 0x0040, 0x09b1,
		0x0000, 0x0000, 0x09b2,
		0x0000, 0x0588, 0x09b3,
		0xb000, 0x0000, 0x09c0,
		0x0104, 0x0040, 0x09c1,
		0x0000, 0x0000, 0x09c2,
		0x0000, 0x2c88, 0x09c3,
		0x0000, 0x0000, 0x09c4,
		0x8000, 0x4000, 0x09d0,
		0x0100, 0x0040, 0x09d1,
		0x0000, 0x0000, 0x09d2,
		0x0000, 0x0008, 0x09d3,
		0x8000, 0x4000, 0x09d8,
		0x0100, 0x0040, 0x09d9,
		0x0000, 0x0000, 0x09da,
		0x0000, 0x0008, 0x09db,
		0xa000, 0x0000, 0x09e8,
		0xc104, 0x005f, 0x09e9,
		0x0000, 0x0000, 0x09ea,
		0x0000, 0x0088, 0x09eb,
		0x9000, 0x0000, 0x09f0,
		0xc104, 0x005f, 0x09f1,
		0x0000, 0x0000, 0x09f2,
		0x0000, 0x0008, 0x09f3,
		0xb000, 0x0000, 0x09f8,
		0x0104, 0x0040, 0x09f9,
		0x0000, 0x0000, 0x09fa,
		0x0000, 0x0488, 0x09fb,
		0xd000, 0x0000, 0x0a00,
		0x0104, 0x0040, 0x0a01,
		0x0000, 0x0000, 0x0a02,
		0x0000, 0x2b08, 0x0a03,
		0x0000, 0x0000, 0x0a04,
		0xe000, 0x0000, 0x0a08,
		0x0104, 0x0040, 0x0a09,
		0x0000, 0x0000, 0x0a0a,
		0x0000, 0x2c08, 0x0a0b,
		0x0000, 0x0000, 0x0a0c,
		0xc000, 0x0000, 0x0a10,
		0x0104, 0x0040, 0x0a11,
		0x0000, 0x0000, 0x0a12,
		0x0000, 0x0688, 0x0a13,
	]


""" kernel: GEMMIS, ping-phase"""
cfgbit_GEMMIS_ping = [
		0x8000, 0x0000, 0x0020,
		0x9000, 0x0000, 0x0030,
		0xa000, 0x0000, 0x0058,
		0x8000, 0x4000, 0x0060,
		0x9000, 0x4000, 0x0070,
		0x9000, 0x0000, 0x09a0,
		0xa000, 0x0000, 0x09b0,
		0xb000, 0x0000, 0x09c0,
		0x8000, 0x4000, 0x09d0,
		0x8000, 0x4000, 0x09d8,
		0xa000, 0x0000, 0x09e8,
		0x9000, 0x0000, 0x09f0,
		0xb000, 0x0000, 0x09f8,
		0xd000, 0x0000, 0x0a00,
		0xe000, 0x0000, 0x0a08,
		0xc000, 0x0000, 0x0a10,
	]

""" kernel: GEMMIS, pong-phase"""

cfgbit_GEMMIS_pong = [
		0x8080, 0x0000, 0x0020,
		0x9100, 0x0000, 0x0030,
		0xa080, 0x0000, 0x0058,
		0x8010, 0x4000, 0x0060,
		0x9010, 0x4000, 0x0070,
		0x9100, 0x0000, 0x09a0,
		0xa100, 0x0000, 0x09b0,
		0xb100, 0x0000, 0x09c0,
		0x8010, 0x4000, 0x09d0,
		0x8010, 0x4000, 0x09d8,
		0xa080, 0x0000, 0x09e8,
		0x9080, 0x0000, 0x09f0,
		0xb100, 0x0000, 0x09f8,
		0xd100, 0x0000, 0x0a00,
		0xe100, 0x0000, 0x0a08,
		0xc100, 0x0000, 0x0a10,
	]


async def matmul_0(runtime: DeviceRuntime, arg_0: ndarray, arg_1: ndarray, arg_2: ndarray):
    # runtime.log.info("[ADORA] Starting CGRA call (matmul_0)")
    iptrs, idata = [],[]
    optrs, odata, olen = [],[],[]
    configs, data_ptr = [],[]
    ### GemmOp: %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "InputStationary", tile_size = array<i64: 2, 64, 4, 4>} : (memref<64x128xbf16>, memref<128x64xbf16>, memref<64x64xbf16>) -> memref<64x64xbf16>
    pingpong = True
    stream = runtime.create_stream()
    config_GEMMIS= DeviceConfig(
        config_values=cfgbit_GEMMIS,
        iob_en=[0x28,0x2c,0xaa,0xfd],
        data_ptr=data_ptr
    )
    configs.append(config_GEMMIS)
    config_GEMMIS_ping= DeviceConfig(
        config_values=cfgbit_GEMMIS_ping,
        iob_en=[0x28,0x2c,0xaa,0xfd],
        data_ptr=data_ptr
    )

    config_GEMMIS_pong= DeviceConfig(
        config_values=cfgbit_GEMMIS_pong,
        iob_en=[0x28,0x2c,0xaa,0xfd],
        data_ptr=data_ptr
    )

    await aux_stream_pingpong_init(stream, configs)
    configs.clear()
    
    for int_3 in range(0, 128, 4):
        for int_4 in range(0, 64, 8):
            for int_5 in range(0, 64, 64):
                runtime.log.info("int3:{%d}, int4:{%d}, int5:{%d}", int_3, int_4, int_5)
                ## %1 = ADORA.BlockLoad %arg0 [%arg4, %arg3] : memref<64x128xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "0", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_0[int_4:int_4+8:4,int_3:int_3+4:1])
                iptrs.append(DeviceData(0x20000+16 if pingpong else 0x20000, 16))

                int_6 = int_4 + 1
                
                ## %3 = ADORA.BlockLoad %arg0 [%2, %arg3] : memref<64x128xbf16> -> memref<2x4xbf16>  {Id = "1", KernelName = "GEMMIS"}
                idata.append(arg_0[int_6:int_6+2,int_3:int_3+4])
                iptrs.append(DeviceData(0x10000+16 if pingpong else 0x10000, 16))

                int_7 = int_4 + 2
                
                ## %5 = ADORA.BlockLoad %arg0 [%4, %arg3] : memref<64x128xbf16> -> memref<2x4xbf16>  {Id = "2", KernelName = "GEMMIS"}
                idata.append(arg_0[int_7:int_7+2,int_3:int_3+4])
                iptrs.append(DeviceData(0x12000+16 if pingpong else 0x12000, 16))

                int_8 = int_4 + 3
                
                ## %7 = ADORA.BlockLoad %arg0 [%6, %arg3] : memref<64x128xbf16> -> memref<2x4xbf16>  {Id = "3", KernelName = "GEMMIS"}
                idata.append(arg_0[int_8:int_8+2,int_3:int_3+4])
                iptrs.append(DeviceData(0x30000+16 if pingpong else 0x30000, 16))

                
                ## %8 = ADORA.BlockLoad %arg1 [%arg3, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {ADORAGemm, Id = "4", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_1[int_3:int_3+1,int_5:int_5+64])
                iptrs.append(DeviceData(0x32000+128 if pingpong else 0x32000, 128))

                int_9 = int_3 + 1
                
                ## %10 = ADORA.BlockLoad %arg1 [%9, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {Id = "5", KernelName = "GEMMIS"}
                idata.append(arg_1[int_9:int_9+1,int_5:int_5+64])
                iptrs.append(DeviceData(0x0+128 if pingpong else 0x0, 128))

                int_10 = int_3 + 2
                
                ## %12 = ADORA.BlockLoad %arg1 [%11, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {Id = "6", KernelName = "GEMMIS"}
                idata.append(arg_1[int_10:int_10+1,int_5:int_5+64])
                iptrs.append(DeviceData(0x34000+128 if pingpong else 0x34000, 128))

                int_11 = int_3 + 3
                
                ## %14 = ADORA.BlockLoad %arg1 [%13, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {Id = "7", KernelName = "GEMMIS"}
                idata.append(arg_1[int_11:int_11+1,int_5:int_5+64])
                iptrs.append(DeviceData(0x14000+128 if pingpong else 0x14000, 128))

                
                ## %15 = ADORA.BlockLoad %arg2 [%arg4, %arg5] : memref<64x64xbf16> -> memref<2x64xbf16> , stride [4, 1] {ADORAGemm, Id = "8", KernelName = "GEMMIS", Pingpong}
                idata.append(arg_2[int_4:int_4+8:4,int_5:int_5+64:1])
                iptrs.append(DeviceData(0x22000+256 if pingpong else 0x22000, 256))

                
                ## %16 = ADORA.LocalMemAlloc memref<2x64xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMIS", Pingpong}
                data_ptr.append(DeviceData(0x2000+256 if pingpong else 0x2000, 256))
                int_12 = int_4 + 1
                
                ## %18 = ADORA.BlockLoad %arg2 [%17, %arg5] : memref<64x64xbf16> -> memref<2x64xbf16>  {Id = "10", KernelName = "GEMMIS"}
                idata.append(arg_2[int_12:int_12+2,int_5:int_5+64])
                iptrs.append(DeviceData(0x24000+256 if pingpong else 0x24000, 256))

                
                ## %19 = ADORA.LocalMemAlloc memref<2x64xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMIS", Pingpong}
                data_ptr.append(DeviceData(0x26000+256 if pingpong else 0x26000, 256))
                int_13 = int_4 + 2
                
                ## %21 = ADORA.BlockLoad %arg2 [%20, %arg5] : memref<64x64xbf16> -> memref<2x64xbf16>  {Id = "12", KernelName = "GEMMIS"}
                idata.append(arg_2[int_13:int_13+2,int_5:int_5+64])
                iptrs.append(DeviceData(0x36000+256 if pingpong else 0x36000, 256))

                
                ## %22 = ADORA.LocalMemAlloc memref<2x64xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMIS", Pingpong}
                data_ptr.append(DeviceData(0x3a000+256 if pingpong else 0x3a000, 256))
                int_14 = int_4 + 3
                
                ## %24 = ADORA.BlockLoad %arg2 [%23, %arg5] : memref<64x64xbf16> -> memref<2x64xbf16>  {Id = "14", KernelName = "GEMMIS"}
                idata.append(arg_2[int_14:int_14+2,int_5:int_5+64])
                iptrs.append(DeviceData(0x38000+256 if pingpong else 0x38000, 256))

                
                ## %25 = ADORA.LocalMemAlloc memref<2x64xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMIS", Pingpong}
                data_ptr.append(DeviceData(0x3c000+256 if pingpong else 0x3c000, 256))
                
                ### GEMMIS
                data_ptr.append(iptrs)
                config_GEMMIS_pingpong= DeviceConfig(
                    config_values=cfgbit_GEMMIS_ping if pingpong==False else cfgbit_GEMMIS_pong,
                    iob_en=[0x28,0x2c,0xaa,0xfd],
                    data_ptr=data_ptr
                )
                configs.append(config_GEMMIS_pingpong)

                
                ## ADORA.BlockStore %16, %arg2 [%arg4, %arg5] : memref<2x64xbf16> -> memref<64x64xbf16> , stride [4, 1] {ADORAGemm, Id = "9", KernelName = "GEMMIS", Pingpong}
                odata.append(arg_2[int_4:int_4+8:4,int_5:int_5+64:1])
                optrs.append(DeviceData(0x2000+256 if pingpong else 0x2000, 256))
                olen.append(256)

                int_15 = int_4 + 1
                
                ## ADORA.BlockStore %19, %arg2 [%26, %arg5] : memref<2x64xbf16> -> memref<64x64xbf16>  {Id = "11", KernelName = "GEMMIS"}
                odata.append(arg_2[int_15:int_15+2,int_5:int_5+64])
                optrs.append(DeviceData(0x26000+256 if pingpong else 0x26000, 256))
                olen.append(256)

                int_16 = int_4 + 2
                
                ## ADORA.BlockStore %22, %arg2 [%27, %arg5] : memref<2x64xbf16> -> memref<64x64xbf16>  {Id = "13", KernelName = "GEMMIS"}
                odata.append(arg_2[int_16:int_16+2,int_5:int_5+64])
                optrs.append(DeviceData(0x3a000+256 if pingpong else 0x3a000, 256))
                olen.append(256)

                int_17 = int_4 + 3
                
                ## ADORA.BlockStore %25, %arg2 [%28, %arg5] : memref<2x64xbf16> -> memref<64x64xbf16>  {Id = "15", KernelName = "GEMMIS"}
                odata.append(arg_2[int_17:int_17+2,int_5:int_5+64])
                optrs.append(DeviceData(0x3c000+256 if pingpong else 0x3c000, 256))
                olen.append(256)

                await aux_stream_pingpong(
                	stream=stream,
					# config=configs,
					config_id = 1 if pingpong==False else 2,
                	iptrs=iptrs, idata=idata,
                	optrs=optrs, odata=odata, olen =olen,
                	pingpong=pingpong
                )

                iptrs.clear(), idata.clear()
                optrs.clear(), odata.clear(), olen.clear()
                configs.clear()

                pingpong = not pingpong



    ### End of GemmOp: %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "InputStationary", tile_size = array<i64: 2, 64, 4, 4>} : (memref<64x128xbf16>, memref<128x64xbf16>, memref<64x64xbf16>) -> memref<64x64xbf16>

    await stream.synchronize()



async def matmul_1(runtime: DeviceRuntime, arg_0: ndarray, arg_1: ndarray, arg_2: ndarray):
	# runtime.log.info("[ADORA] Starting CGRA call (matmul_0)")
	iptrs, idata = [],[]
	optrs, odata, olen = [],[],[]
	configs, data_ptr = [],[]
	### GemmOp: %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "InputStationary", tile_size = array<i64: 2, 64, 4, 4>} : (memref<64x128xbf16>, memref<128x64xbf16>, memref<64x64xbf16>) -> memref<64x64xbf16>
	pingpong = True
    
	# pingpong == False  ->ping
    # ping 使用的全部ptrs
	ptrs_ping = []
	ptrs_pong = []

	## %1 = ADORA.BlockLoad %arg0 [%arg4, %arg3] : memref<64x128xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "0", KernelName = "GEMMIS", Pingpong}
	ptrs_ping.append(DeviceData(0x20000, 16))
	ptrs_pong.append(DeviceData(0x20000+16, 16))

	ptrs_ping.append(DeviceData(0x10000, 16))
	ptrs_pong.append(DeviceData(0x10000+16, 16))

	ptrs_ping.append(DeviceData(0x12000, 16))
	ptrs_pong.append(DeviceData(0x12000+16, 16))

	ptrs_ping.append(DeviceData(0x30000, 16))
	ptrs_pong.append(DeviceData(0x30000+16, 16))

	ptrs_ping.append(DeviceData(0x32000, 128))
	ptrs_pong.append(DeviceData(0x32000+128, 128))

	ptrs_ping.append(DeviceData(0x0, 128))
	ptrs_pong.append(DeviceData(0x0+128, 128))

	ptrs_ping.append(DeviceData(0x34000, 128))
	ptrs_pong.append(DeviceData(0x34000+128, 128))

	ptrs_ping.append(DeviceData(0x14000, 128))
	ptrs_pong.append(DeviceData(0x14000+128, 128))

	ptrs_ping.append(DeviceData(0x22000, 256))
	ptrs_pong.append(DeviceData(0x22000+256, 256))

	ptrs_ping.append(DeviceData(0x2000, 256))
	ptrs_pong.append(DeviceData(0x2000+256, 256))

	ptrs_ping.append(DeviceData(0x24000, 256))
	ptrs_pong.append(DeviceData(0x24000+256, 256))

	ptrs_ping.append(DeviceData(0x26000, 256))
	ptrs_pong.append(DeviceData(0x26000+256, 256))

	ptrs_ping.append(DeviceData(0x36000, 256))
	ptrs_pong.append(DeviceData(0x36000+256, 256))

	ptrs_ping.append(DeviceData(0x3a000, 256))
	ptrs_pong.append(DeviceData(0x3a000+256, 256))

	ptrs_ping.append(DeviceData(0x38000, 256))
	ptrs_pong.append(DeviceData(0x38000+256, 256))

	ptrs_ping.append(DeviceData(0x3c000, 256))
	ptrs_pong.append(DeviceData(0x3c000+256, 256))



	
	## ADORA.BlockStore %16, %arg2 [%arg4, %arg5] : memref<2x64xbf16> -> memref<64x64xbf16> , stride [4, 1] {ADORAGemm, Id = "9", KernelName = "GEMMIS", Pingpong}
	# odata.append(arg_2[int_4:int_4+8:4,int_5:int_5+64:1])
	# optrs.append(DeviceData(0x2000+256 if pingpong else 0x2000, 256))
	# ptrs_ping.append(DeviceData(0x2000, 256))
	# ptrs_pong.append(DeviceData(0x2000+256, 256))

	# ptrs_ping.append(DeviceData(0x26000, 256))
	# ptrs_pong.append(DeviceData(0x26000+256, 256))

	# ptrs_ping.append(DeviceData(0x3a000, 256))
	# ptrs_pong.append(DeviceData(0x3a000+256, 256))

	# ptrs_ping.append(DeviceData(0x3c000, 256))
	# ptrs_pong.append(DeviceData(0x3c000+256, 256))
    ### GemmOp: %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "InputStationary", tile_size = array<i64: 2, 64, 4, 4>} : (memref<64x128xbf16>, memref<128x64xbf16>, memref<64x64xbf16>) -> memref<64x64xbf16>
	
	stream = runtime.create_stream()
	config_GEMMIS= DeviceConfig(
		config_values=cfgbit_GEMMIS,
		iob_en=[0x28,0x2c,0xaa,0xfd],
		data_ptr=data_ptr
	)
	config_GEMMIS_ping= DeviceConfig(
		config_values=cfgbit_GEMMIS_ping,
		iob_en=[0x28,0x2c,0xaa,0xfd],
		data_ptr=ptrs_ping
	)

	config_GEMMIS_pong= DeviceConfig(
		config_values=cfgbit_GEMMIS_pong,
		iob_en=[0x28,0x2c,0xaa,0xfd],
		data_ptr=ptrs_pong
	)
	configs= [config_GEMMIS,config_GEMMIS_ping,config_GEMMIS_pong]

	# await aux_stream_pingpong_init(stream, configs)
	await stream.apply(configs)  
	await stream.config(config_id=0)
    
	print("arg_0",arg_0.shape,arg_0.dtype,arg_0)
	print("arg_1",arg_1.shape,arg_1.dtype,arg_1)
	print("arg_2",arg_2.shape,arg_2.dtype,arg_2)

	# for int_3 in range(0, 128, 4):
	# 	for int_4 in range(0, 64, 8):
	for int_3 in range(0, 4, 4):
		for int_4 in range(0, 8, 8):
			for int_5 in range(0, 64, 64):

				## %1 = ADORA.BlockLoad %arg0 [%arg4, %arg3] : memref<64x128xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "0", KernelName = "GEMMIS", Pingpong}
				idata.append(arg_0[int_4:int_4+8:4,int_3:int_3+4:1])
				iptrs.append(DeviceData(0x20000+16 if pingpong else 0x20000, 16))

				int_6 = int_4 + 1

				## %3 = ADORA.BlockLoad %arg0 [%2, %arg3] : memref<64x128xbf16> -> memref<2x4xbf16>  {Id = "1", KernelName = "GEMMIS"}
				idata.append(arg_0[int_6:int_6+2,int_3:int_3+4])
				iptrs.append(DeviceData(0x10000+16 if pingpong else 0x10000, 16))

				int_7 = int_4 + 2

				## %5 = ADORA.BlockLoad %arg0 [%4, %arg3] : memref<64x128xbf16> -> memref<2x4xbf16>  {Id = "2", KernelName = "GEMMIS"}
				idata.append(arg_0[int_7:int_7+2,int_3:int_3+4])
				iptrs.append(DeviceData(0x12000+16 if pingpong else 0x12000, 16))

				int_8 = int_4 + 3

				## %7 = ADORA.BlockLoad %arg0 [%6, %arg3] : memref<64x128xbf16> -> memref<2x4xbf16>  {Id = "3", KernelName = "GEMMIS"}
				idata.append(arg_0[int_8:int_8+2,int_3:int_3+4])
				iptrs.append(DeviceData(0x30000+16 if pingpong else 0x30000, 16))


				## %8 = ADORA.BlockLoad %arg1 [%arg3, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {ADORAGemm, Id = "4", KernelName = "GEMMIS", Pingpong}
				idata.append(arg_1[int_3:int_3+1,int_5:int_5+64])
				iptrs.append(DeviceData(0x32000+128 if pingpong else 0x32000, 128))

				int_9 = int_3 + 1

				## %10 = ADORA.BlockLoad %arg1 [%9, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {Id = "5", KernelName = "GEMMIS"}
				idata.append(arg_1[int_9:int_9+1,int_5:int_5+64])
				iptrs.append(DeviceData(0x0+128 if pingpong else 0x0, 128))

				int_10 = int_3 + 2

				## %12 = ADORA.BlockLoad %arg1 [%11, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {Id = "6", KernelName = "GEMMIS"}
				idata.append(arg_1[int_10:int_10+1,int_5:int_5+64])
				iptrs.append(DeviceData(0x34000+128 if pingpong else 0x34000, 128))

				int_11 = int_3 + 3

				## %14 = ADORA.BlockLoad %arg1 [%13, %arg5] : memref<128x64xbf16> -> memref<1x64xbf16>  {Id = "7", KernelName = "GEMMIS"}
				idata.append(arg_1[int_11:int_11+1,int_5:int_5+64])
				iptrs.append(DeviceData(0x14000+128 if pingpong else 0x14000, 128))


				## %15 = ADORA.BlockLoad %arg2 [%arg4, %arg5] : memref<64x64xbf16> -> memref<2x64xbf16> , stride [4, 1] {ADORAGemm, Id = "8", KernelName = "GEMMIS", Pingpong}
				idata.append(arg_2[int_4:int_4+8:4,int_5:int_5+64:1])
				iptrs.append(DeviceData(0x22000+256 if pingpong else 0x22000, 256))


				## %16 = ADORA.LocalMemAlloc memref<2x64xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMIS", Pingpong}
				data_ptr.append(DeviceData(0x2000+256 if pingpong else 0x2000, 256))
				int_12 = int_4 + 1

				## %18 = ADORA.BlockLoad %arg2 [%17, %arg5] : memref<64x64xbf16> -> memref<2x64xbf16>  {Id = "10", KernelName = "GEMMIS"}
				idata.append(arg_2[int_12:int_12+2,int_5:int_5+64])
				iptrs.append(DeviceData(0x24000+256 if pingpong else 0x24000, 256))


				## %19 = ADORA.LocalMemAlloc memref<2x64xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMIS", Pingpong}
				data_ptr.append(DeviceData(0x26000+256 if pingpong else 0x26000, 256))
				int_13 = int_4 + 2

				## %21 = ADORA.BlockLoad %arg2 [%20, %arg5] : memref<64x64xbf16> -> memref<2x64xbf16>  {Id = "12", KernelName = "GEMMIS"}
				idata.append(arg_2[int_13:int_13+2,int_5:int_5+64])
				iptrs.append(DeviceData(0x36000+256 if pingpong else 0x36000, 256))


				## %22 = ADORA.LocalMemAlloc memref<2x64xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMIS", Pingpong}
				data_ptr.append(DeviceData(0x3a000+256 if pingpong else 0x3a000, 256))
				int_14 = int_4 + 3

				## %24 = ADORA.BlockLoad %arg2 [%23, %arg5] : memref<64x64xbf16> -> memref<2x64xbf16>  {Id = "14", KernelName = "GEMMIS"}
				idata.append(arg_2[int_14:int_14+2,int_5:int_5+64])
				iptrs.append(DeviceData(0x38000+256 if pingpong else 0x38000, 256))


				## %25 = ADORA.LocalMemAlloc memref<2x64xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMIS", Pingpong}
				data_ptr.append(DeviceData(0x3c000+256 if pingpong else 0x3c000, 256))

				### GEMMIS
				data_ptr.append(iptrs)
				# config_GEMMIS_pingpong= DeviceConfig(
				# 	config_values=cfgbit_GEMMIS_ping if pingpong==False else cfgbit_GEMMIS_pong,
				# 	iob_en=[0x28,0x2c,0xaa,0xfd],
				# 	data_ptr=data_ptr
				# )
				# configs.append(config_GEMMIS_pingpong)


				## ADORA.BlockStore %16, %arg2 [%arg4, %arg5] : memref<2x64xbf16> -> memref<64x64xbf16> , stride [4, 1] {ADORAGemm, Id = "9", KernelName = "GEMMIS", Pingpong}
				odata.append(arg_2[int_4:int_4+8:4,int_5:int_5+64:1])
				optrs.append(DeviceData(0x2000+256 if pingpong else 0x2000, 256))
				olen.append(256)

				int_15 = int_4 + 1

				## ADORA.BlockStore %19, %arg2 [%26, %arg5] : memref<2x64xbf16> -> memref<64x64xbf16>  {Id = "11", KernelName = "GEMMIS"}
				odata.append(arg_2[int_15:int_15+2,int_5:int_5+64])
				optrs.append(DeviceData(0x26000+256 if pingpong else 0x26000, 256))
				olen.append(256)

				int_16 = int_4 + 2

				## ADORA.BlockStore %22, %arg2 [%27, %arg5] : memref<2x64xbf16> -> memref<64x64xbf16>  {Id = "13", KernelName = "GEMMIS"}
				odata.append(arg_2[int_16:int_16+2,int_5:int_5+64])
				optrs.append(DeviceData(0x3a000+256 if pingpong else 0x3a000, 256))
				olen.append(256)

				int_17 = int_4 + 3

				## ADORA.BlockStore %25, %arg2 [%28, %arg5] : memref<2x64xbf16> -> memref<64x64xbf16>  {Id = "15", KernelName = "GEMMIS"}
				odata.append(arg_2[int_17:int_17+2,int_5:int_5+64])
				optrs.append(DeviceData(0x3c000+256 if pingpong else 0x3c000, 256))
				olen.append(256)

				await aux_stream_pingpong(
					stream=stream,
					# config=configs,
					config_id = 1 if pingpong==False else 2,
					iptrs=iptrs, idata=idata,
					optrs=optrs, odata=odata, olen =olen,
					pingpong=pingpong
				)

				iptrs.clear(), idata.clear()
				optrs.clear(), odata.clear(), olen.clear()
				# configs.clear()

				pingpong = not pingpong



	### End of GemmOp: %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [affine_map<(d0, d1, d2) -> (d0, d2)>, affine_map<(d0, d1, d2) -> (d2, d1)>, affine_map<(d0, d1, d2) -> (d0, d1)>], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "InputStationary", tile_size = array<i64: 2, 64, 4, 4>} : (memref<64x128xbf16>, memref<128x64xbf16>, memref<64x64xbf16>) -> memref<64x64xbf16>

	await stream.release()
	await stream.synchronize()
     
	
	print("arg_0",arg_0.shape,arg_0.dtype,arg_0)
	print("arg_1",arg_1.shape,arg_1.dtype,arg_1)
	print("arg_2",arg_2.shape,arg_2.dtype,arg_2)
