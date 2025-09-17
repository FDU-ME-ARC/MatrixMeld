
//===----------------------------------------------------------------------===//
//
// Automatically generated file for CGRA call function in ADORA.
//
//===----------------------------------------------------------------------===//

//===----------------------------------------------------------------------===//
// Configuration Data 
//===----------------------------------------------------------------------===//
/// IntVecAdd
volatile unsigned short cin_IntVecAdd[17][3] __attribute__((aligned(8))) = {
		{0x0000, 0x0001, 0x0898},
		{0x2400, 0x0000, 0x0899},
		{0x0000, 0x0000, 0x0920},
		{0x0000, 0x0000, 0x0928},
		{0x3000, 0x4001, 0x09a0},
		{0x0001, 0x0000, 0x09a1},
		{0x0000, 0x0000, 0x09a2},
		{0x0000, 0x2208, 0x09a3},
		{0x0080, 0x0000, 0x09a4},
		{0x1000, 0x4001, 0x09a8},
		{0x0001, 0x0000, 0x09a9},
		{0x0000, 0x0000, 0x09aa},
		{0x0000, 0x0008, 0x09ab},
		{0x0000, 0x4001, 0x09b0},
		{0x0001, 0x0000, 0x09b1},
		{0x0000, 0x0000, 0x09b2},
		{0x0000, 0x0008, 0x09b3},
	};

/*
  "axilite_addr_bit_with" : 8,
  "reg_bit_width" : 8,
reg address map:
  "reg_exe_iob_ens_3" : "0x8",
  "reg_exe_iob_ens_2" : "0x7",
  "reg_exe_iob_ens_1" : "0x6",
  "reg_exe_iob_ens_0" : "0x5",
  "reg_cfg_base_addr_1" : "0x1",
  "reg_cfg_num_1" : "0x3",
  "reg_cfg_base_addr_0" : "0x0",
  "reg_cfg_en" : "0x4",
  "reg_exe_start" : "0xA",
  "reg_exe_done" : "0xB",
  "reg_cfg_num_0" : "0x2",
*/

void IntVecAdd(){
  int16_t a[20] = {0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19};
  int16_t b[20] = {20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39};
  int16_t c[20]; /// c should equal to a+b

  /// %0 = ADORA.BlockLoad %arg0 [0] : memref<?xi32> -> memref<20xi32>  {Id = "0", KernelName = "IntVecAdd"}
  axi_load_data(a, /*slave address*/0x20000, /*data bytes*/80);
  
  /// %1 = ADORA.BlockLoad %arg1 [0] : memref<?xi32> -> memref<20xi32>  {Id = "1", KernelName = "IntVecAdd"}
  axi_load_data(b, /*slave address*/0x22000, /*data bytes*/80);
  
  /// IntVecAdd
  /// load and config
  axi_load_data((void*)cin_IntVecAdd, /*slave address*/0x40000, /*data bytes*/102);
  
  // config(0x0, 17, _task_id, 0);
  /// set cfg base addr
  axi_l_write(/*reg address*/0x0, /*value(8bit)*/0x00); //0x0: reg_cfg_base_addr_0
  axi_l_write(/*reg address*/0x1, /*value(8bit)*/0x00); //0x1: reg_cfg_base_addr_1

  /// set cfg num
  axi_l_write(/*reg address*/0x2, /*value(8bit)*/17); //0x2: reg_cfg_num_0
  axi_l_write(/*reg address*/0x3, /*value(8bit)*/0x00); //0x3: reg_cfg_num_1
  
  /// start cfg
  axi_l_write(/*reg address*/0x4, /*value(8bit)*/0x01); //0x4: reg_cfg_en

  /// execute
  // execute(0x000e0000, _task_id, EX_DEP_ST_LAST_TASK);
  /// set iobs
  axi_l_write(/*reg address*/0x5, /*value(8bit)*/0x00);// "reg_exe_iob_ens_0" : "0x5", 
  axi_l_write(/*reg address*/0x6, /*value(8bit)*/0x00);// "reg_exe_iob_ens_1" : "0x6",
  axi_l_write(/*reg address*/0x7, /*value(8bit)*/0x0e);// "reg_exe_iob_ens_2" : "0x7",
  axi_l_write(/*reg address*/0x8, /*value(8bit)*/0x00);// "reg_exe_iob_ens_3" : "0x8",
  /// start exe
  axi_l_write(/*reg address*/0x9 /*value(8bit)*/0x01); //0x09: reg_exe_start

  /// wait until done
  int8_t done = 0;
  while(1){
    axi_l_read(done,/*reg address*/0xa); //0x0a: reg_exe_done
    if(done == 1){
      break;
    }
  }



  /// ADORA.BlockStore %2, %arg2 [0] : memref<20xi32> -> memref<?xi32> , stride [2] {Id = "2", KernelName = "IntVecAdd"}
  axi_store_data(c, /*SPM=*/0x24000, /*bytes*/ 80);
  fence(1);

  //// print
  for(int i= 0; i < 20; i++){
    printf("%d, %d, %d\n", a[i], b[i], c[i]);
  }
}


main(){
  IntVecAdd();
}
