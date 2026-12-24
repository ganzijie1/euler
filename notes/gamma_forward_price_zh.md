# 压低连续平移所需的系数高度

沿用[联合构造](gamma_forward_joint_zh.md)及[平移积分](gamma_forward_mellin_zh.md)。从一组高度 \(e^{O(k)}\) 的权重出发，保持 \(X,A\) 不变。给定固定 \(M>0\)，任取 \(1\le m\le Mk\)，要求前 \(m\) 个正平移各自满足指定的符号，且
\[
 0<|I_s|\le P/L_{D+s},\qquad 1\le s\le m,
 \qquad P=L_{2k}/(k+1),\quad D=T-k.
\]
记所需最小权重绝对值和为 \(H_m\)。则
\[
 (|I_0|-2^m P/L_D)k^{k+m}e^{-O_M(k)}
 \le H_m\le k^m e^{O_M(k)}.
\]
特别地，若 \(|I_0|\ge k^{-k}e^{-Ck}\)，则
\[
 \log H_m=m\log k+O_{M,C}(k).
\]
因此在这一条件下，若要求高度至多为 \(e^{O(k)}\)，[相邻平移构造](gamma_forward_flat_zh.md)给出的 \(k/\log k\) 阶已经最优。条件在 \(I_0=0\) 时失效。

## 下界

把 \((1-x)^m\) 展开，按前向差分余项逐项取绝对值，得到
\[
 |I_0|\le \sum_{s=1}^m\binom ms |I_s|
 +H_m\max_{n\ge a}\mathrm B(n-1,k+m)
 \le 2^mP/L_D+H_m k^{-k-m}e^{O_M(k)}.
\]
这里 \(a\asymp k^2\) 是允许的最小下标。只用到平移的大小，没有使用它们的符号。

## 实数解

先用相邻平移构造的三角步骤取得一组符合条件的目标值。每步使用的整数关系对任意 \(m\le Mk\) 都存在，此时暂不限制高度。写 \(d_s\) 为目标值减原值再除以 \(P\)，包括 \(d_0=0\)。有 \(\max|d_s|\le k^{-k}e^{O_M(k)}\)。设 \(b=D+1-k\)，要解
\[
 \int_0^1 x^s Z(x)w(x)\,dx=d_s,\quad
 w=x^{a-1}(1-x)^{k-1},\quad \deg Z\le b-a,\quad 0\le s\le m.
\]
三角步骤已经给出一个整数解。下面先求一个小的实数解，再利用整数解取整。

取 \(n_i=a+i\lfloor(b-a)/m\rfloor\)，\(0\le i\le m\)。设 \(Z_*=\sum_i z_i x^{n_i-a}\)，\(v_i=z_i\mathrm B(n_i,k+m)\)。将测试函数换成 \((1-x)^r\)，得到
\[
 \sum_i v_i(n_i+k+r)_{m-r}
 =(k+r)_{m-r}\sum_{s=0}^r(-1)^s\binom rs d_s,
\]
其中 \((t)_j\) 为上升阶乘。令 \(t_i=(n_i+k+m-1)/k^2\)，\(j=m-r\)。两边除以 \(k^{2j}\)，左侧为 \(\sum_i v_i p_j(t_i)\)，其中
\[
 p_j(t)=\prod_{l=0}^{j-1}(t-l/k^2).
\]
右侧至多为 \(k^{-k-j}e^{O_M(k)}\)。各 \(t_i\) 有界且间距至少为 \(c/m\)，故每个 Lagrange 基多项式的系数和至多为 \(C^m m^m/(i!(m-i)!)\le e^{O_M(k)}\)。由 \(tp_j=p_{j+1}+jk^{-2}p_j\)，改用 \(p_j\) 展开仍有同一类界。以这些基多项式测试得到 \(|v_i|\le k^{-k}e^{O_M(k)}\)。因 \(\mathrm B(n_i,k+m)\ge k^{-k-m}e^{-O_M(k)}\)，有 \(\|Z_*\|_1\le k^m e^{O_M(k)}\)。

## 保持矩的整数取整

令 \(h=m+1\)，使用整数多项式
\[
 R_n(x)=\frac{(-1)^h}{h!w(x)}
 \left(\frac d{dx}\right)^h[x^{n+h-1}(1-x)^{k+h-1}],
 \qquad a\le n\le b-h.
\]
分部积分表明各 \(R_n\) 的前 \(m+1\) 个矩全为零。[Leibniz 展开](gamma_forward_flat_zh.md)给出其最低次数为 \(n-a\)，且
\[
 \|R_n\|_1\le 2^h\binom{n+k+2h-2}{h}
 \le k^h e^{O_M(k)}.
\]
最后一步使用 \((Ck^2/h)^h\le k^h e^{O_M(k)}\)。这些向量线性无关，个数正好为实核的维数，因为上面的插值已表明矩映射满秩。

将任意整数解与 \(Z_*\) 的差按此基展开，从整数解中减去展开系数四舍五入后的整数组合。所得解仍为整数，范数至多为
\(\|Z_*\|_1+\frac12\sum_n\|R_n\|_1\le k^m e^{O_M(k)}\)。乘回[第一种整数关系](gamma_forward_cost_zh.md)只需 \(e^{O(k)}\) 因子。这给出上界。
