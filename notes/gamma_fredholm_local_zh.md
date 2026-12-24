# 中心差分在素数幂层的局部极限

沿用[连续节点的组合](gamma_fredholm_center_zh.md)并把节点分母换成 \(q=p^h,\ p\ge5\)。取 \(m=(q-1)/2\)，令 \(A_q(j)=(-1)^j\binom{q-1}{m-j}/\binom{q-1}m\)，则 \(A_q(j)=-jc_j\) 对 \(j>0\) 成立。设
\[
 C_{h,p}=\sum_{j=1}^m q c_j\big(G_p(1-j/q)-G_p(1+j/q)\big),
\]
其中 \(G_p\) 用[局部 Gamma 模型](gamma_toeplitz_local_zh.md)，取 \(\log_p p=0\)。对应的实端量为 \(\log B_m/D_m\)，其中实端公式的 \(p\) 全部改为 \(q\)。实端误差计算保持成立。

## 一致表示

用 Bernoulli 展开，写
\[
 C_{h,p}=1+2\sum_{j=1}^m A_q(j)
 \left(\log_p j+R(q/j)\right),\quad
 R(t)=\sum_{n\ge1}\frac{B_{2n}t^{2n}}{2n(2n-1)} .
\]
因为 \(G_p(1+x)=(x+1/2)\log_p x-x+\sum B_{2n}x^{1-2n}/(2n(2n-1))\)，且 \(2\sum_{j>0}A_q(j)=-1\)。对 \(u\ge1\) 有 \(R(p^u\mathbb Z_p)\subset p^{2u}\mathbb Z_p\)，由 \(B_2=1/6\) 和其余 Bernoulli 分母界直接得到。

## 层间同余

对 \(h\ge2\)，有
\[
 C_{h,p}-C_{h-1,p}\in p^{h+2}\mathbb Z_p.
\]
将 \(p\mid j\) 的项写成 \(j=pb,\ Q=q/p\)。括号中的量等于低一层原值，且属于 \(p\mathbb Z_p\)。取
\(P_q(n)=\prod_{1\le i\le n}(1-q/i)\)，则 \(A_q(j)=P_q(m-j)/P_q(m)\)。因 \(\lfloor m/p\rfloor=(Q-1)/2\)，
\[
 \frac{A_q(pb)}{A_Q(b)}=
 \prod_{\substack{m-pb<i\le m\\p\nmid i}}(1-q/i)^{-1}
 \equiv1\pmod{p^{h+1}}.
\]
最后一步用每个完整模 \(p\) 周期内单位逆元之和模 \(p\) 为零。

单位项里的 \(R\) 已有 \(2h\) 阶。为处理对数，令 \(f(j)=\log_p j\) 在单位上取值，在其他点取零。其加权和是 \((q-1)\) 阶前向差分除以一个单位并乘以符号。设 \(T\) 为单位平移，\(\Delta=T-1\)，则 \(\Delta^p=T^p-1+pB(T)\) 且 \(B\) 为整系数多项式。对 \(s\ge1\)，
\[
 (T^p-1)^s f\in p^s\mathbb Z_p.
\]
事实上在单位 \(j\) 处将 \(\log_p(j+px)\) 按 \(x\) 展开。次数 \(n\ge s\) 项取差分后含 \(p^n s!/n\)，赋值至少为 \(s\)，因为 \(s!/n\) 的分母损失被 \(n-s\) 吸收。非单位处恒为零。故 \(\Delta^{q-1} f\) 至少有 \(\lfloor(q-1)/p\rfloor=p^{h-1}-1\ge h+2\) 阶，证毕。

## 前两位

设 \(d=(p-1)/2\)。第一层 \(A_p(j)\equiv1\bmod p\)，于是极限满足
\[
 C_{\infty,p}\equiv1+2\log_p(d!)
 \equiv 1-pW_p+pH_d\pmod{p^2},
 \qquad W_p=((p-1)!+1)/p.
\]
第二步用 \((p-1)!=(-1)^d(d!)^2\prod_{j=1}^d(1-p/j)\) 即可。结合[局部导数同余](gamma_dwork_diamond_zh.md)，此量模 \(p^2\) 等于 \(1+\gamma_p+pH_d\)。若 \(\gamma\) 为有理数且有无穷多个素数处能把它与该极限模 \(p\) 识别，就会推出 \(\gamma=1\)。目前未建立这一识别。

## 加强到三倍层数

对 \(h\ge2\) 且 \((p,h)\ne(5,2)\)，有
\[
 C_{h,p}-C_{h-1,p}\equiv
 p^{3h-1}\left(\frac1p\sum_{i=1}^{d}\frac1{i^2}\right)
 \left(\frac2p\sum_{i=1}^{d}i^2\log_p i\right)\pmod {p^{3h}} .
\]
两个括号都在 \(\mathbb Z_p\) 中，第一项利用了完整单位群逆平方和模 \(p\) 为零。例外层 \(p=5,h=2\) 仍有前述四阶界。

### 提升因子的二次项

记 \(U_h(b)=A_q(pb)/A_Q(b)\)，\(S_{2n}=\sum_{i=1}^d i^{-2n}\)。将上文的长度为 \(pb\) 的区间从右向左划成 \(b\) 个长度为 \(p\) 的块，在每个块中心两侧配对，取对数得到
\[
 \log_p U_h(b)=\sum_{n\ge1}\frac{p^{2n}S_{2n}}n
 \sum_{r=0}^{b-1}\left[
 (r+1/2+Q/2)^{2n}-(r+1/2-Q/2)^{2n}\right].
\]
内和是关于 \(b\) 的偶多项式且常数为零。事实上被求和项在 \(r\mapsto-1-r\) 下变号。除以 \(Q\) 后被求和项为 \(p\) 整系数的 \(2n-1\) 次多项式。用下降阶乘展开并求和，系数最多损失 \(\lfloor\log_p(2n)\rfloor\) 阶。对 \(n\ge2\)，
\(2n-v_p(n)-\lfloor\log_p(2n)\rfloor\ge4\)，且随 \(n\) 趋于无穷。第一项的内和为 \(Qb^2\)。因此在系数趋零的整幂级数环中有
\[
 U_h(b)=1+p^{h+1}S_2 b^2+p^{h+3} b^2 V_h(b^2).
\]
这里从对数取指数时，因 \(p\mid S_2\)，所有二次及以上指数展开项均被余项吸收。

### 加权矩

令
\[
 M_{h,k}=2\sum_{j=1}^{m}A_q(j)j^{2k}
 (\log_p j+R(q/j)),\qquad k\ge0 .
\]
其单位下标部分对所有 \(k\) 均有至少 \(p^{h-1}-1\) 阶。前面有限差分证明适用，因为在每个单位球 \(j+px\) 上，乘 \((j+px)^{2k}\) 仍使次数 \(n\ge1\) 系数的赋值至少为 \(n-\lfloor\log_p n\rfloor\)，而 \(R(q/(j+px))\) 的对应系数至少有 \(n\) 阶。应用 \(s\) 阶差分时多出 \(s!\)，对 \(n\ge s\) 有 \(n-\lfloor\log_p n\rfloor+v_p(s!)\ge s\)。

由归纳，对所有 \(k\ge1\) 有 \(M_{h,k}\in p^{2h-1}\mathbb Z_p\) 且
\[
 M_{h,1}/p^{2h-1}\equiv M_{1,1}/p\bmod p .
\]
第一层显然。高层中单位项至少有 \(2h\) 阶。非单位部分由 \(U_h\) 的展开，等于 \(p^{2k}\) 乘以低层的 \(M_{h-1,k}\) 加上同一因子乘 \(p^{h+2}\) 倍的低层高阶矩的整系数组合。于是所述归纳成立。

最后取 \(k=0\)。除例外层外单位部分至少有 \(3h\) 阶，减去低层值后，只须保留 \(p^{h+1}S_2M_{h-1,1}\)。代入刚证的同余即得结论。

[模运算核验](verify_gamma_fredholm_local.py)在七个素数处用 18 位 \(p\) 进精度检查了层间差及首项。
