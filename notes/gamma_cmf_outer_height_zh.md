# 五阶第二个投影的既约分母

在[五阶轨迹](gamma_cmf_outer_zh.md)中记 \(b_n\) 为 \((x_0+x_1)/(x_0+x_1+x_2)\) 的既约分母。以下推导给出
\[
 \liminf_{n\to\infty}\frac{\log b_n}{n\log n}\ge\frac1{10}.
\]

## 四层系数

令 \(N=(n,n,2n,2n,2n),\, J(T)=\prod_i(N_i-T),\,U(T)=T^4\)，
\[
 w_j(t)=\frac{\prod_i N_i!}
 {\prod_i\Gamma(1+N_i-j-t)\Gamma(1+j+t)^4}
 \Gamma(1-t)^5\Gamma(1+t)^4,\quad
 F_l(z)=\sum_{j=0}^{2n}[t^l]w_j(t)z^j,\quad 0\le l<4.
\]
分母中的最后一个四次幂只出现一次。由初始配对在 \(u=-t\) 处的展开，正整数端至少四重零，除去共同的 \(D(-t)\) 后得到
\[
 \frac{x_0+x_1}{x_0+x_1+x_2}=\frac{F_3(1)}{F_2(1)}.
\]
在模 \(t^4\) 下，\(F=\sum t^l F_l\) 满足
\[
 (U(\theta+t)-zJ(\theta+t))F=0,\qquad \theta=z\,d/dz .
\]
这是因为 \(w_j/w_{j-1}=J(j-1+t)/U(j+t)\)，两端的边界系数也消失。

## 低次独立性

令 \(Y=(1,(\theta^i F_l)_{0\le i<5,0\le l<4})^t\)。设有次数至多 \(m=\lfloor\lambda n\rfloor,\ 0<\lambda<1/10\) 的多项式行关系。把各移位 \(z^i\) 对应的四块系数写作次数小于 5 的多项式 \(v_{i,l}(\theta)\)。令
\[
 R_i(X)=\prod_{h=0}^{i-1}U(X-h)\prod_{h=i+1}^m J(X-h).
\]
取 \(n+m<j\le2n+m\)，各项 \(w_{j-i}(t)\) 有共同表达
\[
 w_{j-i}(t)=\widetilde w_j(t)R_i(j+t),
\]
其中 \(\widetilde w_j(t)\) 由 \(w_j(t)\) 的五个 \(N_i\) 在分母中一律换为 \(N_i+m\) 得到。这是阶乘比恒等式。共同因子恰有二重零，而 \(j-i>2n\) 的项至少五重零。记
\(c_j=[t^3]\widetilde w_j/[t^2]\widetilde w_j\)。于是后两块给出
\[
 A(j)+c_j B(j)=0,\qquad
 B=\sum_i v_{i,3}(X-i)R_i(X),\quad
 A=\sum_i(v_{i,2}(X-i)R_i(X)+v_{i,3}(X-i)R'_i(X)).
\]
二者次数至多 \(5m+4\)。共同因子相邻比给出
\[
 c_{j+1}-c_j=-\sum_i\frac1{N_i+m-j}-\frac4{j+1}.
\]
由[重复最小值的差分论证](gamma_cmf_repeated_zh.md)，交叉相乘清分母得次数至多 \(10m+O(1)<n-1\) 的多项式，故恒为零。若 \(B\ne0\)，则有理函数 \(-A/B\) 的一阶差分在无穷远有非零 \(1/X\) 项，矛盾。故 \(A=B=0\)。由最高活动下标 \(i\) 处模 \(J(X-i)\) 消去各 \(v_{i,3}\)，再消去 \(v_{i,2}\)。这里 \(m<n\) 保证 \(R_i\) 与该模数互素。

余下两块只涉及 \(j-i\le n\)。取 \(m<j\le n+m\)，共同因子无零点，用其一次与常数系数之比替换 \(c_j\) 即得同样差分，故消去剩余两块及常数项。
## 消失阶与整除

记 \(D=\theta^4-zJ(\theta)\)。将标量系统在模 \(t^4\) 下写成五维一阶系统，依次取四个系数块，再添常数项。在 \(\partial=z\theta\) 下得到整数多项式矩阵，次数至多 1，高度 \(O(n^5)\)。齐次解用任意 \(Df=0\) 的形式解作
\[
 t^j e^{-t\log z}f,\qquad 0\le j\le3,
\]
再取各阶欧拉导数与四个系数块。零点的四条规则解由
\[
 z^u\sum_{i\ge0}z^i\prod_{h=0}^{i-1}\frac{J(h+u)}{(h+1+u)^4}
\]
在 \(u=0\) 的前四个系数给出。第五条形式解用[基本矩阵递推](gamma_ein_hp_all_a_zh.md)中 \(a=5\) 的方法，末行主特征值为 \(-1\)，次项对角元为 \(\sum N_i=8n\)，因而公共不规则因子是 \(z^{8n}\exp(1/z)\)。剥离后首向量为末单位列。规则列零阶矩阵的前四行是单位上三角阵。四块组合后仍为块三角且对角可逆，再添首列 \(Y\) 即得基本矩阵。由同一极大子式证明，若次数不超过 \(m\) 的非零行 \(p\) 的微分轨道秩为 \(s\)，则
\[
 \operatorname{ord}_0 pY\le sm+s(s-1)/2 .
\]

系数 \([t^l]w_j(t)/j!\) 有统一公分母 \(\operatorname{lcm}(1,\dots,3n)^{O(1)}\)，绝对值至多 \(e^{O(n)}\)。为看清这一点，每个 \(N\) 对应的因子为
\(\Gamma(1+N)\Gamma(1-t)/(\Gamma(1+N-j-t)j!)\)。
当 \(j\le N\) 时首项是二项式系数，当 \(j>N\) 时首个非零项为
\((-1)^{j-N}t/((j-N)\binom jN)\)。
其余有限阶系数通过展开 \(1\pm t/h\) 的乘积或倒数取得。四个公共因子 \(j!\Gamma(1+t)/\Gamma(1+j+t)\) 也同样处理。二项式系数的每个素数赋值至多 \(\lfloor\log_p j\rfloor\)（上标为 \(j\) 时），由阶乘赋值公式逐次取整即得。

最后取 \(d=21,\ L=\lfloor(d-\delta)m\rfloor,\ 0<\delta<1\)。按[整数行构造](gamma_ein_hp_all_a_zh.md)取 \(p=\sum_{i\le m}i!b_i z^i\) 使 \(pY\) 前 \(L\) 项为零。除以各项阶乘后，系数矩阵还多出二项式系数的倒数，仍可用 \(e^{O(n)}\) 以内的公分母清掉。抽屉原理给出非零整数解 \(\|b_i\|\le e^{O_{\lambda,\delta}(n)}\)。消失阶界迫使轨道满秩。前 \(d\) 行行列式在 1 处消失至多 \(\delta m+O(1)\) 阶。因而到第 \(\delta m+O(1)\) 阶再加固定的 \(d\) 行即可在 1 处张成全空间。各行乘 \(Y(1)\) 后清掉同一公分母，所得整数均被 \(L!\) 整除。将比值的既约关系与其中 \(d-1\) 行组成非零整数行列式，用 \(Y(1)\) 换入常数列，得到
\[
 \log L!\le\log b_n+(d-1)(\log m!+5\delta m\log n)+O_{\lambda,\delta}(n).
\]
这里用到比值收敛，故分子至多为分母的常数倍。先令 \(\delta\downarrow0\)，再令 \(\lambda\uparrow1/10\)，得结论。

