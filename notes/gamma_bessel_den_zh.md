# 正变分逼近的约分门槛

令 \(x=2^k\to\infty,\ n\ge 10x\)，取[双重节点](gamma_bessel_green_zh.md)的有理下界 \(L_n\)，置
\[
 Q_{n,k}=(k+1)L_n(x^2)-kL_n(4x^2).
\]
则一致有
\[
 Q_{n,k}-\gamma\sim (k+1)\pi e^{-4x}>0.
\]

事实上当 \(y=x,2x\)，在 \(g(t)=H(y^2t)+(h(t)-R(y^2))I(y^2t)\) 的展开中仅保留 \(j<n\)。其余的二范数由
\[
 C\sum_{j\ge n}(j+\log y+1)y^{2j}/(j!)^2
 \ll n(2e x/n)^{2n}
\]
控制，因为 \(h\in L^2\)，且 \(R(y^2)=O(\log y+1)\)。由变分比较，误差 \(R(y^2)-L_n(y^2)\ll x^4 n^2(2ex/n)^{4n}\) 对 \(n\ge10x\) 一致为 \(O(e^{-20x})\)。另一方面 \(I_0(2x)\sim e^{2x}/\sqrt{4\pi x}\)，\(K_0(2x)\sim e^{-2x}\sqrt{\pi/(4x)}\)，可由两者的实轴积分在零点作高斯估计。故比值为 \((\pi+o(1))e^{-4x}\)，得到结论。

## 分母

若存在无穷多个 \(k\)，相应 \(n\ge10x\) 满足 \(\operatorname{den}(Q_{n,k})\le e^{4x}/k^2\)，就会推出无理性。但每个充分大的固定 \(k\) 至多有一个不同的有理数值满足这一条件。因为所有 \(Q_{n,k}\) 都距同一个实数 \((k+1)R(x^2)-kR(4x^2)\) 至多 \(O(k e^{-20x})\)，而两个不同的这类小分母有理数距离至少为 \(k^4e^{-8x}\)。

按[整性公式](gamma_bessel_integer_zh.md)，可用的共同分母为
\[
 2\operatorname{lcm}(1,\ldots,n)D(x^2)D(4x^2).
\]
对重数 \(d\)，由合流 Cauchy 行列式得
\[
 D(0)=\frac{\det G}{\det C}
 =(n!)^{2d}\left(\prod_{i,j=1}^n\frac{i+j}{i+j-1}\right)^{d^2}
 =(n!)^{2d}\binom{2n}n^{d^2}.
\]
这是先对互异节点使用 Cauchy 行列式，再同时取差商极限。由于 \(C,G\) 正定，\(D(z)\ge D(0)\) 对 \(z\ge0\) 成立。故 \(d=2\) 时上述公分母的对数至少为 \(8n\log n-O(n)\)。成功需要实际分子消去其几乎全部主阶。
