# 由树函数反演得到欧拉常数的收敛级数

作[树函数](gamma_charlier_tree_zh.md)的反代换 \(x=t e^{-t}\)，令
\[
 Q(t)=(1-t)\sum_{j\ge1}\frac{j^j}{j!}(H_j-\log j)(t e^{-t})^j .
\]
它在零点的展开为 \(\sum_{k\ge1} q_k t^k\)，其中
\[
 q_k=\frac1{(k-1)!}\sum_{j=1}^k(-1)^{k-j}\binom kj j^{k-1}(H_j-\log j).
\]
由有限部公式得到
\[
 Q(t)=\gamma t+\log t+(1-t)J(t e^{-t})\quad(0<t<1).
\]
因此 \(Q(1)=\gamma\)。先前的两个生成函数已用[数值检验](verify_gamma_charlier_tree.py)复核。

## 系数的绝对界

直接有 \(q_1=1,\ q_2=1-2\log 2\)。对 \(k\ge3\)，置 \(B(s)=1/s-1/(e^s-1)\)。用
\(H_j-\log j-\gamma=\int_0^\infty e^{-js}B(s)ds\)，常数项在差分中消去。分部积分 \(k-1\) 次，得到
\[
 q_k=\frac{(-1)^k}{(k-1)!}\int_0^\infty(1-e^{-s})^k B^{(k-1)}(s)ds
 =\sum_{\ell\ne0}\int_0^\infty
 \left(\frac{1-e^{-s}}{s+2\pi i\ell}\right)^k ds .
\]
第二步用双曲余切的部分分式。对 \(k\ge3\) 绝对收敛，由放大分子为 1 得 \(q_k=O((2\pi)^{-k})\)，故在 1 可直接求和。
