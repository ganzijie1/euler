# 增加次数后取值格的指数

固定有理 \(c\)，令 \(Y=(1,U,V)^t\) 如[临界次数](gamma_hp_critical_prime_zh.md)。写
\[
 \mathcal F_s=\bigoplus_{i=0}^s i!\mathbb Z z^i,\quad
 K_m=\{p\in\mathcal F_m^3:pY=0\},\quad
 E=\{b\in\mathbb Z^3:bY(1)=0\}.
\]
令 \(I_m=[E:K_m(1)]\)。则取 \(m=\lceil n/2+n/\sqrt{\log n}\rceil\) 时有
\[
 \log I_m=O_c(n\sqrt{\log n}).
\]
特别地，任意整数取值关系乘一个统一的 \((n!)^{o(1)}\) 倍数后可以提升成带阶乘整除的多项式恒等关系。这里不控制提升后系数的实绝对值。

## 两个相邻的整格

以下限定 \(\lfloor n/2\rfloor\le s\le n\)，统一取
\(D=\operatorname{den}(c)\operatorname{lcm}(1,\ldots,2n+1)^2\)。
由卷积公式，
\[
 M_s:\mathcal F_s^3\longrightarrow\mathcal F_{n+s},\qquad p\longmapsto D pY
\]
为整数矩阵，元素绝对值为 \(e^{O_c(n)}\) 以内。由[两个关系基次数](gamma_hp_critical_zh.md)，核维数为 \(2s+2-n\)，故满行秩。确实两条基的最高次系数向量独立，由叉积的次数为 \(n\) 可见。因此计算次数至多 \(s\) 的核时，两个基向量的倍式次数分别不超过 \(s-\lfloor n/2\rfloor,s-\lceil n/2\rceil\)。令 \(\Delta_s\) 为像的指数，任一非零满行秩子式给出 \(0\le\log\Delta_s=O_c(n^2)\)。

对 \(s>\lfloor n/2\rfloor\)，把定义域和陪域均限制到在 1 取值为零的元素。由尾和给出的多项式除法，
\[
 \ker(\mathcal F_s\xrightarrow{\mathrm{ev}_1}\mathbb Z)
 =(z-1)\mathcal F'_{s-1},\qquad
 \mathcal F'_{s-1}=\bigoplus_{i=0}^{s-1}(i+1)!\mathbb Z z^i.
\]
因此限制映射的像指数 \(\Delta'_s\) 满足
\[
 \Delta'_s\le\Delta_{s-1}\frac{(s!)^3}{(n+s)!}.
\]
因为除去 \(z-1\) 后，定义域相对原格缩小的指数为 \((s!)^3\)，像缩小的指数至多如此，陪域则缩小了 \((n+s)!\) 倍。
## 取值与相消

令 \(g\) 为 \(DY(1)\) 三坐标的最大公因数，故 \(g\le D\)。由陪域对 1 取值，得精确公式
\[
 I_s\Delta_s=g\Delta'_s.
\]
事实上 \(M_s\) 的像在 1 处的值域为 \(g\mathbb Z\)。像中在 1 处消失的元素，模去定义域本身在 1 消失的元素所给的像，所得商群与 \(E/K_s(1)\) 同构。具体映射把 \(M_s(p)\) 送至 \(p(1)\bmod K_s(1)\)，由常数行可知满射，核由减去一个同值的恒等关系得到。这就给出上述公式。

设 \(s_0=\lfloor n/2\rfloor,\ h=m-s_0\)。因 \(I_s\) 不增，求和得
\[
 h\log I_m\le\log\Delta_{s_0}-\log\Delta_m+
 \sum_{s=s_0+1}^m\big(\log g+3\log(s!)-\log((n+s)!)\big)
 \le O_c(n^2+nh+h^2\log n).
\]
取 \(h\asymp n/\sqrt{\log n}\) 即得所述上界。

这里控制的是所有整数解在取值处生成的格。如果只看归一化系数小的解，它们的取值格可能更稀疏，甚至可能只有一个方向。
[整数矩阵核验](verify_gamma_hp_eval_index.py)对 \(6\le n\le16\) 的 63 个相邻次数检查公式和整除性，取 \(c=577/1000\)。例如 \(n=16\) 时 \(s=9,\ldots,16\) 的指数二进制位数依次为 17、10、10、10、10、10、10、3。
