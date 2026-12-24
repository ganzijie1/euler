# 幂零留数与高阶消失

取[十二维系统](gamma_cm_dickmanbesseltensor_zh.md)，以下写 r 表示维数。只用到 \(Y\) 的坐标在 \(\mathbb C(z)\) 上线性独立，\(\theta Y=A(z)Y\)，A 为一次多项式矩阵且 \(A(0)\) 幂零。

若非零行 P 的多项式次数至多 N，令 \(K=\operatorname{ord}_0(PY)\)，定义 \(\nabla P=\theta P+PA\)。设 \(P,\nabla P,\ldots\) 的有理函数秩为 s，则
\[
 K\le sN+\binom s2 .
\]
证明如下。前 s 行独立，其张成空间在 \(\nabla\) 下稳定。外积写作 \(fH\)，其中 f 是多项式，H 的多项式坐标互素。外幂连接满足 \(\nabla H=\lambda H\)，且 \(\lambda\) 为多项式，因为各坐标互素。考察 0 处，\(H(0)\ne0\)，故 \(\lambda(0)\) 是幂零诱导矩阵的特征值，只能为零。

用列 Y 收缩 H 得 \(Z=\iota_Y H\)。因为 \(PY\ne0\) 且 s 行独立，Z 非零。由乘法法则 \(\nabla Z=\lambda Z\)，仍用相应外幂连接。若 Z 首项次数为 j，则首项系数为 \(-j\) 的幂零矩阵特征向量，故 \(j=0\)。另一方面 \(fZ\) 按外积分解后每项含有一个 \(\theta^i(PY)\)，故消失阶至少 K。于是 \(K\le\deg f\)，由各行次数上界得到结论。

若 \(K>(r-1)N+\binom{r-1}2\)，则 \(s=r\)。设 \(D=rN+\binom r2-K\)。在任意 \(x\ne0\) 处，前 \(r+D\) 行的取值张成整个行空间。事实上前 r 行的行列式在 x 的消失阶至多 D。对行列式使用 \(\theta+\operatorname{tr}A\) 等于逐行施加 \(\nabla\) 后求和。迭代至该消失阶，有至少一项行列式在 x 非零。
