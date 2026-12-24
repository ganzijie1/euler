# 用线性个整数对数逼近 γ 加 log π

设 \(d=2J+1\)，\(\eta(s)=(1-2^{1-s})\zeta(s)\)。取 \(L>d\)，定义
\[
 E_{d,L}=\frac1{\eta(-d)}\sum_{k=0}^{L-1}2^{-k-1}
 \sum_{i=1}^{k+1}(-1)^{i-1}\binom{k}{i-1}i^d\log i.
\]
则 \(L=4d\) 时
\[
 H_d-E_{d,4d}=\gamma+\log\pi+\frac{\log3}{3^{d+1}}
 +O(5^{-d}).
\]
全部对数的系数都是有理数，和为 1（包含 \(\log1\) 的系数），前 \(J\) 个负奇数次矩均为零。

## 证明

使用[无限尺度](gamma_cotangent_infinite_zh.md)中的 \(Z\)，函数方程给出
\[
 \eta(s)=-2\pi^{s-1}\sin(\pi s/2)\Gamma(1-s)Z(1-s),\qquad
 S_{J,\infty}=-\eta'(-d)/\eta(-d).
\]
令 \(E_L(s)\) 表示把定义中的 \(i^d\log i\) 换成 \(i^{-s}\) 并删去外部归一化因子的和式。对 \(\Re s>0\) 用 Mellin 积分及有限几何级数有
\[
 \eta(s)-E_L(s)=\frac{2^{-L}}{\Gamma(s)}
 \int_0^\infty\frac{e^{-t}}{1+e^{-t}}(1-e^{-t})^L t^{s-1}\,dt.
\]
右侧延拓至 \(\Re s>-L\)。在 \(s=-d\) 处取值及微分，得 \(E_L(-d)=\eta(-d)\) 以及
\[
 |E_{d,L}-S_{J,\infty}|\le
 \frac{\pi^{d+1}}{2^{L+1}Z(d+1)}
 \left(\frac1{L-d}+\frac1d\right).
\]
用到 \((1-e^{-t})^L\le\min(t^L,1)\)。当 \(L=4d\)，\(\pi/16<1/5\)，故结合无限尺度估计即得结论。矩条件来自 \(E_L(-d+2j+1)=\eta(-d+2j+1)=0\)，其中 \(0\le j<J\)。

## 用同一组对数去掉 \(\log\pi\)

令
\[
 e_{L,i}=(-1)^{i-1}\sum_{k=i-1}^{L-1}2^{-k-1}\binom{k}{i-1}.
\]
由 \(\eta'(0)=\tfrac12\log(\pi/2)\) 和同一余差公式，
\[
 \log\pi=\log2-2\sum_{i=1}^L e_{L,i}\log i+O(2^{-L}).
\]
在零点的余项积分只需在 \(t<1\) 上用 \(t^L\)，在 \(t>1\) 上保留 \(e^{-t}\) 即可。因此取 \(L=4d\)，
\[
 H_d-\log2+\sum_{i=1}^L e_{L,i}
 \left(2-\frac{i^d}{\eta(-d)}\right)\log i
 =\gamma+\frac{\log3}{3^{d+1}}+O(5^{-d}).
\]
这里 \(\eta(-d)=(2^{d+1}-1)B_{d+1}/(d+1)\)。

[八组精确矩及实数球核验](../check_gamma_cotangent_euler.py)对 \(5\le d\le61\) 的八个奇数验证了总质量和所有指定矩。实际误差与 \(\log3/3^{d+1}\) 的比值从约 \(1.08216\) 降至 \(1.000000000000026\)。
