# 由两项调和数计算下标的自然边界判据

由有理运算与取整定义整数下标
\[
 k_m=\left\lfloor 2^m\big((m+1)H_{2^m}-m H_{2^{m+1}}\big)
 -\frac{m+2}{4}\right\rfloor.
\]
从充分大的固定 \(m_0\) 开始，令
\(B(z)=\sum_{m\ge m_0} H_{k_m}z^m\)。
则两种情形为

* 若 \(\gamma\) 有理，\(B\) 亚纯延拓到整个复平面。
* 若 \(\gamma\) 无理，\(B\) 亚纯延拓到 \(|z|<2\)，且 \(|z|=2\) 是自然边界。

这两个情形的 \(B\) 都在 \(\mathbb C(z)\) 上微分超越。

## 证明

[原组合的展开](gamma_mantissa_gamma_zh.md)给出
\[
 k_m=\left\lfloor 2^m\gamma-\frac{1+3m/4}{12\cdot2^m}
 +O(m2^{-3m})\right\rfloor.
\]
因此 \(\eta_m=k_m-2^m\gamma\) 有界，\(a_m=k_{m+1}-2k_m\) 为只取有限个值的整数序列。若 \(\gamma\) 有理，则二次幂乘以 \(\gamma\) 的小数部分最终周期，趋零修正最终严格为负，故 \(\eta_m\) 最终周期。反之若 \(a_m\) 最终周期，则
\(\eta_m=-\sum_{j\ge0}2^{-1-j}a_{m+j}\)
最终周期且有理，推出 \(\gamma\) 有理。

当 \(\gamma\) 无理时，由 [Breuer–Simon 定理 5.1](https://web.ma.utexas.edu/mp_arc/c/10/10-29.pdf#page=12)，\(\sum a_m w^m\) 以单位圆为自然边界。由递推，\(\sum\eta_m w^m\) 也如此。对调和数有
\[
 H_{k_m}=m\log2+\log\gamma+\gamma+
 \frac{\eta_m+1/2}{\gamma\,2^m}+O(4^{-m}).
\]
余项在半径 4 内解析，故所述自然边界成立。若 \(\gamma\) 有理，可取到任意阶的相同展开，每个 \(2^{-jm}\) 的系数都最终周期，故在任意有界圆盘中都能减去有限个有理函数得到解析函数。

最后，\(k_m/2^m\to\gamma\)，所以下标单调递增且相邻比趋于 2。对 \((3\gamma/4)2^m<p\le(7\gamma/8)2^m\) 内每个充分大的素数，\(H_{k_m}\) 首次含有分母 \(p\)，且 \(k_m<2p\)。按[首次出现素数的论证](gamma_mantissa_joint_zh.md)，得无论哪种情形都有微分超越性。尚缺独立于取整序列非周期性的自然边界证明。
