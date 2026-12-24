# 欧拉常数的素数幂进位判据

以下推导只用经典分析和整数运算。这里还没有证明所需的无穷性。

## 取整前只保留二次幂分母

设整数 \(d\ge 8\)，取
\[
 L_d=\operatorname{lcm}(1,\ldots,d),\quad
 n=2^h\le d<2^{h+1},\quad c=2^{\lceil\log_2 d\rceil},\quad
 t=c/2,\quad s=\lfloor d/4\rfloor.
\]
定义整数矩 \(M_r(u)=\sum_{j\ge1}2^{-j}(u+j)^r\)。把首项分出并平移，得到有限递推
\[
 M_0(u)=1,\qquad M_r(u)=(u+1)^r+\sum_{i<r}\binom ri M_i(u).
\]
等价地 \(M_r(u)=\sum_{i=0}^r\binom ri u^{r-i}M_i(0)\)。令
\[
 T_d=\sum_{j=1}^d\frac{1}{j2^j}
 +2^{-d}\sum_{r=0}^{t-1}\frac{(-1)^rM_r(d-c)}{c^{r+1}},
 \qquad
 Y_d=L_d\left(H_n-\frac1{2n}
 +\sum_{j=1}^s\frac{B_{2j}}{2j n^{2j}}-hT_d\right).
\]
则 \(2^{b_d}Y_d\) 为整数，其中 \(b_d=d+t\log_2 c\)。并且
\[
 |Y_d-L_d\gamma|\le\exp\bigl(-(\kappa-1+o(1))d\bigr),
 \qquad \kappa=\log 2+\tfrac12\log(2e\log 2)>1.35 .
\]

对分母，只需处理 Bernoulli 项。由 von Staudt–Clausen 定理，若奇素数 \(q\) 出现在 \(B_m\) 的分母中，则仅出现一次且 \(q-1\mid m\)。此时
\(q^{v_q(m)+1}\le mq/(q-1)\le 3d/4\)，所以 \(B_m/m\) 的奇分母均被 \(L_d\) 吸收。二次幂部分用 \(2^{v_2(m)+1}\le 2m\le d\) 即可。剩下的 \(n^m\) 至多为 \(2^{hd/2}\)，满足所给界。

## 误差

在 \(\log 2=\sum_{k\ge1}1/(k2^k)\) 的尾部对 \(1/(d+j)\) 在 \(c\) 展开有限几何级数。由于 \(t\) 为偶数，
\[
 0<\log 2-T_d
 =\sum_{k>d}\frac{2^{-k}}k\left(\frac{k-c}{c}\right)^t.
\]
小于 \(c\) 的部分至多 \(2^{-d}(1-d/c)^t\le 2^{-2d}\)，因为 \(1-x\le 2^{-2x}\) 在 \([1/2,1]\) 成立。大于 \(c\) 的部分至多
\[
 2^{-c}c^{-t-1}M_t(0)
 \le 2^{1-c}c^{-t-1}t!(\log 2)^{-t-1}.
\]
最后一步把每项与区间 \([j,j+1]\) 上 \(2^{1-x}x^t\) 的积分比较。由 Stirling 公式得到 \(e^{-\kappa c+O(\log c)}\)。

由调和数的 Euler–Maclaurin 交错余项界，令 \(m=2s+2\)，另一项误差至多
\[
 \frac{|B_m|}{mn^m}
 =\frac{2(m-1)!\zeta(m)}{(2\pi n)^m}
 \le \exp\left(-\tfrac d2\log(2\pi e)+O(\log d)\right).
\]
这里用了 \(n>d/2\)。最后用素数定理 \(\log L_d=d+o(d)\)。

## 一次整除检验

仅在 \(d=p^k\) 处取 \(J_d=\lfloor Y_d+1/2\rfloor\)。则
\[
 \gamma\notin\mathbb Q\quad\Longleftrightarrow\quad
 p\nmid J_{p^k}\quad\text{对无穷多个素数幂成立}.
\]
若有理，最终 \(L_{d}/p=L_{d-1}\) 含其分母，故 \(J_d=L_d\gamma\) 被 \(p\) 整除。反之，若最终都整除，记前一个素数幂为 \(a\)，则 \(L_d=pL_a\)。整数 \(J_d/p\) 与 \(Y_a\) 的距离至多
\[
 (1/2+|Y_d-L_d\gamma|)/p+|Y_a-L_a\gamma|<1/2.
\]
故 \(J_d/p=J_a\)，从而 \(J_d/L_d\) 最终恒定，取极限证毕。这里无需假定 \(\gamma\) 不会极接近取整分界点。

## 奇素数处的余数，以及取整时的损失

写 \(A_d=2^{b_d}Y_d,\ R_d=A_d-2^{b_d}J_d\)。对奇素数幂 \(d=p^k\)，有
\[
 A_d\equiv -h\,2^{b_d-d}L_d/d\pmod p,\qquad
 p\mid J_d\ \Longleftrightarrow\
 R_d\equiv -h\,2^{b_d-d}L_d/d\pmod p .
\]
因为 \(n<d\)，且 Bernoulli 项的奇分母中每个素数幂均小于 \(d\)，所以只有 \(T_d\) 的第 \(d\) 项能贡献余数。特别地在素数 \(d=p\) 处，\(A_d\) 必不被 \(p\) 整除。这个断言不能传给 \(J_d\)。

还可以在不改变误差指数时主动抹掉这个余数。固定 \(c,t\)，把 \(T_d\) 的截断点从 \(d\) 换成 \(d-1\)，相应把矩的参数换成 \(d-1-c\)，记为 \(T^-\)。按几何余项，
\[
 T_d-T^-=\frac{2^{-d}}d\left(\frac{d-c}c\right)^t .
\]
右端至多 \(2^{-2d}/d\)。相应的 \(A^-\) 模 \(p\) 为零。更一般地取整系数仿射组合 \(T^-+u(T_d-T^-)\)，\(0\le u<p\)。当 \(p\nmid h\) 时，分子遍历模 \(p\) 的所有剩余类，而实数 \(Y_d\) 仅改变 \(O(hL_d 2^{-2d})\)。若假设 \(\gamma\) 有理，这些取整结果最终完全相同。

[核验脚本](check_gamma_binary_jump.py)用精确有理数生成分子并独立用区间计算核对取整。对 \(8\le d\le256\) 的 65 个素数幂，整除仅出现在 \(9,25,27,37,49,243\)。这里的 37 直接展示取整造成的损失。

