#map = affine_map<(d0, d1, d2) -> (d0, d2)>
#map1 = affine_map<(d0, d1, d2) -> (d2, d1)>
#map2 = affine_map<(d0, d1, d2) -> (d0, d1)>
module {
  func.func @matmul_0(%arg0: memref<288x3072xbf16>, %arg1: memref<3072x768xbf16>, %arg2: memref<288x768xbf16>) -> memref<288x768xbf16> {
    %0 = "ADORATensor.Gemm"(%arg0, %arg1, %arg2) {linalg.memoized_indexing_maps = [#map, #map1, #map2], operandSegmentSizes = array<i32: 2, 1>, stationary_kind = "InputStationary", tile_size = array<i64: 2, 768, 4, 12>} : (memref<288x3072xbf16>, memref<3072x768xbf16>, memref<288x768xbf16>) -> memref<288x768xbf16>
    affine.for %arg3 = 0 to 3072 step 12 {
      affine.for %arg4 = 0 to 288 step 8 {
        affine.for %arg5 = 0 to 768 step 768 {
          %1 = ADORA.BlockLoad %arg0 [%arg4, %arg3] : memref<288x3072xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "0", KernelName = "GEMMIS", Pingpong}
          %2 = ADORA.BlockLoad %arg0 [%arg4, %arg3 + 4] : memref<288x3072xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "1", KernelName = "GEMMIS", Pingpong}
          %3 = ADORA.BlockLoad %arg0 [%arg4, %arg3 + 8] : memref<288x3072xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "2", KernelName = "GEMMIS", Pingpong}
          %4 = ADORA.BlockLoad %arg0 [%arg4 + 1, %arg3] : memref<288x3072xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "3", KernelName = "GEMMIS", Pingpong}
          %5 = ADORA.BlockLoad %arg0 [%arg4 + 1, %arg3 + 4] : memref<288x3072xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "4", KernelName = "GEMMIS", Pingpong}
          %6 = ADORA.BlockLoad %arg0 [%arg4 + 1, %arg3 + 8] : memref<288x3072xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "5", KernelName = "GEMMIS", Pingpong}
          %7 = ADORA.BlockLoad %arg0 [%arg4 + 2, %arg3] : memref<288x3072xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "6", KernelName = "GEMMIS", Pingpong}
          %8 = ADORA.BlockLoad %arg0 [%arg4 + 2, %arg3 + 4] : memref<288x3072xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "7", KernelName = "GEMMIS", Pingpong}
          %9 = ADORA.BlockLoad %arg0 [%arg4 + 2, %arg3 + 8] : memref<288x3072xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "8", KernelName = "GEMMIS", Pingpong}
          %10 = ADORA.BlockLoad %arg0 [%arg4 + 3, %arg3] : memref<288x3072xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "9", KernelName = "GEMMIS", Pingpong}
          %11 = ADORA.BlockLoad %arg0 [%arg4 + 3, %arg3 + 4] : memref<288x3072xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "10", KernelName = "GEMMIS", Pingpong}
          %12 = ADORA.BlockLoad %arg0 [%arg4 + 3, %arg3 + 8] : memref<288x3072xbf16> -> memref<2x4xbf16> , stride [4, 1] {ADORAGemm, Id = "11", KernelName = "GEMMIS", Pingpong}
          %13 = ADORA.BlockLoad %arg1 [%arg3, %arg5] : memref<3072x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "12", KernelName = "GEMMIS", Pingpong}
          %14 = ADORA.BlockLoad %arg1 [%arg3 + 1, %arg5] : memref<3072x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "13", KernelName = "GEMMIS", Pingpong}
          %15 = ADORA.BlockLoad %arg1 [%arg3 + 2, %arg5] : memref<3072x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "14", KernelName = "GEMMIS", Pingpong}
          %16 = ADORA.BlockLoad %arg1 [%arg3 + 3, %arg5] : memref<3072x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "15", KernelName = "GEMMIS", Pingpong}
          %17 = ADORA.BlockLoad %arg1 [%arg3 + 4, %arg5] : memref<3072x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "16", KernelName = "GEMMIS", Pingpong}
          %18 = ADORA.BlockLoad %arg1 [%arg3 + 5, %arg5] : memref<3072x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "17", KernelName = "GEMMIS", Pingpong}
          %19 = ADORA.BlockLoad %arg1 [%arg3 + 6, %arg5] : memref<3072x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "18", KernelName = "GEMMIS", Pingpong}
          %20 = ADORA.BlockLoad %arg1 [%arg3 + 7, %arg5] : memref<3072x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "19", KernelName = "GEMMIS", Pingpong}
          %21 = ADORA.BlockLoad %arg1 [%arg3 + 8, %arg5] : memref<3072x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "20", KernelName = "GEMMIS", Pingpong}
          %22 = ADORA.BlockLoad %arg1 [%arg3 + 9, %arg5] : memref<3072x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "21", KernelName = "GEMMIS", Pingpong}
          %23 = ADORA.BlockLoad %arg1 [%arg3 + 10, %arg5] : memref<3072x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "22", KernelName = "GEMMIS", Pingpong}
          %24 = ADORA.BlockLoad %arg1 [%arg3 + 11, %arg5] : memref<3072x768xbf16> -> memref<1x768xbf16>  {ADORAGemm, Id = "23", KernelName = "GEMMIS", Pingpong}
          %25 = ADORA.BlockLoad %arg2 [%arg4, %arg5] : memref<288x768xbf16> -> memref<2x768xbf16> , stride [4, 1] {ADORAGemm, Id = "24", KernelName = "GEMMIS", Pingpong}
          %26 = ADORA.LocalMemAlloc memref<2x768xbf16>  {ADORAGemm, Id = "25", KernelName = "GEMMIS", Pingpong}
          %27 = ADORA.BlockLoad %arg2 [%arg4 + 1, %arg5] : memref<288x768xbf16> -> memref<2x768xbf16> , stride [4, 1] {ADORAGemm, Id = "26", KernelName = "GEMMIS", Pingpong}
          %28 = ADORA.LocalMemAlloc memref<2x768xbf16>  {ADORAGemm, Id = "27", KernelName = "GEMMIS", Pingpong}
          %29 = ADORA.BlockLoad %arg2 [%arg4 + 2, %arg5] : memref<288x768xbf16> -> memref<2x768xbf16> , stride [4, 1] {ADORAGemm, Id = "28", KernelName = "GEMMIS", Pingpong}
          %30 = ADORA.LocalMemAlloc memref<2x768xbf16>  {ADORAGemm, Id = "29", KernelName = "GEMMIS", Pingpong}
          %31 = ADORA.BlockLoad %arg2 [%arg4 + 3, %arg5] : memref<288x768xbf16> -> memref<2x768xbf16> , stride [4, 1] {ADORAGemm, Id = "30", KernelName = "GEMMIS", Pingpong}
          %32 = ADORA.LocalMemAlloc memref<2x768xbf16>  {ADORAGemm, Id = "31", KernelName = "GEMMIS", Pingpong}
          ADORA.kernel {
            affine.for %arg6 = 0 to 2 {
              %33 = affine.vector_load %1[%arg6, 0] {ADORAGemm, Pingpong} : memref<2x4xbf16>, vector<4xbf16>
              %34:4 = ADORA.deinterleaver %33 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              %35 = affine.vector_load %2[%arg6, 4] {ADORAGemm, Pingpong} : memref<2x4xbf16>, vector<4xbf16>
              %36:4 = ADORA.deinterleaver %35 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              %37 = affine.vector_load %3[%arg6, 8] {ADORAGemm, Pingpong} : memref<2x4xbf16>, vector<4xbf16>
              %38:4 = ADORA.deinterleaver %37 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              %39 = affine.vector_load %4[%arg6 + 1, 0] {ADORAGemm, Pingpong} : memref<2x4xbf16>, vector<4xbf16>
              %40:4 = ADORA.deinterleaver %39 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              %41 = affine.vector_load %5[%arg6 + 1, 4] {ADORAGemm, Pingpong} : memref<2x4xbf16>, vector<4xbf16>
              %42:4 = ADORA.deinterleaver %41 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              %43 = affine.vector_load %6[%arg6 + 1, 8] {ADORAGemm, Pingpong} : memref<2x4xbf16>, vector<4xbf16>
              %44:4 = ADORA.deinterleaver %43 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              %45 = affine.vector_load %7[%arg6 + 2, 0] {ADORAGemm, Pingpong} : memref<2x4xbf16>, vector<4xbf16>
              %46:4 = ADORA.deinterleaver %45 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              %47 = affine.vector_load %8[%arg6 + 2, 4] {ADORAGemm, Pingpong} : memref<2x4xbf16>, vector<4xbf16>
              %48:4 = ADORA.deinterleaver %47 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              %49 = affine.vector_load %9[%arg6 + 2, 8] {ADORAGemm, Pingpong} : memref<2x4xbf16>, vector<4xbf16>
              %50:4 = ADORA.deinterleaver %49 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              %51 = affine.vector_load %10[%arg6 + 3, 0] {ADORAGemm, Pingpong} : memref<2x4xbf16>, vector<4xbf16>
              %52:4 = ADORA.deinterleaver %51 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              %53 = affine.vector_load %11[%arg6 + 3, 4] {ADORAGemm, Pingpong} : memref<2x4xbf16>, vector<4xbf16>
              %54:4 = ADORA.deinterleaver %53 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              %55 = affine.vector_load %12[%arg6 + 3, 8] {ADORAGemm, Pingpong} : memref<2x4xbf16>, vector<4xbf16>
              %56:4 = ADORA.deinterleaver %55 : vector<4xbf16> -> (bf16, bf16, bf16, bf16) {ADORAGemm}
              affine.for %arg7 = 0 to 768 {
                %57 = affine.load %13[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %58 = arith.mulf %34#0, %57 {ADORAGemm} : bf16
                %59 = affine.load %14[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %60 = arith.mulf %34#1, %59 {ADORAGemm} : bf16
                %61 = arith.addf %60, %58 {ADORAGemm} : bf16
                %62 = affine.load %15[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %63 = arith.mulf %34#2, %62 {ADORAGemm} : bf16
                %64 = arith.addf %63, %61 {ADORAGemm} : bf16
                %65 = affine.load %16[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %66 = arith.mulf %34#3, %65 {ADORAGemm} : bf16
                %67 = arith.addf %66, %64 {ADORAGemm} : bf16
                %68 = affine.load %17[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %69 = arith.mulf %36#0, %68 {ADORAGemm} : bf16
                %70 = arith.addf %69, %67 {ADORAGemm} : bf16
                %71 = affine.load %18[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %72 = arith.mulf %36#1, %71 {ADORAGemm} : bf16
                %73 = arith.addf %72, %70 {ADORAGemm} : bf16
                %74 = affine.load %19[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %75 = arith.mulf %36#2, %74 {ADORAGemm} : bf16
                %76 = arith.addf %75, %73 {ADORAGemm} : bf16
                %77 = affine.load %20[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %78 = arith.mulf %36#3, %77 {ADORAGemm} : bf16
                %79 = arith.addf %78, %76 {ADORAGemm} : bf16
                %80 = affine.load %21[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %81 = arith.mulf %38#0, %80 {ADORAGemm} : bf16
                %82 = arith.addf %81, %79 {ADORAGemm} : bf16
                %83 = affine.load %22[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %84 = arith.mulf %38#1, %83 {ADORAGemm} : bf16
                %85 = arith.addf %84, %82 {ADORAGemm} : bf16
                %86 = affine.load %23[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %87 = arith.mulf %38#2, %86 {ADORAGemm} : bf16
                %88 = arith.addf %87, %85 {ADORAGemm} : bf16
                %89 = affine.load %24[0, %arg7] {ADORAGemm, Pingpong} : memref<1x768xbf16>
                %90 = arith.mulf %38#3, %89 {ADORAGemm} : bf16
                %91 = arith.addf %90, %88 {ADORAGemm} : bf16
                %92 = arith.mulf %40#0, %57 {ADORAGemm} : bf16
                %93 = arith.mulf %40#1, %59 {ADORAGemm} : bf16
                %94 = arith.addf %93, %92 {ADORAGemm} : bf16
                %95 = arith.mulf %40#2, %62 {ADORAGemm} : bf16
                %96 = arith.addf %95, %94 {ADORAGemm} : bf16
                %97 = arith.mulf %40#3, %65 {ADORAGemm} : bf16
                %98 = arith.addf %97, %96 {ADORAGemm} : bf16
                %99 = arith.mulf %42#0, %68 {ADORAGemm} : bf16
                %100 = arith.addf %99, %98 {ADORAGemm} : bf16
                %101 = arith.mulf %42#1, %71 {ADORAGemm} : bf16
                %102 = arith.addf %101, %100 {ADORAGemm} : bf16
                %103 = arith.mulf %42#2, %74 {ADORAGemm} : bf16
                %104 = arith.addf %103, %102 {ADORAGemm} : bf16
                %105 = arith.mulf %42#3, %77 {ADORAGemm} : bf16
                %106 = arith.addf %105, %104 {ADORAGemm} : bf16
                %107 = arith.mulf %44#0, %80 {ADORAGemm} : bf16
                %108 = arith.addf %107, %106 {ADORAGemm} : bf16
                %109 = arith.mulf %44#1, %83 {ADORAGemm} : bf16
                %110 = arith.addf %109, %108 {ADORAGemm} : bf16
                %111 = arith.mulf %44#2, %86 {ADORAGemm} : bf16
                %112 = arith.addf %111, %110 {ADORAGemm} : bf16
                %113 = arith.mulf %44#3, %89 {ADORAGemm} : bf16
                %114 = arith.addf %113, %112 {ADORAGemm} : bf16
                %115 = arith.mulf %46#0, %57 {ADORAGemm} : bf16
                %116 = arith.mulf %46#1, %59 {ADORAGemm} : bf16
                %117 = arith.addf %116, %115 {ADORAGemm} : bf16
                %118 = arith.mulf %46#2, %62 {ADORAGemm} : bf16
                %119 = arith.addf %118, %117 {ADORAGemm} : bf16
                %120 = arith.mulf %46#3, %65 {ADORAGemm} : bf16
                %121 = arith.addf %120, %119 {ADORAGemm} : bf16
                %122 = arith.mulf %48#0, %68 {ADORAGemm} : bf16
                %123 = arith.addf %122, %121 {ADORAGemm} : bf16
                %124 = arith.mulf %48#1, %71 {ADORAGemm} : bf16
                %125 = arith.addf %124, %123 {ADORAGemm} : bf16
                %126 = arith.mulf %48#2, %74 {ADORAGemm} : bf16
                %127 = arith.addf %126, %125 {ADORAGemm} : bf16
                %128 = arith.mulf %48#3, %77 {ADORAGemm} : bf16
                %129 = arith.addf %128, %127 {ADORAGemm} : bf16
                %130 = arith.mulf %50#0, %80 {ADORAGemm} : bf16
                %131 = arith.addf %130, %129 {ADORAGemm} : bf16
                %132 = arith.mulf %50#1, %83 {ADORAGemm} : bf16
                %133 = arith.addf %132, %131 {ADORAGemm} : bf16
                %134 = arith.mulf %50#2, %86 {ADORAGemm} : bf16
                %135 = arith.addf %134, %133 {ADORAGemm} : bf16
                %136 = arith.mulf %50#3, %89 {ADORAGemm} : bf16
                %137 = arith.addf %136, %135 {ADORAGemm} : bf16
                %138 = arith.mulf %52#0, %57 {ADORAGemm} : bf16
                %139 = arith.mulf %52#1, %59 {ADORAGemm} : bf16
                %140 = arith.addf %139, %138 {ADORAGemm} : bf16
                %141 = arith.mulf %52#2, %62 {ADORAGemm} : bf16
                %142 = arith.addf %141, %140 {ADORAGemm} : bf16
                %143 = arith.mulf %52#3, %65 {ADORAGemm} : bf16
                %144 = arith.addf %143, %142 {ADORAGemm} : bf16
                %145 = arith.mulf %54#0, %68 {ADORAGemm} : bf16
                %146 = arith.addf %145, %144 {ADORAGemm} : bf16
                %147 = arith.mulf %54#1, %71 {ADORAGemm} : bf16
                %148 = arith.addf %147, %146 {ADORAGemm} : bf16
                %149 = arith.mulf %54#2, %74 {ADORAGemm} : bf16
                %150 = arith.addf %149, %148 {ADORAGemm} : bf16
                %151 = arith.mulf %54#3, %77 {ADORAGemm} : bf16
                %152 = arith.addf %151, %150 {ADORAGemm} : bf16
                %153 = arith.mulf %56#0, %80 {ADORAGemm} : bf16
                %154 = arith.addf %153, %152 {ADORAGemm} : bf16
                %155 = arith.mulf %56#1, %83 {ADORAGemm} : bf16
                %156 = arith.addf %155, %154 {ADORAGemm} : bf16
                %157 = arith.mulf %56#2, %86 {ADORAGemm} : bf16
                %158 = arith.addf %157, %156 {ADORAGemm} : bf16
                %159 = arith.mulf %56#3, %89 {ADORAGemm} : bf16
                %160 = arith.addf %159, %158 {ADORAGemm} : bf16
                %161 = affine.load %25[%arg6, %arg7] {ADORAGemm, Pingpong} : memref<2x768xbf16>
                %162 = arith.addf %91, %161 {ADORAGemm} : bf16
                affine.store %162, %26[%arg6, %arg7] {ADORAGemm, Pingpong} : memref<2x768xbf16>
                %163 = affine.load %27[%arg6, %arg7] {ADORAGemm, Pingpong} : memref<2x768xbf16>
                %164 = arith.addf %114, %163 {ADORAGemm} : bf16
                affine.store %164, %28[%arg6, %arg7] {ADORAGemm, Pingpong} : memref<2x768xbf16>
                %165 = affine.load %29[%arg6, %arg7] {ADORAGemm, Pingpong} : memref<2x768xbf16>
                %166 = arith.addf %137, %165 {ADORAGemm} : bf16
                affine.store %166, %30[%arg6, %arg7] {ADORAGemm, Pingpong} : memref<2x768xbf16>
                %167 = affine.load %31[%arg6, %arg7] {ADORAGemm, Pingpong} : memref<2x768xbf16>
                %168 = arith.addf %160, %167 {ADORAGemm} : bf16
                affine.store %168, %32[%arg6, %arg7] {ADORAGemm, Pingpong} : memref<2x768xbf16>
              } {ADORAGemm}
            } {ADORAGemm}
            ADORA.terminator {ADORAGemm}
          } {ADORAGemm, KernelName = "GEMMIS"}
          ADORA.BlockStore %26, %arg2 [%arg4, %arg5] : memref<2x768xbf16> -> memref<288x768xbf16> , stride [4, 1] {ADORAGemm, Id = "25", KernelName = "GEMMIS", Pingpong}
          ADORA.BlockStore %28, %arg2 [%arg4 + 1, %arg5] : memref<2x768xbf16> -> memref<288x768xbf16> , stride [4, 1] {ADORAGemm, Id = "27", KernelName = "GEMMIS", Pingpong}
          ADORA.BlockStore %30, %arg2 [%arg4 + 2, %arg5] : memref<2x768xbf16> -> memref<288x768xbf16> , stride [4, 1] {ADORAGemm, Id = "29", KernelName = "GEMMIS", Pingpong}
          ADORA.BlockStore %32, %arg2 [%arg4 + 3, %arg5] : memref<2x768xbf16> -> memref<288x768xbf16> , stride [4, 1] {ADORAGemm, Id = "31", KernelName = "GEMMIS", Pingpong}
        } {ADORAGemm}
      } {ADORAGemm}
    } {ADORAGemm}
    return %0 : memref<288x768xbf16>
  }
}

