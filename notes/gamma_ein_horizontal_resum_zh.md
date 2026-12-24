# 行列式的收敛展开与幂次误差

取[前文](gamma_ein_horizontal_symbol_zh.md)的 \(A,L,T_n,U_n\)。设 \(c<\log2\) 固定。存在 \(\epsilon>0\) 使
\[
 \frac1n\log\frac{\det T_n(c)}{\det U_n}
 =\int_{-\pi/2}^{\pi/2}
 \sqrt{1+e^{2i\theta}}\,
 \log(L+\gamma-c+\log2+i\theta)\frac{d\theta}{\pi}
 +O_c(n^{-\epsilon}).
\]
平方根用实部非负的支。右端积分关于 \(1/L\) 展开，除 \(\log L\) 外在原点收敛。

## 有界区间上的矩

对 \(0<z<1\)，由二项级数
\[
 \int_{-\pi/2}^{\pi/2}\sqrt{1+e^{2i\theta}}\,e^{iz\theta}\frac{d\theta}{\pi}
 =\frac{\sin(\pi z/2)}{\pi}\int_0^1 t^{z/2-1}\sqrt{1-t}\,dt
 =\frac{\sqrt\pi}{2\Gamma(1-z/2)\Gamma((3+z)/2)}.
\]
级数绝对可和，两端整延拓。故前文 \(\mu_j\) 正是这里权函数下 \((\gamma-c+\log2+i\theta)^j\) 的积分。

## 统一控制随 n 增加的阶数

设 \(m=\lfloor\delta L\rfloor\)，取充分小的固定正数 \(\delta\)。先说明 \(1\le j\le m\) 时
\[
 \left|n^{-1}\operatorname{Tr}(A/L)^j-\mu_j/L^j\right|
 \le C_c^j n^{-1/8}.
\]
在前文带宽 \(M=\lfloor n^{1/4}\rfloor\) 的证明中，所有矩阵先除以 L，绝对行和与列和有统一上界。带外差的归一化 Frobenius 范数至多 \(O(M^{-1/2})\)，故幂差的迹代价至多 \(j C_c^j M^{-1/2}\)。两端去掉 \(\sqrt n\) 个起点的代价至多 \(O(C_c^j/\sqrt n)\)。其余起点沿 j 步的对角改变量至多 \(O_c(jM/\sqrt n)\)，故累计代价至多 \(j^2 C_c^j n^{-1/4}\)。带内傅里叶和除以 L 后一致有界，替换为极限乘子的代价仍为 \(j C_c^j M^{-1/2}\)。内部网格误差至多 \(j C_c^j n^{-1/2}\)。端点积分由
\[
 \int_{L/2}^\infty (1+s/L)^j e^{-s}ds\le 2n^{-1/4}\qquad (j\le L/2)
\]
控制。增大 C 吸收 j 的多项式即可。

其次，所有整数 \(q\ge1\) 均有
\[
 (n^{-1}\operatorname{Tr}|A|^q)^{1/q}\le C_c q .
\]
确实 \(\frac1n\sum_{i=1}^n|\log(i/n)|^q\le q!\)，其余部分由前文的算子范数界控制。对数行列式展开保留至 m 次，积分余项至多 \(O_c(L)(C_c(m+1)/L)^{m+1}\)。取 \(\delta\) 使 \(2 C_c\delta<1/2,\ \delta\log C_c<1/16\)。则余项和全部迹误差均为 \(O_c(n^{-\epsilon})\)，有界区间上的对数级数尾项也满足此界。这就证明公式。

## 二阶迹的常数修正

[数值计算](check_gamma_ein_horizontal_det.py)在 \(c=\gamma,\ n=2048\) 时给出未除以 n 的对数行列式比与积分主项的差约 \(-0.0049005\)。可严格算出二阶迹的下一项
\[
 \operatorname{Tr}A^2=n\mu_2(c)+\log2+O_c((\log n)/n).
\]
这项本身不足以给出未归一化行列式的同等精度。

写 \(b_i=H_{n+i}-L-c,\ h_i=H_{n-1-i}-H_i\)，则 \(\operatorname{diag}(h_i)-K\) 相似于次数小于 n 的多项式上的负微分算子，故幂零。从而
\[
 \operatorname{Tr}A^2=\sum_i b_i^2+2\sum_i b_i h_i .
\]
在网格中点 \(u_i=(i+1/2)/n\) 处有 \(b_i=b(u_i)+O(n^{-2})\)，其中 \(b(u)=\log(1+u)+\gamma-c\)。第一项由中点公式与相应积分乘 n 只差 \(O_c(1/n)\)。对第二项令
\[
 \delta_i=H_i-\gamma-\int_i^{i+1}\log t\,dt .
\]
有 \(\delta_i=O((i+1)^{-2})\)，且 \(\sum_{i<n}\delta_i=n(H_n-\log n-\gamma)=1/2+O(1/n)\)。于是
\[
 \sum_i b_i h_i=n\int_0^1 b(u)\log((1-u)/u)\,du
 +\tfrac12(b(1)-b(0))+O_c((\log n)/n).
\]
这里误差分为两部分。将 \(b(u_i)\) 在 \(\delta_i,\delta_{n-1-i}\) 的加权和中换为端点值，代价由 \(n^{-1}\sum_{i<n}(1+i)|\delta_i|\) 控制。在各小区间内以中点值代替 b，线性项与对数的常数部分积分为零，剩余误差由 \(O((i+1)^{-1}/n+(n-i)^{-1}/n)\) 和二阶 Taylor 余项控制，端点直接缩放积分。主积分之和按前文的迹极限等于 \(\mu_2(c)\)。
