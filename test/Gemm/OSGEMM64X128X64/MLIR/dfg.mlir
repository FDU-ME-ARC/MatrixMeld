#map = affine_map<(d0, d1, d2) -> (d0, d2)>
#map1 = affine_map<(d0, d1, d2) -> (d2, d1)>
#map2 = affine_map<(d0, d1, d2) -> (d0, d1)>
module {
  func.func @matmul_0(%arg0: memref<64x128xbf16>, %arg1: memref<128x64xbf16>, %arg2: memref<64x64xbf16>) -> memref<64x64xbf16> {
    %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [#map, #map1, #map2], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "OutputStationary", tile_size = array<i64: 2, 128, 2, 2>} : (memref<64x128xbf16>, memref<128x64xbf16>, memref<64x64xbf16>) -> memref<64x64xbf16>
    affine.for %arg3 = 0 to 64 step 2 {
      affine.for %arg4 = 0 to 64 step 4 {
        affine.for %arg5 = 0 to 128 step 128 {
          %1 = ADORA.BlockLoad %arg0 [%arg3, %arg5] : memref<64x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "0", KernelName = "GEMMOS", Pingpong}
          %2 = ADORA.BlockLoad %arg0 [%arg3 + 1, %arg5] : memref<64x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "1", KernelName = "GEMMOS", Pingpong}
          %3 = ADORA.BlockLoad %arg1 [%arg5, %arg4] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 2] {ADORAGemm, Id = "2", KernelName = "GEMMOS", Pingpong}
          %4 = ADORA.BlockLoad %arg1 [%arg5, %arg4 + 1] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 2] {ADORAGemm, Id = "3", KernelName = "GEMMOS", Pingpong}
          %5 = ADORA.BlockLoad %arg0 [%arg3, %arg4] : memref<64x128xbf16> -> memref<2x2xbf16> , stride [1, 2] {ADORAGemm, Id = "4", KernelName = "GEMMOS", Pingpong}
          %6 = ADORA.LocalMemAlloc memref<2x2xbf16>  {ADORAGemm, Id = "5", KernelName = "GEMMOS", Pingpong}
          %7 = ADORA.BlockLoad %arg0 [%arg3, %arg4 + 1] : memref<64x128xbf16> -> memref<2x2xbf16> , stride [1, 2] {ADORAGemm, Id = "6", KernelName = "GEMMOS", Pingpong}
          %8 = ADORA.LocalMemAlloc memref<2x2xbf16>  {ADORAGemm, Id = "7", KernelName = "GEMMOS", Pingpong}
          ADORA.kernel {
            affine.for %arg6 = 0 to 2 {
              %cst = arith.constant {ADORAGemm} 0.000000e+00 : bf16
              %9:4 = affine.for %arg7 = 0 to 128 iter_args(%arg8 = %cst, %arg9 = %cst, %arg10 = %cst, %arg11 = %cst) -> (bf16, bf16, bf16, bf16) {
                %16 = affine.load %1[0, %arg7] {ADORAGemm, Pingpong} : memref<1x128xbf16>
                %17 = affine.load %3[%arg7, %arg6] {ADORAGemm, Pingpong} : memref<128x2xbf16>
                %18 = arith.mulf %16, %17 {ADORAGemm} : bf16
                %19 = affine.load %2[0, %arg7] {ADORAGemm, Pingpong} : memref<1x128xbf16>
                %20 = arith.mulf %19, %17 {ADORAGemm} : bf16
                %21 = affine.load %4[%arg7, %arg6] {ADORAGemm, Pingpong} : memref<128x2xbf16>
                %22 = arith.mulf %16, %21 {ADORAGemm} : bf16
                %23 = arith.mulf %19, %21 {ADORAGemm} : bf16
                %24 = arith.addf %18, %arg8 : bf16
                %25 = arith.addf %20, %arg9 : bf16
                %26 = arith.addf %22, %arg10 : bf16
                %27 = arith.addf %23, %arg11 : bf16
                affine.yield {ADORAGemm} %24, %25, %26, %27 : bf16, bf16, bf16, bf16
              } {ADORAGemm}
              %10 = ADORA.interleaver %9#0, %9#1 : bf16, bf16 -> vector<2xbf16> {ADORAGemm}
              %11 = affine.vector_load %5[0, %arg6] {ADORAGemm, Pingpong} : memref<2x2xbf16>, vector<2xbf16>
              %12 = arith.addf %10, %11 {ADORAGemm} : vector<2xbf16>
              affine.vector_store %12, %6[0, %arg6] {ADORAGemm, Pingpong} : memref<2x2xbf16>, vector<2xbf16>
              %13 = ADORA.interleaver %9#2, %9#3 : bf16, bf16 -> vector<2xbf16> {ADORAGemm}
              %14 = affine.vector_load %7[0, %arg6] {ADORAGemm, Pingpong} : memref<2x2xbf16>, vector<2xbf16>
              %15 = arith.addf %13, %14 {ADORAGemm} : vector<2xbf16>
              affine.vector_store %15, %8[0, %arg6] {ADORAGemm, Pingpong} : memref<2x2xbf16>, vector<2xbf16>
            } {ADORAGemm}
            ADORA.terminator {ADORAGemm}
          } {ADORAGemm, KernelName = "GEMMOS"}
          ADORA.BlockStore %6, %arg2 [%arg3, %arg4] : memref<2x2xbf16> -> memref<64x64xbf16> , stride [1, 2] {ADORAGemm, Id = "5", KernelName = "GEMMOS", Pingpong}
          ADORA.BlockStore %8, %arg2 [%arg3, %arg4 + 1] : memref<2x2xbf16> -> memref<64x64xbf16> , stride [1, 2] {ADORAGemm, Id = "7", KernelName = "GEMMOS", Pingpong}
        } {ADORAGemm}
      } {ADORAGemm}
    } {ADORAGemm}
    return %0 : memref<64x64xbf16>
  }
}

