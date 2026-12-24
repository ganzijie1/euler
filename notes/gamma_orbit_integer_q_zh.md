# 等比节点的无理极限

对每个整数 \(q\ge2\)，置 \(D_h=\prod_{i=1}^h(q^i-1)\)。对每个非零有理数 \(z\)，有
\[
 S_q(z)=\sum_{h\ge1}\frac{(h-1)!z^h}{D_h}\notin\mathbb Q.
\]
以下是一个直接证明，未作首创性判断。

## 与平移导数的关系

在[投影公式](gamma_orbit_integer_projection_zh.md)中取 \(n=q^k\)，节点 \(y_i=q^{k-i}\) 对 \(1\le i\le k\)，其余为零。固定 \(h\) 时 \(e_h(y)/n^h\to 1/D_h\)，因为在所有严格递增正整数 \(i_1<\cdots<i_h\) 上求和 \(q^{-\sum i_j}\)，将相邻差写成独立的正整数即可。且 \(h\le k\) 时 \(n^h/(n(n-1)\cdots(n-h+1))\le \exp(O(k^2/n))\)。因此 \(R_n\to S_q(1)\)。

## 分母

写 \(z=a/b\)，其中 \(b>0\)。假设 \(S_q(z)=A/B\)。对 \(m\ge1\)，令
\[
 T_m=\frac{D_m}{m!z^m}\left(S_q(z)-\sum_{h=1}^m\frac{(h-1)!z^h}{D_h}\right).
\]
令 \(C_m=\prod_{p\mid q}p^{v_p(m!)}\)，则
\[
 B |a|^m C_m L_m T_m\in\mathbb Z,\qquad
 L_m=\operatorname{lcm}(1,\ldots,m).
\]
确实对 \(p\nmid q\)，每个 \(p^v\) 对应的 \(\varphi(p^v)\) 倍数下标 \(i\) 满足 \(p^v\mid q^i-1\)。在 \(h<i\le m\) 上其数目至少为 \(\lfloor(m-h)/p^v\rfloor\)。而 \(h\le i\le m\) 上 \(p^v\) 的倍数至多多一个。逐层求和，缺口至多 \(\lfloor\log_p m\rfloor\)。常数项 \(D_m/m!\) 同理。故连续固定长度的一段 \(T_m,\ldots,T_{m+d}\) 的公分母至多 \(\exp(Cm+O_d(1))\)，\(C\) 可独立于固定长度选择。

## 消去若干指数项

由尾和直接展开，对固定 \(J\) 有
\[
 T_m=\sum_{\ell=1}^{J}P_\ell(m)q^{-\ell m}
 +O_J(m^J q^{-(J+1)m}),
\]
其中 \(P_\ell\) 是次数恰为 \(\ell-1\) 的多项式，首项系数为 \(z^\ell q^{-\ell(\ell+1)/2}\)。事实上尾和第 \(r\) 项为
\[
 z^r(m+1)\cdots(m+r-1) q^{-rm-r(r+1)/2}
 \prod_{i=1}^r(1-q^{-m-i})^{-1}.
\]
前 \(J\) 项按 \(q^{-m}\) 展开即可，更后各项由相邻比 \(|z|(m+r)/(q^{m+r+1}-1)\) 控制。

令 \(E T_m=T_{m+1}\)，取整数算子
\[
 U_m=\prod_{\ell=1}^{J-1}(q^\ell E-1)^\ell T_m .
\]
前 \(J-1\) 个指数项全部消失，第 \(J\) 项的首系数乘以非零数 \(\prod_{\ell<J}(q^{\ell-J}-1)^\ell\)。所以
\[
 0<|U_m|\asymp_J m^{J-1}q^{-Jm}.
\]
固定 \(J>C/\log q\)，则乘以上述公分母后得到绝对值趋零的非零整数，矛盾。

这里证明的对象是等比节点的极限。尚无 \(S_q(z)=\gamma\) 或足以把无理性转给 \(\gamma\) 的等式。

[检查程序](verify_gamma_orbit_integer_q.py)对 15 组参数分别核验 80 个截断分母和 8 档差分非零性。[带调和数的推广](gamma_orbit_integer_q_log_zh.md)给出了含 \(\gamma\) 的对数积分。
