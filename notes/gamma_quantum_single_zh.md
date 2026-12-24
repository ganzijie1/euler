# 每阶只看一个整数的判据

取[原始阶梯](gamma_quantum_stair_zh.md)或[临界阶梯](gamma_quantum_endpoint_zh.md)。记 \(H_{j,h}\) 为该阶伴随矩阵，令
\[
 b_j=(H_{j,h(j)})_{23}.
\]
则有
\[
 \{t:\|tb_j\|_{\mathbb Z}=o(j^{-8})\}
 =\{v-ag:a,v\in\mathbb Q,\ a\gamma\in\mathbb Q,\
 v-aT_j\in\mathbb Z\text{ 最终成立}\}.
\]
特别地，欧拉常数无理当且仅当左边只有整数。若欧拉常数有理，左边包含 \(0<g=eE_1(1)<1\)。

## 三阶恢复与四阶关系

设 \(X_{j,h}=H_{j,h}e_3\)，把同一 j 的三列
\(X_{j,h},X_{j,h-1},X_{j,h-2}\) 合成矩阵 \(G_{j,h}\)。由[同阶转移](gamma_quantum_lineardigits_zh.md)，
\[
 G_{j,h}=H_{j,h}W,\quad
 W=\begin{pmatrix}0&0&1\\0&-1&-h-j\\1&-1&-2h\end{pmatrix},
 \quad\det W=1.
\]
写 \(s=h+j\)，则 \(G_{j,h-1}=G_{j,h}C,\ G_{j+1,h}=G_{j,h}V\)，其中
\[
 C=\begin{pmatrix}0&0&h^2\\1&0&1-s^2-2h\\0&1&2s\end{pmatrix},
 \quad V=\begin{pmatrix}
 (s+1)^2&h^2&h^2\\
 -2s-1&1-2h&2-2hj-4h-j^2\\
 1&1&2j+3
 \end{pmatrix}.
\]
令 \(T_0=V,\ T_1=VC(j+1,h+1)^{-1}\)，此处下标 0、1 表示两种转移。连续三步的转移记为 A、B、D，参数每步更新。[符号核验](verify_gamma_quantum_single.py)对八种情况给出
\[
 U=[e_1,Ae_1,ABe_1],\qquad \det U>0.
\]
具体地，行列式的分子分母展开后非零系数均为正。对四列 \([U,ABDe_1]\) 取带符号的三阶子式，清分母并约去多项式公因子。按 000 到 111 的顺序，系数最高次数依次为 \(5,7,6,8,5,7,6,8\)。因而有整数关系，系数为 \(O(j^8)\)，首尾系数非零。

若 \(tb_j\) 与最近整数 \(z_j\) 相差 \(o(j^{-8})\)，这些整数最终满足相同的关系。用连续三项确定有理行 \(r=(a,v,c)\)，再递推得到 \(z_j=rX_{j,h(j)}\)。由连续三项恢复整行误差时，右乘 \(U^{-1}W^{-1}\) 只损失多项式因子。事实上 A、B 的第一、二、三行分别是 \(O(j^2),O(j),O(1)\)，故 U 余子式至多 \(O(j^5)\)，四种行列式均有正的常数下界。又 \(W^{-1}=O(j)\)。所以
\[
 (r-te_2^\top)H_{j,h(j)}=o(j^{-2}).
\]
[三种增长尺度](gamma_quantum_witness_zh.md)给出 \(v-t=ag,\ c=a\gamma\)。

## 消去固定分母

这里有统一同余 \(b_j\equiv1\pmod j\)。令 \(Q=j!q,\ R=j!(t_{\rm poly}-C_jq)\)，其中 \(t_{\rm poly}\) 是[原始第三列多项式](gamma_quantum_exactbasis_zh.md)。由二阶子式，
\[
 b_j=(Q^2+R\theta Q-Q\theta R)(1).
\]
最高项系数分别为 1、0。对 \(1\le d\le j\)，
\[
 Q_{j-d}=\binom jd^2 (h+1)\cdots(h+d)
 =\binom jd\,j(j-1)\cdots(j-d+1)\binom{h+d}d.
\]
故 \(Q\equiv x^j\pmod j\)。另有
\[
 R_{j-d}=Q_{j-d}
 (2\mathcal H_{j-d}-2\mathcal H_j+\mathcal H_{h+d}-\mathcal H_h-2\mathcal H_d).
\]
右边每个调和数差乘 \(Q_{j-d}\) 后仍含一个 \(\binom jd\) 整因子。第一组用下降乘积消分母，第二组用上升乘积，末项用 \(d!\)。因此 \(j\mid d R_{j-d}\)，从而 \(\theta R\equiv0\pmod j\)，得证。

由原始整数格，最终 \((v-aT_j)b_j\) 为整数。取 a、v 的公分母 m。充分大的 j 上 \(T_j\bmod m\) 恒定，取其中 m 的倍数 j，便有 \(b_j\equiv1\pmod m\)，故 \(v-aT_j\) 最终为整数。反向包含由原来的整行分类立即得到。

这个判据把待排除的现象压缩到一个标量序列。证明左边不存在非整数参数仍是缺口。
