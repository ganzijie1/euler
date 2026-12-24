# 相邻素数上第一极小值的二分

令 \(0<\alpha\le1/10,\ h=\lfloor\alpha p\rfloor,\ D_p=\prod_{p-h<q\le p} q\)，乘积遍历素数。用[输出格](gamma_jacobi_primeasym_zh.md)的 \((S,A)\) 坐标，记为 \(P_p\)。有
\[
 E_p(D_p\mathbb Z\times\mathbb Z)\subseteq P_p
 \subseteq D_p\mathbb Z\times\mathbb Z,\quad
 E_p=[\mathbb Z^2:P_p]/D_p=e^{o(p)}.
\]
对任意实数 \(x\)、固定 \(\tau>0\)，定义
\[
 R_p(x)=\min_{(S,A)\in P_p\setminus\{0\}}
 \max\left(e^{-\tau p}|S|/D_p,\ e^{\tau p}|Sx-A|\right).
\]
则
\[
 \limsup_{p\to\infty}\frac{\log R_p(x)}p=
 \begin{cases}-\tau &x\in\mathbb Q,\\0&x\notin\mathbb Q.\end{cases}
\]
这里只在素数上取上极限。

## 滑动区间

下界 \(e^{-\tau p}\) 显然。若 \(x=a/b\)，用 \(E_p D_p(b,a)\) 即得上界。一般地，变换后的格行列式是 \(E_p\)，故 \(R_p\le\sqrt{E_p}\)。

设充分大时 \(R_p\le e^{-\epsilon p}\)，取最短向量 \(v_p=(S_p,A_p)\)，质量不为零。记下一个素数为 \(p'\)。素数定理给出 \(p'=p+o(p)\) 及
\[
 \log\gcd(D_p,D_{p'})=\alpha p+o(p).
\]
所以 \(\det(v_p,v_{p'})\) 被 \(e^{\alpha p+o(p)}\) 量级的整数整除。另一方面，相减消去 \(x\) 得其绝对值至多 \(e^{(\alpha-2\epsilon)p+o(p)}\)。故相邻向量最终共线，其斜率为固定有理数，极限正是 \(x\)。

## 对欧拉常数的含义

取 \(x=\gamma\)。若能找到任意固定 \(\epsilon\in(0,\tau)\)，使无穷多个素数上 \(R_p>e^{-\epsilon p}\)，即推出无理性。此处只须证明第一极小值的下界。计算时也能用误差小于 \(e^{-(\alpha+2\tau+\epsilon)p}\) 的有理数替代 \(x\)，因为对任一向量，第二个坐标的变化不超过第一个坐标绝对值的 \(e^{-\epsilon p+o(p)}\) 倍。上述整除关系本身既容许斜率稳定，也容许无穷多次改变，仍需欧拉常数的特殊性质来排除前者。

## 可复核的有限尺度

取 \(\alpha=1/10\)，将 \(e^{\tau p}\) 取为 \(2^n,\ n=\lfloor p/3\rfloor\)，对上极限没有影响。在包含 \(P_p\) 的 \(D_p\mathbb Z\times\mathbb Z\) 中计算下界。[区间与整数检验](verify_gamma_jacobi_primeslide.py)在 \(p=1009,10007,100003,1000003\) 均验证了 \(R_p(\gamma)>2^{-10}\)。

取 \(U=2^{2n+400}\)，区间算术确定 \(H=\lfloor UD_p\gamma\rfloor\)。对整数 \(b,a\) 使用坐标 \((b2^{-n},2^n(bH/U-a))\)，其欧氏长度至多为原最大范数的两倍。两坐标同乘 \(U2^{-n}\) 即为整数。程序约化基后核对行列式和高斯约化不等式，以较短基向量的长度作为精确最短长度。这四个有限下界尚未给出无穷序列。
