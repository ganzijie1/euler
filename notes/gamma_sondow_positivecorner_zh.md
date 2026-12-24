# 任意消失阶的正分子与对数消去

记 \(u=1-x,\ t=xy,\ v=1-t\)，展开
\[
 L(v)=\frac{v}{-\log(1-v)}=\sum_{j\ge0}c_jv^j,\quad c_0=1.
\]
由 \(L(v)=\int_0^1(1-v)^s\,ds\) 得 \(c_j<0\) 对 \(j\ge1\) 成立，且 \(\sum_{j\ge1}|c_j|=1\)。对 \(h\ge1\) 定义
\[
 F_h=v^h+\sum_{k=1}^h c_{h-k}u^k v^{h-k}.
\]
则 \(0<F_h\le2v^h\) 于 \(0\le x,y\le1,\ xy<1\)。这是因为 \(0\le u\le v\)，且有限个负系数的绝对值和小于一。

## 纤维恒等式

记 \(L_i(v)=\sum_{j=0}^i c_jv^j\)，令
\[
 U=-u+\sum_{k=1}^h\frac{u^k}{k} L_{h-k}(v).
\]
在 \(x=1\) 有 \(u=0\)，在 \(x=t\) 有 \(u=v\)，由 \((-\log(1-v))L(v)=v\)，两处 \(U\) 都为零。固定 \(t\) 时 \(x\,d/dx=-(1-u)\partial_u\)，直接求导得到
\[
 F_h=L_{h-1}(v)+v^h-x+x\frac{dU}{dx}.
\]
于是
\[
 \int_t^1 F_h(x,t/x)\frac{dx}{x}
 =(-\log t)(L_{h-1}(v)+v^h)-(1-t).
\]
这使任意乘子 \(R(t)=\sum r_j t^{j-1}\) 的对数项恰为 \(\sum r_j\log j\)，质量为 \(R(1)\)。

## 整系数和小的正积分

令 \(B_h=\prod_{p\le h}p^{\lfloor(h-1)/(p-1)\rfloor}\)。由形式求逆递推，\(B_hc_i\) 对 \(i<h\) 均为整数，因为 \(v_p(k+1)\le k/(p-1)\)。并且 \(\log B_h\le h\log h+O(h)\)，由素数倒数加权和即得。

对 \(m=2^a\) 取
\[
 R(t)=(a+1)t^{m-1}-a t^{2m-1}.
\]
它为正于 \(0<t<1\)，质量一，且 \((a+1)\log m-a\log(2m)=0\)。故 \(G=B_h F_h R\) 为整系数，次数各至多 \(2m+h-1\)。以 \(A\) 表示展开后的有理调和项，有
\[
 0<I(G)=B_h\gamma-A
 \le2B_h(a+1)\int_0^1 t^{m-1}(1-t)^{h-1}\,dt
 \le 2B_h(a+1)(h-1)!/m^h.
\]
取 \(h=\lfloor\epsilon\sqrt m\rfloor\)，固定 \(\epsilon>0\) 充分小，得到 \(0<I(G)\le e^{-c\sqrt m}\)。这是正的绝对积分估计，仍未控制 \(A\) 的最简分母。若 \(\gamma\) 有理，需要 \(\operatorname{den}(A)\gg_\gamma e^{c\sqrt m}\)，不与当前上界矛盾。
