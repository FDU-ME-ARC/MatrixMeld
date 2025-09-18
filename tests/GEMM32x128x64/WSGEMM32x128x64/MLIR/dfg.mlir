#map = affine_map<(d0, d1, d2) -> (d0, d2)>
#map1 = affine_map<(d0, d1, d2) -> (d2, d1)>
#map2 = affine_map<(d0, d1, d2) -> (d0, d1)>
module {
  func.func @matmul_0(%arg0: memref<32x128xbf16>, %arg1: memref<128x64xbf16>, %arg2: memref<32x64xbf16>) -> memref<32x64xbf16> {
    %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [#map, #map1, #map2], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "WeightStationary", tile_size = array<i64: 8, 32, 4, 4>} : (memref<32x128xbf16>, memref<128x64xbf16>, memref<32x64xbf16>) -> memref<32x64xbf16>
    affine.for %arg3 = 0 to 64 step 4 {
      affine.for %arg4 = 0 to 128 step 32 {
        affine.for %arg5 = 0 to 32 step 32 {
          %1 = ADORA.BlockLoad %arg0 [%arg5, %arg4] : memref<32x128xbf16> -> memref<32x8xbf16> , stride [1, 4] {ADORAGemm, Id = "0", KernelName = "GEMMWS", Pingpong}
          %2 = ADORA.BlockLoad %arg0 [%arg5, %arg4 + 1] : memref<32x128xbf16> -> memref<32x8xbf16> , stride [1, 4] {ADORAGemm, Id = "1", KernelName = "GEMMWS", Pingpong}
          %3 = ADORA.BlockLoad %arg0 [%arg5, %arg4 + 2] : memref<32x128xbf16> -> memref<32x8xbf16> , stride [1, 4] {ADORAGemm, Id = "2", KernelName = "GEMMWS", Pingpong}
          %4 = ADORA.BlockLoad %arg0 [%arg5, %arg4 + 3] : memref<32x128xbf16> -> memref<32x8xbf16> , stride [1, 4] {ADORAGemm, Id = "3", KernelName = "GEMMWS", Pingpong}
          %5 = ADORA.BlockLoad %arg1 [%arg4, %arg3] : memref<128x64xbf16> -> memref<8x4xbf16> , stride [4, 1] {ADORAGemm, Id = "4", KernelName = "GEMMWS", Pingpong}
          %6 = ADORA.BlockLoad %arg1 [%arg4 + 1, %arg3] : memref<128x64xbf16> -> memref<8x4xbf16> , stride [4, 1] {ADORAGemm, Id = "5", KernelName = "GEMMWS", Pingpong}
          %7 = ADORA.BlockLoad %arg1 [%arg4 + 2, %arg3] : memref<128x64xbf16> -> memref<8x4xbf16> , stride [4, 1] {ADORAGemm, Id = "6", KernelName = "GEMMWS", Pingpong}
          %8 = ADORA.BlockLoad %arg1 [%arg4 + 3, %arg3] : memref<128x64xbf16> -> memref<8x4xbf16> , stride [4, 1] {ADORAGemm, Id = "7", KernelName = "GEMMWS", Pingpong}
          %9 = ADORA.BlockLoad %arg2 [%arg5, %arg3] : memref<32x64xbf16> -> memref<32x1xbf16>  {ADORAGemm, Id = "8", KernelName = "GEMMWS", Pingpong}
          %10 = ADORA.LocalMemAlloc memref<32x1xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMWS", Pingpong}
          %11 = ADORA.BlockLoad %arg2 [%arg5, %arg3 + 1] : memref<32x64xbf16> -> memref<32x1xbf16>  {ADORAGemm, Id = "10", KernelName = "GEMMWS", Pingpong}
          %12 = ADORA.LocalMemAlloc memref<32x1xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMWS", Pingpong}
          %13 = ADORA.BlockLoad %arg2 [%arg5, %arg3 + 2] : memref<32x64xbf16> -> memref<32x1xbf16>  {ADORAGemm, Id = "12", KernelName = "GEMMWS", Pingpong}
          %14 = ADORA.LocalMemAlloc memref<32x1xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMWS", Pingpong}
          %15 = ADORA.BlockLoad %arg2 [%arg5, %arg3 + 3] : memref<32x64xbf16> -> memref<32x1xbf16>  {ADORAGemm, Id = "14", KernelName = "GEMMWS", Pingpong}
          %16 = ADORA.LocalMemAlloc memref<32x1xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMWS", Pingpong}
          ADORA.kernel {
            affine.for %arg6 = 0 to 8 {
              %17 = affine.vector_load %5[%arg6, 0] {ADORAGemm, Pingpong} : memref<8x4xbf16>, vector<4xbf16>
              %18:4 = ADORA.deinterleaver %17 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              %19 = affine.vector_load %6[%arg6 + 1, 0] {ADORAGemm, Pingpong} : memref<8x4xbf16>, vector<4xbf16>
              %20:4 = ADORA.deinterleaver %19 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              %21 = affine.vector_load %7[%arg6 + 2, 0] {ADORAGemm, Pingpong} : memref<8x4xbf16>, vector<4xbf16>
              %22:4 = ADORA.deinterleaver %21 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              %23 = affine.vector_load %8[%arg6 + 3, 0] {ADORAGemm, Pingpong} : memref<8x4xbf16>, vector<4xbf16>
              %24:4 = ADORA.deinterleaver %23 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              affine.for %arg7 = 0 to 32 {
                %25 = affine.load %1[%arg7, %arg6] {ADORAGemm, Pingpong} : memref<32x8xbf16>
                %26 = arith.mulf %25, %18#0 {ADORAGemm} : bf16
                %27 = arith.mulf %25, %18#1 {ADORAGemm} : bf16
                %28 = arith.mulf %25, %18#2 {ADORAGemm} : bf16
                %29 = arith.mulf %25, %18#3 {ADORAGemm} : bf16
                %30 = affine.load %2[%arg7, %arg6] {ADORAGemm, Pingpong} : memref<32x8xbf16>
                %31 = arith.mulf %30, %20#0 {ADORAGemm} : bf16
                %32 = arith.addf %31, %26 {ADORAGemm} : bf16
                %33 = arith.mulf %30, %20#1 {ADORAGemm} : bf16
                %34 = arith.addf %33, %27 {ADORAGemm} : bf16
                %35 = arith.mulf %30, %20#2 {ADORAGemm} : bf16
                %36 = arith.addf %35, %28 {ADORAGemm} : bf16
                %37 = arith.mulf %30, %20#3 {ADORAGemm} : bf16
                %38 = arith.addf %37, %29 {ADORAGemm} : bf16
                %39 = affine.load %3[%arg7, %arg6] {ADORAGemm, Pingpong} : memref<32x8xbf16>
                %40 = arith.mulf %39, %22#0 {ADORAGemm} : bf16
                %41 = arith.addf %40, %32 {ADORAGemm} : bf16
                %42 = arith.mulf %39, %22#1 {ADORAGemm} : bf16
                %43 = arith.addf %42, %34 {ADORAGemm} : bf16
                %44 = arith.mulf %39, %22#2 {ADORAGemm} : bf16
                %45 = arith.addf %44, %36 {ADORAGemm} : bf16
                %46 = arith.mulf %39, %22#3 {ADORAGemm} : bf16
                %47 = arith.addf %46, %38 {ADORAGemm} : bf16
                %48 = affine.load %4[%arg7, %arg6] {ADORAGemm, Pingpong} : memref<32x8xbf16>
                %49 = arith.mulf %48, %24#0 {ADORAGemm} : bf16
                %50 = arith.addf %49, %41 {ADORAGemm} : bf16
                %51 = arith.mulf %48, %24#1 {ADORAGemm} : bf16
                %52 = arith.addf %51, %43 {ADORAGemm} : bf16
                %53 = arith.mulf %48, %24#2 {ADORAGemm} : bf16
                %54 = arith.addf %53, %45 {ADORAGemm} : bf16
                %55 = arith.mulf %48, %24#3 {ADORAGemm} : bf16
                %56 = arith.addf %55, %47 {ADORAGemm} : bf16
                %57 = affine.load %9[%arg7, 0] {ADORAGemm, Pingpong} : memref<32x1xbf16>
                %58 = arith.addf %50, %57 {ADORAGemm} : bf16
                affine.store %58, %10[%arg7, 0] {ADORAGemm, Pingpong} : memref<32x1xbf16>
                %59 = affine.load %11[%arg7, 0] {ADORAGemm, Pingpong} : memref<32x1xbf16>
                %60 = arith.addf %52, %59 {ADORAGemm} : bf16
                affine.store %60, %12[%arg7, 0] {ADORAGemm, Pingpong} : memref<32x1xbf16>
                %61 = affine.load %13[%arg7, 0] {ADORAGemm, Pingpong} : memref<32x1xbf16>
                %62 = arith.addf %54, %61 {ADORAGemm} : bf16
                affine.store %62, %14[%arg7, 0] {ADORAGemm, Pingpong} : memref<32x1xbf16>
                %63 = affine.load %15[%arg7, 0] {ADORAGemm, Pingpong} : memref<32x1xbf16>
                %64 = arith.addf %56, %63 {ADORAGemm} : bf16
                affine.store %64, %16[%arg7, 0] {ADORAGemm, Pingpong} : memref<32x1xbf16>
              } {ADORAGemm}
            } {ADORAGemm}
            ADORA.terminator {ADORAGemm}
          } {ADORAGemm, KernelName = "GEMMWS"}
          ADORA.BlockStore %10, %arg2 [%arg5, %arg3] : memref<32x1xbf16> -> memref<32x64xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMWS", Pingpong}
          ADORA.BlockStore %12, %arg2 [%arg5, %arg3 + 1] : memref<32x1xbf16> -> memref<32x64xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMWS", Pingpong}
          ADORA.BlockStore %14, %arg2 [%arg5, %arg3 + 2] : memref<32x1xbf16> -> memref<32x64xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMWS", Pingpong}
          ADORA.BlockStore %16, %arg2 [%arg5, %arg3 + 3] : memref<32x1xbf16> -> memref<32x64xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMWS", Pingpong}
        } {ADORAGemm}
      } {ADORAGemm}
    } {ADORAGemm}
    return %0 : memref<32x64xbf16>
  }
}

