# 同时指定权重和、乘积及有理余数

仍取 \(r_j=6H_j-1/(j(j+1))\)，\(m_j=j(j+1)\)。令 \(2<\alpha<\beta<3\)，\(N\ge10^5J\)，\(J\to\infty\)。给定整数 \(B,T\) 及 \(a\in\mathbb Q/\mathbb Z\)，其分母整除 \(\operatorname{lcm}(1,\ldots,\lfloor N/4000\rfloor)\)。若
\[
 (|B|\log N+|T|)N^{-\alpha}=o(1),\qquad
 J^{4-\alpha}\|6B\gamma+3T\log 2-a\|=o(1),
\]
则对充分大的 \(J\)，存在整数 \(b_j\)，\(J\le j\le N,\ |b_j|\le j^\beta\)，满足
\[
 \sum b_j=B,\qquad \prod m_j^{b_j}=2^T,\qquad
 \sum b_jr_j=a\bmod1 .
\]

## 有限对偶中恢复原字符

在[有限窗口](gamma_sondow_finitewindow_zh.md)的群中加入权重和坐标 \(\mathbb Z\)。若表示失败，则有 \(\lambda\in\mathbb R/\mathbb Z\) 及 \(\chi,u\) 满足
\[
 \|\lambda+\chi(r_j)+u(m_j)\|\le j^{-\alpha},\qquad
 \|B\lambda+\chi(a)+Tu(2)\|\ge 1/8.
\]
因倍增修正权重和为零，原来的五阶差分仍给出
\[
 960y_j=C/j\bmod1 \quad(1\le j\le N/4), \qquad |C|\ll J^{7-\alpha}.
\]
取 \(j=960\) 得 \(960\mid C\)。置 \(c=C/960\)，由 \(y_j=960y_{960j}\) 知 \(\chi(x)=cx\) 对所有分母不超过 \(N/3840\) 的有理数成立。特别 \(\chi(a)=ca\)，且在 \(J\le j\le N/4000\) 有 \(\chi(r_j)=cr_j\)，后者由逐项处理调和数得出。

令 \(v(k)=u(k)+3c\log k\)，\(z=\lambda+6c\gamma\)。沿用有限窗口的 \(L_j\)，有
\[
 2v(j)=-z+cL_j+O(j^{-\alpha})
\]
对 \(J\le j\le N/9000\) 成立。比较 \(j,2j\)，再比较 \(J,2J\)，同前篇得 \(|c|\ll J^{4-\alpha}\)。在 \(j=\lfloor N/20000\rfloor\) 与 \(2j\) 得 \(2v(2)=O(N^{-\alpha})\)。由 \(v(j+1)-v(j)=O(J^{-\alpha})\) 在 \([J,2J]\) 累加得 \(v(2)=o(1)\)，于是 \(v(2)=O(N^{-\alpha})\)。取 \([N/22000,N/9000]\) 中的二幂代回得 \(z=O(N^{-\alpha}\log N)\)。因此
\[
 B\lambda+\chi(a)+Tu(2)
 =Bz+Tv(2)-c(6B\gamma+3T\log2-a)=o(1)\pmod1 ,
\]
矛盾。

## 无条件逼近与界限

取 \(N=10^5J\)，选 \(4-\alpha<\rho<\alpha\)。对任意 \(J\)，Dirichlet 原理给出 \(1\le B\le J^\rho\) 使 \(\|6B\gamma\|\ll J^{-\rho}\)。于是对充分大 \(J\) 有上述表示，且 \(a=T=0\)。这些组合有非零权重和、乘积一及整数有理项。若 \(\gamma\) 有理，它们的积分最终精确为零。故单靠找到此类非零权重和不足以完成无理性证明。

另取 \(B=0,a=0\)，对 \(3\log 2\) 作同样逼近得到 \(1\le T\le J^\rho\)。此时积分必非零，但不含 \(\gamma\)。要同时保留两个目标，可以尝试使 \(T\) 固定为一，这正是前篇未解决的表示条件。
