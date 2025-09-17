#map = affine_map<(d0, d1, d2) -> (d0, d2)>
#map1 = affine_map<(d0, d1, d2) -> (d2, d1)>
#map2 = affine_map<(d0, d1, d2) -> (d0, d1)>
module {
  func.func @matmul_0(%arg0: memref<8x768xbf16>, %arg1: memref<768x768xbf16>, %arg2: memref<8x768xbf16>) -> memref<8x768xbf16> {
    %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [#map, #map1, #map2], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "OutputStationary", tile_size = array<i64: 2, 768, 8, 4>} : (memref<8x768xbf16>, memref<768x768xbf16>, memref<8x768xbf16>) -> memref<8x768xbf16>
    affine.for %arg3 = 0 to 8 step 8 {
      affine.for %arg4 = 0 to 768 step 8 {
        affine.for %arg5 = 0 to 768 step 768 {
          %1 = ADORA.BlockLoad %arg0 [%arg3, %arg5] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "0", KernelName = "GEMMOS", Pingpong}
          %2 = ADORA.BlockLoad %arg0 [%arg3 + 1, %arg5] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "1", KernelName = "GEMMOS", Pingpong}
          %3 = ADORA.BlockLoad %arg0 [%arg3 + 2, %arg5] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "2", KernelName = "GEMMOS", Pingpong}
          %4 = ADORA.BlockLoad %arg0 [%arg3 + 3, %arg5] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "3", KernelName = "GEMMOS", Pingpong}
          %5 = ADORA.BlockLoad %arg0 [%arg3 + 4, %arg5] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "4", KernelName = "GEMMOS", Pingpong}
          %6 = ADORA.BlockLoad %arg0 [%arg3 + 5, %arg5] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "5", KernelName = "GEMMOS", Pingpong}
          %7 = ADORA.BlockLoad %arg0 [%arg3 + 6, %arg5] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "6", KernelName = "GEMMOS", Pingpong}
          %8 = ADORA.BlockLoad %arg0 [%arg3 + 7, %arg5] : memref<8x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "7", KernelName = "GEMMOS", Pingpong}
          %9 = ADORA.BlockLoad %arg1 [%arg5, %arg4] : memref<768x768xbf16> -> memref<768x2xbf16> , stride [1, 4] {ADORAGemm, Id = "8", KernelName = "GEMMOS", Pingpong}
          %10 = ADORA.BlockLoad %arg1 [%arg5, %arg4 + 1] : memref<768x768xbf16> -> memref<768x2xbf16> , stride [1, 4] {ADORAGemm, Id = "9", KernelName = "GEMMOS", Pingpong}
          %11 = ADORA.BlockLoad %arg1 [%arg5, %arg4 + 2] : memref<768x768xbf16> -> memref<768x2xbf16> , stride [1, 4] {ADORAGemm, Id = "10", KernelName = "GEMMOS", Pingpong}
          %12 = ADORA.BlockLoad %arg1 [%arg5, %arg4 + 3] : memref<768x768xbf16> -> memref<768x2xbf16> , stride [1, 4] {ADORAGemm, Id = "11", KernelName = "GEMMOS", Pingpong}
          %13 = ADORA.BlockLoad %arg2 [%arg3, %arg4] : memref<8x768xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "12", KernelName = "GEMMOS", Pingpong}
          %14 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
          %15 = ADORA.BlockLoad %arg2 [%arg3 + 4, %arg4] : memref<8x768xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "14", KernelName = "GEMMOS", Pingpong}
          %16 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
          %17 = ADORA.BlockLoad %arg2 [%arg3, %arg4 + 1] : memref<8x768xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "16", KernelName = "GEMMOS", Pingpong}
          %18 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "17", KernelName = "GEMMOS", Pingpong}
          %19 = ADORA.BlockLoad %arg2 [%arg3 + 4, %arg4 + 1] : memref<8x768xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "18", KernelName = "GEMMOS", Pingpong}
          %20 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "19", KernelName = "GEMMOS", Pingpong}
          %21 = ADORA.BlockLoad %arg2 [%arg3, %arg4 + 2] : memref<8x768xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "20", KernelName = "GEMMOS", Pingpong}
          %22 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "21", KernelName = "GEMMOS", Pingpong}
          %23 = ADORA.BlockLoad %arg2 [%arg3 + 4, %arg4 + 2] : memref<8x768xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "22", KernelName = "GEMMOS", Pingpong}
          %24 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "23", KernelName = "GEMMOS", Pingpong}
          %25 = ADORA.BlockLoad %arg2 [%arg3, %arg4 + 3] : memref<8x768xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "24", KernelName = "GEMMOS", Pingpong}
          %26 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "25", KernelName = "GEMMOS", Pingpong}
          %27 = ADORA.BlockLoad %arg2 [%arg3 + 4, %arg4 + 3] : memref<8x768xbf16> -> memref<4x2xbf16> , stride [1, 4] {ADORAGemm, Id = "26", KernelName = "GEMMOS", Pingpong}
          %28 = ADORA.LocalMemAlloc memref<4x2xbf16>  {ADORAGemm, Id = "27", KernelName = "GEMMOS", Pingpong}
          ADORA.kernel {
            affine.for %arg6 = 0 to 2 {
              %cst = arith.constant {ADORAGemm} 0.000000e+00 : bf16
              %29:32 = affine.for %arg7 = 0 to 768 iter_args(%arg8 = %cst, %arg9 = %cst, %arg10 = %cst, %arg11 = %cst, %arg12 = %cst, %arg13 = %cst, %arg14 = %cst, %arg15 = %cst, %arg16 = %cst, %arg17 = %cst, %arg18 = %cst, %arg19 = %cst, %arg20 = %cst, %arg21 = %cst, %arg22 = %cst, %arg23 = %cst, %arg24 = %cst, %arg25 = %cst, %arg26 = %cst, %arg27 = %cst, %arg28 = %cst, %arg29 = %cst, %arg30 = %cst, %arg31 = %cst, %arg32 = %cst, %arg33 = %cst, %arg34 = %cst, %arg35 = %cst, %arg36 = %cst, %arg37 = %cst, %arg38 = %cst, %arg39 = %cst) -> (bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16) {
                %54 = affine.load %1[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %55 = affine.load %9[%arg7, %arg6] {ADORAGemm, Pingpong} : memref<768x2xbf16>
                %56 = arith.mulf %54, %55 {ADORAGemm} : bf16
                %57 = affine.load %2[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %58 = arith.mulf %57, %55 {ADORAGemm} : bf16
                %59 = affine.load %3[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %60 = arith.mulf %59, %55 {ADORAGemm} : bf16
                %61 = affine.load %4[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %62 = arith.mulf %61, %55 {ADORAGemm} : bf16
                %63 = affine.load %5[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %64 = arith.mulf %63, %55 {ADORAGemm} : bf16
                %65 = affine.load %6[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %66 = arith.mulf %65, %55 {ADORAGemm} : bf16
                %67 = affine.load %7[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %68 = arith.mulf %67, %55 {ADORAGemm} : bf16
                %69 = affine.load %8[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %70 = arith.mulf %69, %55 {ADORAGemm} : bf16
                %71 = affine.load %10[%arg7, %arg6] {ADORAGemm, Pingpong} : memref<768x2xbf16>
                %72 = arith.mulf %54, %71 {ADORAGemm} : bf16
                %73 = arith.mulf %57, %71 {ADORAGemm} : bf16
                %74 = arith.mulf %59, %71 {ADORAGemm} : bf16
                %75 = arith.mulf %61, %71 {ADORAGemm} : bf16
                %76 = arith.mulf %63, %71 {ADORAGemm} : bf16
                %77 = arith.mulf %65, %71 {ADORAGemm} : bf16
                %78 = arith.mulf %67, %71 {ADORAGemm} : bf16
                %79 = arith.mulf %69, %71 {ADORAGemm} : bf16
                %80 = affine.load %11[%arg7, %arg6] {ADORAGemm, Pingpong} : memref<768x2xbf16>
                %81 = arith.mulf %54, %80 {ADORAGemm} : bf16
                %82 = arith.mulf %57, %80 {ADORAGemm} : bf16
                %83 = arith.mulf %59, %80 {ADORAGemm} : bf16
                %84 = arith.mulf %61, %80 {ADORAGemm} : bf16
                %85 = arith.mulf %63, %80 {ADORAGemm} : bf16
                %86 = arith.mulf %65, %80 {ADORAGemm} : bf16
                %87 = arith.mulf %67, %80 {ADORAGemm} : bf16
                %88 = arith.mulf %69, %80 {ADORAGemm} : bf16
                %89 = affine.load %12[%arg7, %arg6] {ADORAGemm, Pingpong} : memref<768x2xbf16>
                %90 = arith.mulf %54, %89 {ADORAGemm} : bf16
                %91 = arith.mulf %57, %89 {ADORAGemm} : bf16
                %92 = arith.mulf %59, %89 {ADORAGemm} : bf16
                %93 = arith.mulf %61, %89 {ADORAGemm} : bf16
                %94 = arith.mulf %63, %89 {ADORAGemm} : bf16
                %95 = arith.mulf %65, %89 {ADORAGemm} : bf16
                %96 = arith.mulf %67, %89 {ADORAGemm} : bf16
                %97 = arith.mulf %69, %89 {ADORAGemm} : bf16
                %98 = arith.addf %56, %arg8 : bf16
                %99 = arith.addf %58, %arg9 : bf16
                %100 = arith.addf %60, %arg10 : bf16
                %101 = arith.addf %62, %arg11 : bf16
                %102 = arith.addf %64, %arg12 : bf16
                %103 = arith.addf %66, %arg13 : bf16
                %104 = arith.addf %68, %arg14 : bf16
                %105 = arith.addf %70, %arg15 : bf16
                %106 = arith.addf %72, %arg16 : bf16
                %107 = arith.addf %73, %arg17 : bf16
                %108 = arith.addf %74, %arg18 : bf16
                %109 = arith.addf %75, %arg19 : bf16
                %110 = arith.addf %76, %arg20 : bf16
                %111 = arith.addf %77, %arg21 : bf16
                %112 = arith.addf %78, %arg22 : bf16
                %113 = arith.addf %79, %arg23 : bf16
                %114 = arith.addf %81, %arg24 : bf16
                %115 = arith.addf %82, %arg25 : bf16
                %116 = arith.addf %83, %arg26 : bf16
                %117 = arith.addf %84, %arg27 : bf16
                %118 = arith.addf %85, %arg28 : bf16
                %119 = arith.addf %86, %arg29 : bf16
                %120 = arith.addf %87, %arg30 : bf16
                %121 = arith.addf %88, %arg31 : bf16
                %122 = arith.addf %90, %arg32 : bf16
                %123 = arith.addf %91, %arg33 : bf16
                %124 = arith.addf %92, %arg34 : bf16
                %125 = arith.addf %93, %arg35 : bf16
                %126 = arith.addf %94, %arg36 : bf16
                %127 = arith.addf %95, %arg37 : bf16
                %128 = arith.addf %96, %arg38 : bf16
                %129 = arith.addf %97, %arg39 : bf16
                affine.yield {ADORAGemm} %98, %99, %100, %101, %102, %103, %104, %105, %106, %107, %108, %109, %110, %111, %112, %113, %114, %115, %116, %117, %118, %119, %120, %121, %122, %123, %124, %125, %126, %127, %128, %129 : bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16, bf16
              } {ADORAGemm}
              %30 = ADORA.interleaver %29#0, %29#1, %29#2, %29#3 : bf16, bf16, bf16, bf16 -> vector<4xbf16> {ADORAGemm}
              %31 = affine.vector_load %13[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %32 = arith.addf %30, %31 {ADORAGemm} : vector<4xbf16>
              affine.vector_store %32, %14[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %33 = ADORA.interleaver %29#4, %29#5, %29#6, %29#7 : bf16, bf16, bf16, bf16 -> vector<4xbf16> {ADORAGemm}
              %34 = affine.vector_load %15[4, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %35 = arith.addf %33, %34 {ADORAGemm} : vector<4xbf16>
              affine.vector_store %35, %16[4, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %36 = ADORA.interleaver %29#8, %29#9, %29#10, %29#11 : bf16, bf16, bf16, bf16 -> vector<4xbf16> {ADORAGemm}
              %37 = affine.vector_load %17[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %38 = arith.addf %36, %37 {ADORAGemm} : vector<4xbf16>
              affine.vector_store %38, %18[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %39 = ADORA.interleaver %29#12, %29#13, %29#14, %29#15 : bf16, bf16, bf16, bf16 -> vector<4xbf16> {ADORAGemm}
              %40 = affine.vector_load %19[4, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %41 = arith.addf %39, %40 {ADORAGemm} : vector<4xbf16>
              affine.vector_store %41, %20[4, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %42 = ADORA.interleaver %29#16, %29#17, %29#18, %29#19 : bf16, bf16, bf16, bf16 -> vector<4xbf16> {ADORAGemm}
              %43 = affine.vector_load %21[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %44 = arith.addf %42, %43 {ADORAGemm} : vector<4xbf16>
              affine.vector_store %44, %22[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %45 = ADORA.interleaver %29#20, %29#21, %29#22, %29#23 : bf16, bf16, bf16, bf16 -> vector<4xbf16> {ADORAGemm}
              %46 = affine.vector_load %23[4, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %47 = arith.addf %45, %46 {ADORAGemm} : vector<4xbf16>
              affine.vector_store %47, %24[4, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %48 = ADORA.interleaver %29#24, %29#25, %29#26, %29#27 : bf16, bf16, bf16, bf16 -> vector<4xbf16> {ADORAGemm}
              %49 = affine.vector_load %25[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %50 = arith.addf %48, %49 {ADORAGemm} : vector<4xbf16>
              affine.vector_store %50, %26[0, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %51 = ADORA.interleaver %29#28, %29#29, %29#30, %29#31 : bf16, bf16, bf16, bf16 -> vector<4xbf16> {ADORAGemm}
              %52 = affine.vector_load %27[4, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
              %53 = arith.addf %51, %52 {ADORAGemm} : vector<4xbf16>
              affine.vector_store %53, %28[4, %arg6] {ADORAGemm, Pingpong} : memref<4x2xbf16>, vector<4xbf16>
            } {ADORAGemm}
            ADORA.terminator {ADORAGemm}
          } {ADORAGemm, KernelName = "GEMMOS"}
          ADORA.BlockStore %14, %arg2 [%arg3, %arg4] : memref<4x2xbf16> -> memref<8x768xbf16> , stride [1, 4] {ADORAGemm, Id = "13", KernelName = "GEMMOS", Pingpong}
          ADORA.BlockStore %16, %arg2 [%arg3 + 4, %arg4] : memref<4x2xbf16> -> memref<8x768xbf16> , stride [1, 4] {ADORAGemm, Id = "15", KernelName = "GEMMOS", Pingpong}
          ADORA.BlockStore %18, %arg2 [%arg3, %arg4 + 1] : memref<4x2xbf16> -> memref<8x768xbf16> , stride [1, 4] {ADORAGemm, Id = "17", KernelName = "GEMMOS", Pingpong}
          ADORA.BlockStore %20, %arg2 [%arg3 + 4, %arg4 + 1] : memref<4x2xbf16> -> memref<8x768xbf16> , stride [1, 4] {ADORAGemm, Id = "19", KernelName = "GEMMOS", Pingpong}
          ADORA.BlockStore %22, %arg2 [%arg3, %arg4 + 2] : memref<4x2xbf16> -> memref<8x768xbf16> , stride [1, 4] {ADORAGemm, Id = "21", KernelName = "GEMMOS", Pingpong}
          ADORA.BlockStore %24, %arg2 [%arg3 + 4, %arg4 + 2] : memref<4x2xbf16> -> memref<8x768xbf16> , stride [1, 4] {ADORAGemm, Id = "23", KernelName = "GEMMOS", Pingpong}
          ADORA.BlockStore %26, %arg2 [%arg3, %arg4 + 3] : memref<4x2xbf16> -> memref<8x768xbf16> , stride [1, 4] {ADORAGemm, Id = "25", KernelName = "GEMMOS", Pingpong}
          ADORA.BlockStore %28, %arg2 [%arg3 + 4, %arg4 + 3] : memref<4x2xbf16> -> memref<8x768xbf16> , stride [1, 4] {ADORAGemm, Id = "27", KernelName = "GEMMOS", Pingpong}
        } {ADORAGemm}
      } {ADORAGemm}
    } {ADORAGemm}
    return %0 : memref<8x768xbf16>
  }
}

