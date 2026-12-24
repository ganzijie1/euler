# 分别指定素数幂次根时的最小乘数与正性

取偶数 \(Q,K\ge2\)，对每个 \(p\mid Q\) 取 \(q=p^{v_p(Q)}\)。记
\[
 [q]_X=1+X+\cdots+X^{q-1},\quad
 \Delta=\prod_q[q]_X,\quad d=1+\sum_q(q-1),\quad
 R=((X-1)\Delta)^K,\quad M=Kd.
\]
取奇素数 \(m>20M,\ N=2m^2\)。存在整数多项式 \(E=XC=\sum c_a X^a\)，满足
\[
 \Delta^K\mid E,\qquad E\equiv L\bmod (X-1)^K,\qquad
 L=Q^K\prod_{p\mid Q}p^{v_p((K-1)!)},
\]
\[
 \sum c_a\log a=0,\quad C(-s)>0\quad(0<s\ne1),\qquad
 |a-m^2|\le12mM\quad(c_a\ne0),\quad
 \log\|E\|_1=O(M\log(2m/M)).
\]
按[逐个模数的整除下界](gamma_cm_gregorytensormin_zh.md)，L 已是前两个条件允许的最小正整数。这里的次数参数由各素数幂的和控制。例如 \(Q=2\cdot3\cdot5\cdot7\cdot11=2310\) 时 \(d=24\)。

## 初值的整性

取 \(G(Y)=Y^m\Delta(Y)^K\)，令
\[
 E_*(X)=\left.G(Y)[L/G(Y)]_{<K,Y-1}\right|_{Y=X^m}.
\]
若 \(p\nmid Q\)，截断在 p 处整。若 \(p\mid Q\)，只须检查 \(L/[q]_Y^K\)。用[剩余类插值](gamma_cm_gregorytensormin_zh.md)在节点 \(qK+r+qj\) 上逐类插值到 0，每类给质量 \(L/q\)，其余低阶矩全为零。插值权重乘质量后为整数，此步对奇 q 也适用。所得整数多项式 H 是 \([q]_Y^K\) 的倍数，且 \(H\equiv L\bmod(Y-1)^K\)。故所求截断与整多项式 \(H/[q]_Y^K\) 的截断相等。

因 m 与 Q 互素，代入后仍保留所有零点。初值下标为 \(m(m+i),\ 0\le i<M\)。由 \(\log Q\le d\) 和 \(v_p((K-1)!)\le K/(p-1)\) 有 \(\log L=O(M)\)。在 \(Y=1+z\) 且 \(|z|=1/(8d)\) 时，各 \([q]_Y/q\) 距 1 至多 \(2q|z|\)，故其逆乘积的 K 次方模长至多 \(\exp(O(K))\)。为处理 \(Y^{-m}\)，改用半径 \(\min(1/(8d),K/(8m))=K/(8m)\)，于是 Cauchy 估计给初值对数高度 \(O(M+K\log(2m/K))\)，在所述界内。

## 对数修正

照[相邻比值分解](gamma_cm_gregoryparallel_zh.md)，初值对数和可写成 \(\log((j+1)/j),\ m/2\le j<2m\) 的整数线性组合，系数绝对值和至多 \(O(m\log m)\|E_*\|_1\)。每项减去对应倍数的
\[
 V(X^{j+1})-V(X^j),\qquad V=X^h(X^{-h}\bmod R),\quad h=\lfloor m^2/j\rfloor .
\]
因 \(V\equiv1\bmod R\)，两次代入的差在所有指定根（含 1）处消失至少 K 阶，且恰给所需对数。用 \(V=1-R[1/R]_{<h,X}\)，各根模长为 1，得
\(\|V\|_1\le1+2^M\binom{h+M}{M}\)。
所得 B 仍满足高度界，且下标偏移至多 \(4mM\)。

## 奇偶伸缩保证正性

写 \(W=X^mR,\ j_\pm=m\pm10M,\ j_e=m+1\)，置
\[
 D=W(X^{j_-})+W(X^{j_+})-2W(X^{j_e}).
\]
因 \(W(1)=0\)，伸缩不改变 W 的对数和，故 D 对数和为零，且 \(R\mid D\)。在 \(X=-e^x\) 处，两个奇数伸缩项都非正，偶数伸缩项也带负号。令 x 为负时 \(A=mj_-\)，为正时 \(A=(m+M)j_+\)。只取相应奇数项就有
\[
 -D(-e^x)\ge e^{Ax} 2^{-M}\min(1,m|x|)^K.
\]
事实上提出端点指数后，令 \(u=e^{-j_\pm|x|}\)。因子 \(1+u\) 与唯一偶 q 的因子相乘给 \(1-u^q\ge\frac12\min(1,m|x|)\)，奇 q 的因子 \((1+u^q)/(1+u)\ge1/2\)。

因 B 在 \(-1\) 消失 K 阶，对 \(e^{-Ax}B(-e^x)\) 用带余项的 Taylor 公式，各指数项沿积分段模长至多 1，得
\[
 |B(-e^x)|\le e^{Ax}\|B\|_1
 \min(1,(16mM|x|)^K/K!).
\]
故可取 \(E=B+2^{M+1}\lceil(16M)^K/K!\rceil\|B\|_1 D\)。由 \(K\log(M/K)=O(M)\) 保持高度界，并有 \(E(-s)<0\) 对所有 \(0<s\ne1\) 成立。

当 \(M=o(m)\) 时，[中心估计](gamma_cm_gregorycentral_zh.md)与[积分公式](gamma_cm_gregorysmall_zh.md)给
\[
 0<L\gamma+S_N\le 2^{-N}\exp(O(M^2+M\log(2m/M))).
\]
这里没有控制全部未指定素数对 \(S_N\) 分母的贡献。
