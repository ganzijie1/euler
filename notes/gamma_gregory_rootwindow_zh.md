# 连续截断的整性迫使单位根处的高阶整除

设 \(C(Y)=\sum_{m=1}^N v_mY^{m-1}\) 为整数多项式，\(G(z)=z/(-\log(1-z))\)，
\(S_k=\sum_m v_m A_k(m)\)。固定素数 p，取 \(Q=p^a,\ a\ge1\)。若
\[
 S_N,S_{N+1},\ldots,S_{N+Q-1}\in\mathbb Z_p,
\]
则对任意 \(p^b\) 阶本原单位根 \(\zeta\)，\(1\le b\le a\)，
\[
 v_p(C(\zeta))\ge
 (N+Q)\left(\frac1{\varphi(p^b)}-\frac1{Q(p-1)}\right)-a .
\]
使用 \(v_p(p)=1\)。

## 证明

写 \(W=1-(1-z)^Q,\ D=W/z,\ H=C(1-z)G(z)D(z)=Q C(1-z)G(W)\)。由 \(G\) 的倒数展开，\(v_p([z^i]G)\ge-i/(p-1)\)。在半径 \(p^{-1/(Q(p-1))}\) 的 Gauss 范数下，W 的大小至多 \(p^{-1/(p-1)}\)，因为最高次系数为单位，较低次系数均为 p 倍数。于是
\[
 v_p([z^i]H)\ge a-i/(Q(p-1)).
\]
令 \(\lambda=1-\zeta\)，其赋值为 \(1/\varphi(p^b)\)，故 \(H(\lambda)=Q C(\zeta)\)。把 \(D/(z-\lambda)\) 乘以 \(C(1-z)G(z)\) 记作 U。前者为系数整的 \(Q-2\) 次多项式，后者在 \(N<i\le N+Q-1\) 的系数正是 \(-i(S_i-S_{i-1})\)，均为 p 进整数。故 \(U_{N+Q-1}\) 整。因 \(H=(z-\lambda)U\)，在 \(\lambda\) 代入前 \(N+Q\) 项恰为
\(-\lambda^{N+Q}U_{N+Q-1}\)。剩余项用上式估计，除以 Q 即得结论。

## 奇偶两类权重

取 \(p=2,\ \zeta=-1\)，有
\[
 v_2\left(\sum_m(-1)^{m-1}v_m\right)
 \ge (N+Q)(1-1/Q)-\log_2 Q.
\]
若连续整性长度趋于无穷，且 \(\|v\|_1\le e^{(\log2-\epsilon)N}\)，则充分大时奇偶两类权重和必相等，质量为偶数。固定 Q 已经足够，只须 \((\log2)/Q<\epsilon\)。

## 当连续截断值相等

若 \(S_N=\cdots=S_{N+Q-1}\)，不要求其为整数，则上面 \(U_{N+Q-1}=0\)。故右边可以删掉 \(-a\)。对本原 \(p^b\) 次根，这给出
\[
 v_p(C(\zeta))\ge\frac{N+Q}Q\frac{p^{a-b+1}-1}{p-1}\ge a-b+1.
\]
对 \(0\le r<Q\) 记 \(L_r=\sum_{m-1\equiv r\bmod Q}v_m\)，\(q=C(1)\)。本原 \(p^b\) 次根对 \(\zeta^{-r} C(\zeta)\) 的求和被 \(p^a\) 整除。确实，将其除以 \(p^{a-b+1}\) 后，被求和元素在 \(\mathbb Z_p[\zeta]\) 中，该环的迹落在 \(p^{b-1}\mathbb Z_p\)，只需对单位根幂基求和即可。Fourier 反演得 \(Q L_r\equiv q\bmod p^a\)，因此 \(Q\mid q\)。

特别地，若有 D 个连续相等的截断值，
\[
 \operatorname{lcm}(1,\ldots,D)\mid q.
\]
若 \(q\ne0\)，有 \(\log|q|\ge(1+o(1))D\)（D 趋于无穷）。同一结论适用于连续整数值且所有对应的实余项绝对值严格小于 \(1/2\) 的情形，因为这时整数值只能相等。

同一迹估计还给出
\[
 L_r\equiv q/Q\pmod {p^{\lfloor N/Q\rfloor}}.
\]
因为每个本原层的赋值下界实际至少为 \((1+N/Q)(a-b+1)\)，除去 \(p^{a-b+1+\lfloor N/Q\rfloor}\) 后仍可取整迹。若某一类没有非零权重，则 \(v_p(q)\ge a+\lfloor N/Q\rfloor\)。

## 同时消去对数时的平方根限制

若还要求 \(\sum_m v_m\log m=0\)，则任何 \(\sqrt N<p\le D\) 都满足
\[
 v_p(q)\ge1+\lfloor N/p\rfloor .
\]
事实上 \(p^2>N\)，故 \(\sum_{p\mid m}v_m=0\)，即取 \(Q=p,r=p-1\) 的剩余类权重和为零。于是若 \(q\ne0\)，
\[
 \log|q|\ge N\sum_{\sqrt N<p\le D}\frac{\log p}{p}.
\]
特别地，\(\log|q|\le(c+o(1))N\) 强制 \(D\le(e^c+o(1))\sqrt N\)，由素数定理应用于固定倍数区间即得。若还要求权重和绝对余项的乘积逐项求和有界，首个余项积分给出 \(\log|q|\le(\log2+o(1))N\)，因此连续整值且余项模长严格小于半的区间长度至多 \((2+o(1))\sqrt N\)。

[精确核验](verify_gamma_gregory_rootwindow.py)在 \(N=12,24,36,48,64\) 与 \(D=2,3,5,8,9,11\) 上，分别加入与不加入对数条件，计算相邻差为零的有理核的一组基，逐向量通分后共核验 32005 个剩余类同余。只测试这些向量，未假设它们生成全部整数解。

若最大支撑下标为 \(M\le N\)，上述平方根限制的下端可改为 \(\sqrt M\)，因为只需 \(p^2>M\)。当 \(M\to\infty\) 时得到 \(D\le(e^c+o(1))\sqrt M\)。

## 中段窄区间

假设支撑包含于 \([A,A+W]\subset[1,N]\)，其中 \(A\asymp N,\ N^\eta\le W\le N^{1-\eta}\)，\(\eta>0\) 固定。若 \(q\ne0\) 且 \(\log|q|\le(\log2+o(1))N\)，则在上述消去对数、连续相等条件下，
\[
 D\le(3.133759+o(1))\sqrt W .
\]
取 \(T>1\) 固定并假设 \(D\ge T\sqrt W\)。只计 \(\sqrt W<p\le T\sqrt W\) 且区间内无 \(p^2\) 倍数的素数。对每个这样的 p 仍有 \(v_p(q)\ge1+\lfloor N/p\rfloor\)。由[素数相位估计](gamma_gregory_primephase_zh.md)的单坐标 \(A/p^2\) 版本（相位首项次数二，\(A/W\) 至少是 W 的固定正次幂），在 \(\sqrt W\) 的每个固定比例子区间内，\(\{A/p^2\}\) 均匀分布。对 \(t=p/\sqrt W\)，没有倍数的条件是 \(0<\{A/p^2\}<1-t^{-2}\)。作固定比例细分并应用素数定理给出
\[
 \log 2+o(1)\ge\frac{\log|q|}N\ge
 \int_1^T(1-t^{-2})\frac{dt}t+o(1)
 =\log T-\tfrac12+\tfrac1{2T^2}+o(1).
\]
右侧主项等于 \(\log2\) 的唯一大于一的解约为 3.13375813。特别地，对宽度 \(O(\sqrt N)\) 的中段区间，长度上界是 \(O(N^{1/4})\)。
