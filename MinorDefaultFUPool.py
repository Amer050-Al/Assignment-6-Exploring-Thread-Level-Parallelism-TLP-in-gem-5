# Excerpt from MinorDefaultFUPool.py – modify the FloatSimdFU definition

FloatSimdFU = MinorFU(
    opClasses=[
        OpClass.FloatSimdAdd, OpClass.FloatSimdCmp, OpClass.FloatSimdConv,
        OpClass.FloatSimdDiv, OpClass.FloatSimdFMA, OpClass.FloatSimdMisc,
        OpClass.FloatSimdMov, OpClass.FloatSimdMul, OpClass.FloatSimdMult,
        OpClass.FloatSimdReduce, OpClass.FloatSimdShift, OpClass.FloatSimdSqrt
    ],
    opLat=2,       # change to 1,2,3,4,5,6
    issueLat=5     # change accordingly (so that opLat+issueLat=7)
)
