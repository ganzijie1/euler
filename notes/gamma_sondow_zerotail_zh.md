# 整数有理项对小系数二阶窗口的限制

固定 \(0<c<C\)，在 \(cJ\le j\le CJ\) 取整数权重 \(b_j\)，区间外补零。记 \(H=\max|b_j|\)，\(B=\sum b_j\)。若
\[
 R=\sum b_j(6H_j-1/(j(j+1)))\in\mathbb Z,\qquad H=o(J^{0.475}),
\]
则对任意固定 \(\epsilon>0\) 有
\[
 |B|\ll HJ^{0.23+\epsilon},\qquad
 \left|\sum b_j I_j\right|\ll H J^{-3.77+\epsilon}.
\]
这里 \(I_j=I_{2,j-1}\)。用到[短区间素数结论](https://arxiv.org/abs/1707.05437)及 [Stadlmann 的素数间隔均方界](https://arxiv.org/abs/2212.10867)。

## 整数值强迫局部量恒零

令 \(D(r)=\sum_{j\ge r} b_j,\ u_r=6D(r)-b_r+b_{r-1}\)。取常数 \(L>8(C+1)/c\)，\(M=\operatorname{lcm}(1,\ldots,\lceil L\rceil)\)。沿用[局部量](gamma_sondow_repairsharp_zh.md)
\[
 F(x)=\sum_{1\le k\le L}\frac M k u_{kx}.
\]
在 \(cJ/4\le x\le (2C+2)J\) 的素数处 \(F(p)/p\) 是整数。连续素数 \(p,q\) 处其差为 \(O(H(q-p)/J)=o(1)\)，因 \(q-p\ll J^{0.525}\)。故这些整数最终全部相同，取上端的素数可知为零。换言之，调和和中所有分母为 \(p\) 的倍数的项加起来严格为零。

## 间隔求和

对相邻素数间的整数 \(x\)，有 \(|F(x)|\ll H(q-p)\)。按间隔平方求和得到
\[
 \sum_{cJ/2\le x\le(C+1)J}|F(x)|\ll HJ^{1.23+\epsilon}.
\]
因 \(u_r\) 在 \(r>CJ+1\) 时为零，对 \(r\ge cJ/2\) 可按倍数作有限 Möbius 反演
\[
 M u_r=\sum_{k\le L}\frac{\mu(k)}k F(kr).
\]
故 \(\sum_{r\ge cJ/2}|D(r)|\ll HJ^{1.23+\epsilon}\)。在 \([cJ/2,cJ)\) 上 \(D(r)=B\)，得第一条。再用 Abel 求和，首项为 \(O(|B|J^{-4})\)，其余项由 \(I_{j-1}-I_j=O(J^{-5})\) 得第二条。

## 两组权重不可能给出独立方向

若另有 \(\prod [j(j+1)]^{b_j}=2^t\)，同样的分部求和给出 \(|t|\ll HJ^{0.23+\epsilon}\log J\)。考虑同一窗口的两组权重，都满足上面的假设。若 \(x=B_1t_2-B_2t_1\ne0\)，则取 \(\epsilon=0.005\)，有
\[
 |x|\ll J^{1.42}\log J,\qquad
 \|3x\log 2\|\ll J^{0.71+0.475-3.77+0.005}=J^{-2.58}.
\]
这与[曲线周期子空间定理的二变量推论](gamma_sondow_logwindow_zh.md)矛盾。故充分大尺度上所有这类 \((B,t)\) 共线。特别是如果存在 \(B\ne0,t=0\) 的短权重，就不能在同一高度范围另找 \(t\ne0\) 的权重。这里的高度范围远低于现有一次构造。

## 权重和的进一步限制

以下推导也可直接应用[贾朝华的素数个数下界](https://matwbn.icm.edu.pl/ksiazki/aa/aa76/aa7613.pdf#page=1)，得到更强的 \(|B|\ll HJ^{1/20+\epsilon}\)。只需得到素数存在性，毋须素数个数的渐近公式。

由 [Guth–Maynard 推论 1.4](https://arxiv.org/pdf/2405.20552#page=3)，可将 \(|B|\) 上界单独改进为 \(O_\epsilon(HJ^{2/15+\epsilon})\)。取 \(r\in[cJ/2,3cJ/4]\)，对每个固定 \(k\le L\)，除 \(o(J)\) 个整数 \(r\) 外，在 \(kr\) 附近距离 \(O(J^{2/15+\epsilon})\) 内有素数。若用实数版的例外测度界，可在每个 \(kr\) 右侧取单位区间，整段均例外者至多 \(o(J)\) 个。因 \(L\) 固定，存在同一个 \(r\) 满足所有要求。借助 \(F(p)=0\) 及相邻差 \(O(H)\)，对 \(kr\le CJ+1\) 得 \(|F(kr)|\ll HJ^{2/15+\epsilon}\)，更大下标处恒零。代回有限反演并用 \(u_r=6B\) 即得。
