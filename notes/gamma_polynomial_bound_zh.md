# 欧拉常数的有限多项式排除证书

设 \(P(X)=\sum_{j=0}^d a_j X^j\) 为非零整系数多项式，\(\max|a_j|\le H=10^L\)。对下表每一行均有
\[
 |P(\gamma)|> H\,2^{-m}.
\]

| 次数上限 \(d\) | \(L\) | \(m\) | 整数检验的余量位数 |
|---:|---:|---:|---:|
| 2 | 100000 | 996639 | 17 |
| 3 | 50000 | 664468 | 18 |
| 8 | 5000 | 149670 | 17 |
| 16 | 1000 | 56814 | 16 |

这些是有限的非消失结论。它们没有给出无界高度的证明。一阶已有更强的[分母检验](gamma_five_million_bound_zh.md)。

## 证明

令 \(M=2^m,\ b_j=\lfloor M\gamma^j\rfloor\)。考虑整数格
\[
 \mathcal L=\{(v_1,\ldots,v_d,w)\in\mathbb Z^{d+1}:
               w\equiv\sum_{j=1}^d v_j b_j\bmod M\}.
\]
最后一坐标可单独取 1，故定义它的同余映射满射至 \(\mathbb Z/M\)，格的指数为 \(M\)。[验证程序](verify_gamma_polynomial_bound.py)用逐段增加精度的格规约寻找矩阵 \(B\)，并用精确整数检查每一行属于此格且 \(|\det B|=M\)，所以行是全格的一组基。再求整数矩阵 \(D\) 并检查 \(BD=MI\)。最后检查
\[
 H\max_j\left(\sum_{i=1}^d |D_{ij}|+(d+1)|D_{d+1,j}|\right)<M .
\]
若 \(|P(\gamma)|\le H/M\)，格中向量
\(v=(a_1,\dots,a_d,Ma_0+\sum a_jb_j)\)
的前 \(d\) 个坐标绝对值至多 \(H\)，末坐标绝对值至多 \((d+1)H\)。故 \(vD/M\) 是绝对值各小于 1 的整数向量，只能为零，推出全部 \(a_j=0\)，矛盾。检验只依赖最终整数矩阵的性质，对规约算法找到的基是否最短没有要求。

## 实数取整

第一次以 Arb 球区间计算各 \(b_j\)。第二次还用[整数 Bessel 计算](verify_gamma_million_bessel.py)以 \(m+128\) 位得到相邻二进有理数夹住 \(\gamma\)。两个端点逐一作正整数次幂、乘 \(M\) 并取整，验证都与 Arb 结果一致。两条取整途径共用后续的格和整数验证。原始命令在工作区根目录执行。

~~~text
python notes/verify_gamma_polynomial_bound.py 2 100000 bessel
python notes/verify_gamma_polynomial_bound.py 3 50000 bessel
python notes/verify_gamma_polynomial_bound.py 8 5000 bessel
python notes/verify_gamma_polynomial_bound.py 16 1000 bessel
~~~

余量位数为 \(m\) 减去检验左侧整数的二进位数。不同规约版本可能返回不同基。
