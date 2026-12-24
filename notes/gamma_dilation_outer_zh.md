# 用外部根消去得到近二次支撑

[一次投影](gamma_dilation_finite_zh.md)的有限支撑可以缩短到
\[
 M=O(r(N+r)\log^3(2r)).
\]
以下只控制 \(S=1\) 与全部对数条件。设 \(h=r-1,\ L=\lceil\log_2(2r)\rceil,\ D=L+2\)。

若结论失败，则存在该文的完全加性函数 \(f\)，满足 \(P(E)f(n)=1/p\) 于 \([N,M]\)。对 \(2\le d\le D\)，令
\(R_d(X^d)=\prod_{\zeta^d=1}P(\zeta X)\)。则 \(R_d(E)f(n)\) 在 \([N,\lfloor M/D\rfloor-h]\) 上也是常数，因为对 \(dn\) 应用原递推与完全加性即可。以下把 \(p\) 准循环群写成 \(\mathbb Q_p/\mathbb Z_p\)，允许整系数环 \(\mathbb Z_p\) 作用。

## 消去绝对值大于 1 的根

记 \(P(X)=c\prod_\alpha(X-\alpha)\)。由本原性、Gauss 范数的乘法性及 \(c=\pm\operatorname{lcm}(1,\ldots,r)/r\)，
\[
 \sum_{|\alpha|_p>1}\log_p|\alpha|_p=v_p(c)\le L .
\]
每个不同正值 \(\lambda=\log_p|\alpha|_p\) 对应的根群在局部伽罗瓦作用下稳定，故其总和是正整数。不同正值至多 \(L\) 个。将 \(P\) 写成一个单位乘以
\[
 P_0(X)=\prod_{|\alpha|_p\le1}(X-\alpha)
 \quad\text{和}\quad B_\lambda(X)=\prod_{\log_p|\alpha|_p=\lambda}(1-X/\alpha)
\]
的乘积。这些多项式都在 \(\mathbb Z_p[X]\)。

对于每个 \(\lambda\)，取 \(2\le d\le D\) 使 \(\lambda\ne d\lambda'\) 对全部正值 \(\lambda'\) 成立。\(R_d\) 的根是 \(\alpha^d\)，首项系数为 \(\pm c^d\)。因此结式赋值
\[
 k_\lambda=v_p\operatorname{Res}(B_\lambda,R_d)
 =\sum_{\log_p|\alpha|_p=\lambda}\sum_{\beta}
 \min(\lambda,\max(0,\log_p|\beta|_p)).
\]
这里 \(\beta\) 遍历 \(R_d\) 的根。确实从 \(B_\lambda\) 的首项贡献 \(h\lambda\) 每根，再加 \(d v_p(c)\)，扣去各 \(\max(\lambda,\log_p|\beta|_p)\) 即得。故 \(k_\lambda\le (\deg B_\lambda)DL\)。

由结式恒等式，\(p^{k_\lambda}\) 是 \(B_\lambda,R_d\) 的整系数多项式组合，乘子次数至多 \(h\)。把这些等式相乘再乘 \(P_0\)，得到 \(p^kP_0\) 是 \(P\) 和各 \(R_d\) 的 \(\mathbb Z_p[X]\) 线性组合，总次数至多 \((2L+1)h\)，且 \(k=\sum k_\lambda\le hDL\)。故
\[
 P_0(E)p^k f(n)=\text{常数}
\]
在 \([N,\lfloor M/D\rfloor-(2L+2)h]\) 成立。

## 利用首一性

取 \(B=10(r+1)(N+4r)+r(hDL+1)\)。取 \(M=D(B+(2L+2)h)\) 即足够。先看 \(p^k f\) 在 \(1,\ldots,B\) 上的最大阶。若大于 1，将它乘以合适的 \(p\) 次幂降为模 \(p\) 函数，按[双向递推](gamma_dilation_finite_zh.md)证明它在 \([1,B-r]\) 为零。由于 \(P_0\) 首一，递推常数此时必为零，可以沿正方向逐项推出它在 \([1,B]\) 上都为零，矛盾。若 \(P_0=1\)，常值关系本身就给出同样结论。

故 \(p^kf\) 在整个区间消失。现在对原递推使用同一模 \(p\) 降阶法，每次只缩短右端 \(r\) 个位置，至多 \(k\) 次即与常数 \(1/p\) 矛盾。上述 \(M\) 满足所述数量级。
