# 给单项判据指定相容的余数

取[原始阶梯](gamma_quantum_stair_zh.md)和[单项判据](gamma_quantum_single_zh.md)中的 \(b_j\)。给定 \(\lambda>0\)，置
\[
 n_j=\lfloor 2\lambda\sqrt j/\log j\rfloor,\quad m_j=n_j!,
 \qquad T_j=\sum_{l<2j}(-1)^l l!.
\]
以下只考虑充分大的 j。给每个正整数 q 指定一个模 q 的余数 \(\sigma_q\)，要求 \(q\mid q'\) 时两余数模 q 一致。记
\[
 S(\sigma)=\{t\in\mathbb R:
  \operatorname{dist}(t b_j,\sigma_{m_j}b_j+m_j\mathbb Z)
                 =o(m_jj^{-6})\}.
\]
令 \(\mathcal T_q=\sum_{l<q}(-1)^ll!\bmod q\)，这定义一组相容余数。

若不存在有理数 a、v 使 \(\sigma=v-a\mathcal T\)，则 \(S(\sigma)\) 为空。此等式指清公分母之后对所有 q 成立。若存在，这对有理数唯一，并且
\[
 S(\sigma)=
 \begin{cases}
 \{v-ag\},&0<\lambda\le\sqrt2,\ a\gamma\in\mathbb Q,\\
 \varnothing,&0<\lambda\le\sqrt2,\ a\gamma\notin\mathbb Q,\\
 v-aef+e\mathbb Q,&\lambda>\sqrt2.
 \end{cases}
\]
这里 \(g=eE_1(1),\ f=\operatorname{Ein}(1)=\gamma+g/e\)。特别地，取 \(\sigma=\mathcal T\)，在第一段只可能有 g，在第二段即较大模数的范围内恰有 \(ef+e\mathbb Q\)。要证明欧拉常数无理，只需排除较小模数范围内这一组指定余数的解。

## 最近代表的递推

令 \(z_j\) 为相应余数类内距离 \(t b_j\) 最近的整数。把连续七项代入[七项关系](gamma_quantum_seven_zh.md)，所得整数为 \(m_j\) 的倍数，因为七个指定余数模 \(m_j\) 相同，而七个 \(b_j\) 满足精确关系。模数不变的窗口内误差为 \(o(m_j)\)，故最近代表在各常值段上均来自同一个有理行。各段长度趋于无穷。

在模数跳变后，连续三次选取以当前项为末项的七项窗口。[额外的整数核验](verify_gamma_quantum_longscalar.py)对七种情况均给出一组前四项次数不超过 6、末三项次数不超过 5、末项系数非零的多项式关系。末项系数沿实际阶梯最终非零，理由同七项证明。新模数至多为原来的 \(O(\sqrt j)\) 倍，只有末三项会使用它。因此误差仍为旧模数的 \(o(1)\) 倍。三次递推把旧有理行延伸到下一段前三项，三项唯一确定有理行，故相邻两段的行相同。

由七项关系得 \(z_j=aA_{j,3}+v b_j+cD_{j,3}\)，其中 a、v、c 为固定有理数。清公分母 L。对任意固定 q，取足够大的 q 的倍数 j，因 \(q\mid m_j\)，\(b_j\equiv1\bmod j\)，且 \(A_{j,3}+T_j b_j,D_{j,3}\) 最终均被 q 整除，有
\[
 L\sigma_q=Lv-La\mathcal T_q\bmod q .
\]
若两个不同的有理数对满足这些式子，将有整数 U、V 不全为零且 \(U\mathcal T_q=V\bmod q\) 对所有 q 成立。取 \(q=l!\)，则 \(U\sum_{i<l}(-1)^ii!-V\) 被 \(l!\) 整除，绝对值为 \(O((l-1)!)\)，最终为零。相邻相减得 \(U=V=0\)，矛盾。

## 实数端的分界

由连续三项恢复原始行只损失多项式因子，故
\[
 \|(a,v-t,c)H_j\|\ll j^{O(1)}m_j.
\]
由[三种尺度](gamma_quantum_witness_zh.md)，这首先迫使
\(c-a\gamma+(v-t-ag)/e=0\)，即 \(t=v-aef+ec\)。
又
\[
 \log m_j=\lambda\sqrt j-2\lambda\sqrt j
 \frac{\log\log j}{\log j}+O_\lambda(\sqrt j/\log j).
\]
当 \(\lambda\le\sqrt2\)，中间尺度至少为
\(\exp(\sqrt{2j}-O(\log j))\)，仍比 \(m_j\) 乘任意固定多项式大。因此 \(v-t-ag=0\)，继而 \(c=a\gamma\)。当 \(\lambda>\sqrt2\)，中间尺度比 \(m_j\) 乘任意固定负幂小。

反向取上述 a、v、c。由 \(n_j<j/2\)，固定 L 满足 \(Lm_j\mid j!/\operatorname{lcm}(1,\ldots,j)\) 对充分大 j 成立。逐素数幂比较 \(\lfloor j/p^k\rfloor-\lfloor n_j/p^k\rfloor\) 即可见每层至少 1，固定素数还留有趋于无穷的余量。故 \(A_{j,3}+T_j b_j,D_{j,3}\) 均被 \(Lm_j\) 整除。再用相容条件在模 \(Lm_j\) 处的等式和 \(T_j\equiv\mathcal T_{Lm_j}\pmod{Lm_j}\)，得 \(z_j-\sigma_{m_j} b_j\in m_j\mathbb Z\)。实数端估计保证所需的误差。
