# 局部测度的同时指定

固定整数 B 和 T。对每个素数 q，独立选择 \(\mathbb Z_q\) 上任意取值于 \(\mathbb Z_q\) 的有界测度 \(\nu_q\)，要求总质量为 B。对所有充分大的 N，存在整数 \(w_{N,j},\ 1\le j\le N\) 满足
\[
 \sum w_{N,j}=B,\quad \sum w_{N,j}\log j=0,\quad \sum w_{N,j}H_j=T,
 \quad \|P_N\|\ll |T-B\gamma|+(1+|B|)\log N/N ,
\]
其中 \(P_N=\sum w_{N,j}x^j\)。同时在每个 q 处都有
\[
 \nu_{N,q}=\sum_j w_{N,j}\delta_j\longrightarrow \nu_q
\]
对所有连续函数积分意义下成立。这里的有界测度也可以直接理解为各模 \(q^u\) 剩余类上一致相容的整数赋值。

## 同时选取一个小次数多项式

取 \(L=\lfloor(\log N)/10\rfloor,\ D=\operatorname{lcm}(1,\ldots,L)=N^{1/10+o(1)}\)。对每个 \(q\le L\)，令 \(q^{h_q}\) 为不超过 L 的最大 q 幂。用指标 \(1,\ldots,L\) 的权重表示 \(\nu_q\) 在各模 \(q^{h_q}\) 剩余类的总和，精度取模 \(q^{h_q}\)。具体地，使用前 \(q^{h_q}\) 个指标，每类恰一个，其余指标取零。按指标作中国剩余合并，取得小于 D 的非负系数，再对最后一项加 D 的倍数，使总和精确为 B。记
\[
 A(x)=\sum_{i=1}^L a_i x^i,\qquad
 \sum |a_i|\le2LD+|B|.
\]

## 保持 A 的端点展开

在[指定临界系数的构造](gamma_cm_harmonicprofile_zh.md)中，换用 A 作为目标，仍取 \(s=\lfloor1.01\sqrt M\rfloor\)。所需每个大素数 \(q>\sqrt M\) 都满足 \(L<q\)，所以目标模 q 在 \(x^q=1\) 下的常数项为零。整数特解和统一取整步骤完全适用。

在[实解公式](gamma_cm_harmonicuniform_zh.md)的 H 中增加
\[
 -\sum_{i\ge1}\big(A(x^{1/2^i})-B\big).
\]
经 \(1-F_2\) 后得到 \(A(x)-B\)。在半径 \(R=O(1/N)\) 的原圆盘上，上述新增项绝对值为 \(O(RL(2LD+|B|))=o(1)\)。故仍有文首范数估计，且 \((1-x)^{s+1}\mid P_N-A\) 在整数多项式环中成立。

## 从导数恢复剩余类

模 \(x^{q^{h_q}}-1\) 有 \((1-x)^{q^{h_q}}\equiv0\bmod q\)，直接取 \(h_q\) 次幂。因 \(h_q q^{h_q}<s+1\)，得到
\[
 P_N\equiv A \pmod{q^{h_q},\, x^{q^{h_q}}-1}.
\]
因此相应各剩余类的权重总和满足所有已指定条件。对固定 q，\(h_q\to\infty\)。连续函数可被局部常值函数一致逼近，且测度均有界，由此得到同时收敛。

## 对关系传递的限制

取 \(B=T=0\)，所有实积分都是零，绝对值积分趋于零，各 q 处的极限仍可独立地取为任意零质量测度。例如 \(\delta_1-\delta_0\) 使局部函数 \(j\mapsto H_{qj}-H_j/q\) 的积分为 \(H_{q-1}\ne0\)。此函数在 \(\mathbb Z_q\) 上连续，由[差分公式](gamma_cm_harmonicfirst_zh.md)的 Newton 系数趋零可见。

若 \(T=B\gamma\) 有非零整数解，同一结论对任意总质量为 B 的测度成立。于是任何仅由这些局部弱极限定义、且与短代表选择无关的数值，只能在给定质量的所有测度上为常数。
