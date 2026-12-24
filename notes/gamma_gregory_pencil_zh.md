# 素数幂阶二次逼近的判别式同余

用[一次矩测度](gamma_gregory_squarecone_zh.md)的记号，\(t=1-x\)，\(s_i=\sum_{j=1}^i a_j,\ a_j=g_j/j\)。在基 \(1,x,xt,\ldots,xt^{n-1}\) 上 \(L_T\) 的 Gram 矩阵为
\[
 \begin{pmatrix}1&b^\top\\b&H\end{pmatrix},\qquad b_i=T-s_i,\quad H_{ij}=a_{i+j+1},\quad 0\le i,j<n.
\]
令 \(n=p^a\)，\(p\ge5\) 为素数，\(a\ge1\)。取 \(T=Y/n\)，则
\[
 F_n(Y)=1-b^\top H^{-1}b\equiv 1+2Y-Y^2/2\pmod p .
\]
系数均为 p 整，判别式模 p 为 6。若 6 模 p 为非平方，两个根均为二次无理数。例如 \(p=7\) 时对所有幂次成立。

## 缩放

令 \(u=p-1,\ k=(n-1)/u,\ \lambda^u=p\)。下文赋值归一为 \(v(p)=1\)。令
\[
 C_{ij}=n\lambda^{i+j}a_{i+j+1},\qquad d_i=\lambda^i(Y-ns_i).
\]
于是 \(F_n=1-n^{-1}d^\top C^{-1}d\)。令 J 为反序单位阵，写 \(C=cJ+D\)，其中 \(c=np^k a_n\equiv(-1)^k\bmod p\)，由[素数幂公式](gamma_gregory_hankel_zh.md)得到。D 仅在反对角线以外可能非零，其元素赋值至少 \(a-v_p(i+j+1)-1/u\ge1-1/u\)。可将逆矩阵展开为
\[
 C^{-1}=\sum_{h\ge0}(-1)^h c^{-h-1}J(DJ)^h.
\]

## 至少两个因子的项

在 \(n^{-1}d^\top C^{-1}d\) 中逐项展开。设有 h 个 D 因子，并在两个 d 因子中共选出 s 个 \(-n a_l\) 项，其余取 Y。令 \(r=h+s\)。把 h 个矩阵指标之和加一所得的各下标记为 \(l_1,\ldots,l_h\)，即一项 \(D_{ij}\) 的下标为 \(i+j+1\)。其余 s 个下标来自两个部分和。设两端 d 的位置为 i,j，记 G 为 \(i+j\) 减去这 s 个部分和下标之和，故 \(G\ge0\)。由 J 的反序配对，
\[
 \sum_{\beta=1}^{r}l_\beta+G=(h+1)n-1.
\]
这是因为每个内部配对的位置之和为 \(n-1\)。若 \(r\ge1\)，令 \(w=\min_\beta v_p(l_\beta)\le a-1\)。则 \(G\ge p^w-1\)。由 \(v_p(g_l)\ge-\lfloor l/u\rfloor\)，该项赋值至少为
\[
 -a+\sum_\beta (a-v_p(l_\beta))+(G-h)/u
 \ \ge\ r-1-h/u+(p^w-1)/u-w .
\]
当 \(r\ge2\) 严格为正。若 \(r=0\)，贡献为 \(Y^2\lambda^{n-1}/c\)，也有正赋值。

## 单个因子的项

线性项与二次项分别为
\[
 \frac{2Y}{c}p^k\sum_{l=1}^{n-1}(n-l)a_l,\qquad
 \frac{Y^2}{c^2}p^{2k}\sum_{\substack{1\le l\le2n-1\\ l\ne n}}
 (n-|l-n|)a_l .
\]
对线性项有 \(v_p(n-l)=v_p(l)\)，所以仅 \(l=n-1\) 有贡献。由 \(p^k g_{n-1}\equiv(-1)^{k+1}\) 得线性项为 \(2Y\)。二次项中 \(n-|l-n|\) 与 l 的赋值也相同。仅 \(l=2n-2,2n-1\) 有贡献。由倒数级数 \(1-\sum g_lz^l=(\sum z^i/(i+1))^{-1}\) 得
\[
 p^{2k}g_{2n-2}\equiv-1,\qquad
 p^{2k}g_{2n-1}\equiv (2k+1)/2\equiv3/2 .
\]
后一式的最低赋值项来自 \(2k\) 个 \(z^{p-1}/p\) 和一个 \(z/2\)。两项相加得到 \(1-3/2=-1/2\)，证毕。

[精确分数核验](verify_gamma_gregory_pencil.py)包含 \(5\le p\le43\) 的一次幂及 \(25,49\)。由[区间常数](gamma_gregory_widthconstants_zh.md)两实根除以 n 后分别从上下两侧逼近 \(\gamma\)。逼近值的无理性本身不能决定极限的有理性。
