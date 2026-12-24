# 对数矩中的零阶与奇数阶

用[伯努利偶矩](gamma_dwork_logisticgrid_zh.md)的 T，设 \(Z=1/2+iT,\ J_j=\mathbb E[Z^j\log Z]\)，主值对数。则
\[
 J_0=-\gamma,\qquad J_1=(1-\log(2\pi))/2,\qquad
 J_{2k+1}=\frac{(-1)^k(2k+1)!}{2(2\pi)^{2k}}\zeta(2k+1)\quad(k\ge1).
\]
由 Gamma 积分和 T 的特征函数，
\(\mathbb E Z^{-s}=s\zeta(s+1)\)，先在 \(\Re s>0\) 上成立，然后两边均整。求导并用 [zeta 函数反射公式](https://dlmf.nist.gov/25.4) 在非正整数展开即可。

以下使用 [Long–Le Blanc 的相对秩结果](https://hexagonmath.org/pdf/2612.01535v1) 及所列外部命题。则所有正奇数阶 \(J_j\) 在 \(\overline{\mathbb Q}(\pi)\) 上代数独立。事实上奇数 zeta 值在该域上独立，且 \(\log(2\pi)\) 在该文的 \(F_{\rm one}\) 上超越。如果对数属于这个代数闭域，其指数也在该域，秩公式会迫使 \(2\pi\) 代数。

故任意一条包含 \(J_0\) 和正奇数阶矩的非平凡关系，若清去零阶后仍然是独立变量的非零多项式，便能排除该零阶取值。具体地，若某个非零
\(P\in\overline{\mathbb Q}(\pi)[X,Y_0,\ldots,Y_k]\)
在 \(J_0,J_1,\ldots,J_{2k+1}\)（只取奇数正指标）上为零，且其作为 Y 多项式的系数在 X 上没有公共有理根，则 \(\gamma\) 无理。特别地，若 \(J_0\) 是这些奇数阶矩的非常数有理函数，则 \(\gamma\) 超越。

## 奇数阶的生成函数

当 \(|u|<1\) 时，
\[
 \mathbb E[\sin(2\pi u Z)\log Z]
 =\pi u\left[1-\log(2\pi)-\gamma
 -\frac{\psi(1+u)+\psi(1-u)}2\right].
\]
因为正奇数阶的展开给出
\(\pi u(1-\log(2\pi)+\sum_{k\ge1}\zeta(2k+1)u^{2k})\)。
在非零有理 u 上，Gauss 的 digamma 公式把两个 \(\psi\) 里的欧拉常数与显式 \(-\gamma\) 消去。因此即使正奇数阶矩全部独立，这些有理点代入仍未给出上述有限关系。
