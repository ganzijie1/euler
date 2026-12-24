# 正积分的最小值达到绝对积分下界的数量级

记 \(D_N=\operatorname{lcm}(1,\ldots,N)\)。对每个充分大的 \(N\)，存在整系数多项式 \(F(x,y)\)，两变量次数各至多 \(N\)，开单位正方形内严格为正，所有素数对数系数为零，且
\[
 0<I(F)=B_h\gamma-R\le
 \exp\left(-c\,\frac{N\log\log N}{\log N}\right),\qquad D_NR\in\mathbb Z,
 \quad h=\lfloor\epsilon N/\log N\rfloor.
\]
与[绝对积分障碍](gamma_sondow_absolute_zh.md)合并，得到非零质量、消去全部对数的整系数分子所能达到的最小绝对积分的负对数为
\(\Theta(N\log\log N/\log N)\)。这里允许分子系数有正有负。证明只需要两个不同的消失阶。

## 两个阶数间的精确恒等式

采用[正端点分子](gamma_sondow_positivecorner_zh.md)的 \(u=1-x,\ t=xy,\ v=1-t,\ L_i,\ F_i,\ B_i\)。记
\[
 P_i(v)=L_{i-1}(v)+v^i,\quad
 U_i(u,v)=-u+\sum_{a=1}^i\frac{u^a}{a}L_{i-a}(v),\qquad
 \mathcal D=-(1-u)\partial_u
\]
其中导数固定 \(v\)。由 \(F_i=P_i-x+\mathcal D U_i\)，对 \(k>h\) 得
\[
 B_h F_k=B_h F_h+T(v)+\mathcal D Z(u,v),\qquad
 T=B_h(P_k-P_h),\quad Z=B_h(U_k-U_h).
\]
这里 \(B_h=\prod_{p\le h}p^{\lfloor(h-1)/(p-1)\rfloor}\)，故 \(B_h F_h\) 已为整系数。\(T\) 只有 \(h\) 至 \(k\) 次项。\(Z\) 只有 \(h+1\) 至 \(k\) 次齐次部分，每部分在 \(u=0,v\) 两端为零。因此可写成
\[
 Z=\sum_{n=h+1}^k\sum_{a=2}^n z_{na}(u^av^{n-a}-uv^{n-1}).
\]
两个单项式之差恰好保留了边界条件。

## 舍入只损失多项式因子

将 \(T\) 的各次系数和上式的 \(z_{na}\) 各自取最近整数，得到 \(T_*,Z_*\)。因 \(0\le u\le v\le1\)，每个括号经 \(\mathcal D\) 作用后绝对值至多 \((a+1)v^{n-1}\)。令 \(E=4k^3\)，则
\[
 |T_*-T+\mathcal D(Z_*-Z)|\le E v^h.
\]
取整数多项式
\[
 G=B_h F_h+T_*+\mathcal D Z_*+E v^h .
\]
它的两变量次数各至多 \(k\)，且
\[
 0<B_hF_k\le G\le 2B_hv^k+2E v^h\quad(t<1).
\]
沿固定 \(t\) 的纤维，\(\mathcal D=x\,d/dx\)，所以 \(\int_t^1\mathcal D Z_*\,dx/x=0\)。纯对角修正 \(T_*+Ev^h\) 在 \(t=1\) 消失。故乘以任意只含 \(t\) 的多项式后，修正都不改变质量和对数系数。

## 参数与误差

取 \(m=2^b\in[N/8,N/4]\)，\(k=\lfloor N/16\rfloor\)，
\[
 F(x,y)=G(x,y)((b+1)t^{m-1}-bt^{2m-1}).
\]
乘子在开区间内为正，在一处取值一。全部对数项为
\(B_h((b+1)\log m-b\log(2m))=0\)。由调和数展开 \(D_NR\) 为整数。直接积分得到
\[
 I(F)\le 2(b+1)\left[B_h\frac{(k-1)!}{m^k}
                    +E\frac{(h-1)!}{m^h}\right].
\]
首项中 \(k/m\le 1/2\)，且 \(\log B_h\le h\log h+O(h)\le(\epsilon+o(1))N\)。取 \(0<\epsilon<(\log 2)/16\)，首项指数小。第二项的对数至多
\(-(\epsilon+o(1))N\log\log N/\log N\)，得证。

## 无理性问题

这个构造有一个确定的障碍。设 \(G\) 的对角多项式为 \(\sum_{j=0}^k g_j t^j\)，则
\[
 R=\sum_{j=0}^k g_j((b+1)H_{m-1+j}-bH_{2m-1+j}).
\]
对于 \(m+k\le p<2m\) 的任意素数，第一段没有分母为 \(p\) 的倍数的项，第二段只有 \(1/p\)。故
\[
 pR\equiv -b\sum g_j=-bB_h\ne0\pmod p .
\]
由素数定理，\(\log\operatorname{den}(R)\ge m-k+o(N)\gg N\)。这个结论对所有保持质量和次数上界的内部舍入都成立。结合绝对积分下界，清分母后的正积分必趋向无穷大。

[验证程序](verify_gamma_sondow_optimalorder.py)用有理数逐项检查两个阶数的恒等式、舍入界、纤维多项式和分母整除，用区间运算检查积分大小。七组参数均通过。取 \(h=20,k=48,m=256\)，积分约 \(1.60650\cdot10^{-25}\)，最简分母有 766 个二进制位，其中上述区间的素数乘积已有 303 位。
