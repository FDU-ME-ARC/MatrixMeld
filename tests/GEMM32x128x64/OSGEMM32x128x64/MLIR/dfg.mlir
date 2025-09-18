#map = affine_map<(d0, d1, d2) -> (d0, d2)>
#map1 = affine_map<(d0, d1, d2) -> (d2, d1)>
#map2 = affine_map<(d0, d1, d2) -> (d0, d1)>
module {
  func.func @matmul_0(%arg0: memref<32x128xbf16>, %arg1: memref<128x64xbf16>, %arg2: memref<32x64xbf16>) -> memref<32x64xbf16> {
    %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [#map, #map1, #map2], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "OutputStationary", tile_size = array<i64: 2, 128, 4, 4>} : (memref<32x128xbf16>, memref<128x64xbf16>, memref<32x64xbf16>) -> memref<32x64xbf16>
    affine.for %arg3 = 0 to 32 step 4 {
      affine.for %arg4 = 0 to 64 step 8 {
        affine.for %arg5 = 0 to 128 step 128 {
          %1 = ADORA.BlockLoad %arg0 [%arg3, %arg5] : memref<32x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "0", KernelName = "GEMMOS", Pingpong}
          %2 = ADORA.BlockLoad %arg0 [%arg3 + 1, %arg5] : memref<32x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "1", KernelName = "GEMMOS", Pingpong}
          %3 = ADORA.BlockLoad %arg0 [%arg3 + 2, %arg5] : memref<32x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "2", KernelName = "GEMMOS", Pingpong}
          %4 = ADORA.BlockLoad %arg0 [%arg3 + 3, %arg5] : memref<32x128xbf16> -> memref<1x128xbf16>  {ADORAGemm, Id = "3", KernelName = "GEMMOS", Pingpong}
          %5 = ADORA.BlockLoad %arg1 [%arg5, %arg4] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "4", KernelName = "GEMMOS", Pingpong}
          %6 = ADORA.BlockLoad %arg1 [%arg5, %arg4 + 1] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "5", KernelName = "GEMMOS", Pingpong}
          %7 = ADORA.BlockLoad %arg1 [%arg5, %arg4 + 2] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "6", KernelName = "GEMMOS", Pingpong}
          %8 = ADORA.BlockLoad %arg1 [%arg5, %arg4 + 3] : memref<128x64xbf16> -> memref<128x2xbf16> , stride [1, 4] {ADORAGemm, Id = "7", KernelName = "GEMMOS", Pingpong}
          %9 = ADORA.BlockLoad %arg2 [%arg3, %arg4] : memref<32x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "8", KernelName = "GEMMOS", Pingpong}
          %10 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "9", KernelName = "GEMMOS", Pingpong}
          %11 = ADORA.BlockLoad %arg2 [%arg3, %arg4 + 1] : memref<32x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "10", KernelName = "GEMMOS", Pingpong}
          %12 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "11", KernelName = "GEMMOS", Pingpong}
          %13 = ADORA.BlockLoad %arg2 [%arg3, %arg4 + 2] : memref<32x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "12", KernelName = "GEMMOS", Pingpong}
          %14 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
          %15 = ADORA.BlockLoad %arg2 [%arg3, %arg4 + 3] : memref<32x64xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "14", KernelName = "GEMMOS", Pingpong}
          %16 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
          ADORA.kernel {
            affine.for %arg6 = 0 to 2 {
              %cst = arith.constant {ADORAGemm} 0.000000e+00 : bf16
              %17:16 = affine.for %arg7 = 0 to 128 iter_args(%arg8 = %cst, %arg9 = %cst, %arg10 = %cst, %arg11 = %cst, %arg12 = %cst, %arg13 = %cst, %arg14 = %cst, %arg15 = %cst, %arg16 = %cst, %arg17 = %cst, %arg18 = %cst, %arg19 = %cst, %arg20 = %cst, %arg21 = %cst, %arg22 = %cst, %arg23 = %cst) -> (bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16) {
                %30 = affine.load %1[0, %arg7] {ADORAGemm, Pingpong} : memref<1x128xbf16>
                %31 = affine.load %5[%arg7, %arg6] {ADORAGemm, Pingpong} : memref<128x2xbf16>
                %32 = arith.mulf %30, %31 {ADORAGemm} : bf16
                %33 = affine.load %2[0, %arg7] {ADORAGemm, Pingpong} : memref<1x128xbf16>
                %34 = arith.mulf %33, %31 {ADORAGemm} : bf16
                %35 = affine.load %3[0, %arg7] {ADORAGemm, Pingpong} : memref<1x128xbf16>
                %36 = arith.mulf %35, %31 {ADORAGemm} : bf16
                %37 = affine.load %4[0, %arg7] {ADORAGemm, Pingpong} : memref<1x128xbf16>
                %38 = arith.mulf %37, %31 {ADORAGemm} : bf16
                %39 = affine.load %6[%arg7, %arg6] {ADORAGemm, Pingpong} : memref<128x2xbf16>
                %40 = arith.mulf %30, %39 {ADORAGemm} : bf16
                %41 = arith.mulf %33, %39 {ADORAGemm} : bf16
                %42 = arith.mulf %35, %39 {ADORAGemm} : bf16
                %43 = arith.mulf %37, %39 {ADORAGemm} : bf16
                %44 = affine.load %7[%arg7, %arg6] {ADORAGemm, Pingpong} : memref<128x2xbf16>
                %45 = arith.mulf %30, %44 {ADORAGemm} : bf16
                %46 = arith.mulf %33, %44 {ADORAGemm} : bf16
                %47 = arith.mulf %35, %44 {ADORAGemm} : bf16
                %48 = arith.mulf %37, %44 {ADORAGemm} : bf16
                %49 = affine.load %8[%arg7, %arg6] {ADORAGemm, Pingpong} : memref<128x2xbf16>
                %50 = arith.mulf %30, %49 {ADORAGemm} : bf16
                %51 = arith.mulf %33, %49 {ADORAGemm} : bf16
                %52 = arith.mulf %35, %49 {ADORAGemm} : bf16
                %53 = arith.mulf %37, %49 {ADORAGemm} : bf16
                %54 = arith.addf %32, %arg8 : bf16
                %55 = arith.addf %34, %arg9 : bf16
                %56 = arith.addf %36, %arg10 : bf16
                %57 = arith.addf %38, %arg11 : bf16
                %58 = arith.addf %40, %arg12 : bf16
                %59 = arith.addf %41, %arg13 : bf16
                %60 = arith.addf %42, %arg14 : bf16
                %61 = arith.addf %43, %arg15 : bf16
                %62 = arith.addf %45, %arg16 : bf16
                %63 = arith.addf %46, %arg17 : bf16
                %64 = arith.addf %47, %arg18 : bf16
                %65 = arith.addf %48, %arg19 : bf16
                %66 = arith.addf %50, %arg20 : bf16
                %67 = arith.addf %51, %arg21 : bf16
                %68 = arith.addf %52, %arg22 : bf16
                %69 = arith.addf %53, %arg23 : bf16
                affine.yield {ADORAGemm} %54, %55, %56, %57, %58, %59, %60, %61, %62, %63, %64, %65, %66, %67, %68, %69 : bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16
              } {ADORAGemm}
              %18 = ADORA.interleaver %17#0, %17#1, %17#2, %17#3 : bf16, bf16, bf16, bf16 -> vector<4xbf16> {ADORAGemm}
              %19 = affine.vector_load %9[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %20 = arith.addf %18, %19 {ADORAGemm} : vector<4xbf16>
              affine.vector_store %20, %10[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %21 = ADORA.interleaver %17#4, %17#5, %17#6, %17#7 : bf16, bf16, bf16, bf16 -> vector<4xbf16> {ADORAGemm}
              %22 = affine.vector_load %11[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %23 = arith.addf %21, %22 {ADORAGemm} : vector<4xbf16>
              affine.vector_store %23, %12[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %24 = ADORA.interleaver %17#8, %17#9, %17#10, %17#11 : bf16, bf16, bf16, bf16 -> vector<4xbf16> {ADORAGemm}
              %25 = affine.vector_load %13[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %26 = arith.addf %24, %25 {ADORAGemm} : vector<4xbf16>
              affine.vector_store %26, %14[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %27 = ADORA.interleaver %17#12, %17#13, %17#14, %17#15 : bf16, bf16, bf16, bf16 -> vector<4xbf16> {ADORAGemm}
              %28 = affine.vector_load %15[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %29 = arith.addf %27, %28 {ADORAGemm} : vector<4xbf16>
              affine.vector_store %29, %16[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
            } {ADORAGemm}
            ADORA.terminator {ADORAGemm}
          } {ADORAGemm, KernelName = "GEMMOS"}
          ADORA.BlockStore %10, %arg2 [%arg3, %arg4] : memref<4x2xbf16> -> memref<32x64xbf16> , stride [1, 4] {ADORAGemm, Id = "9", KernelName = "GEMMOS", Pingpong}
          ADORA.BlockStore %12, %arg2 [%arg3, %arg4 + 1] : memref<4x2xbf16> -> memref<32x64xbf16> , stride [1, 4] {ADORAGemm, Id = "11", KernelName = "GEMMOS", Pingpong}
          ADORA.BlockStore %14, %arg2 [%arg3, %arg4 + 2] : memref<4x2xbf16> -> memref<32x64xbf16> , stride [1, 4] {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
          ADORA.BlockStore %16, %arg2 [%arg3, %arg4 + 3] : memref<4x2xbf16> -> memref<32x64xbf16> , stride [1, 4] {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
        } {ADORAGemm}
      } {ADORAGemm}
    } {ADORAGemm}
    return %0 : memref<32x64xbf16>
  }
}

