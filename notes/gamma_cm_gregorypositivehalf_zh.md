# 正比例的素数长度上定号消去接近一半的分母层

给定 \(0<\delta<1/2,\ \eta>0\)。在每个充分大的 \((X,2X]\) 上有正比例的素数 p，存在质量 \(1\le L\le e^{\eta p}\)、消去对数且在负半轴严格定号的整系数 C，使 \(J=\lfloor\delta p\rfloor\) 时
\[
 D_{J+1}S\in\mathbb Z,\qquad
 0<L\gamma+S\le e^{-c_\delta p}.
\]
其中 \(\log D_{J+1}\le(1-\delta)p\log p+O(p)\)，由[相邻分母](gamma_cm_gregoryradix_zh.md)卷积中的 \(B_j\) 只用到 \(j\le p-J-2\) 及二项积分得到。与[半程构造](gamma_cm_gregoryhalflimit_zh.md)相比，此处给出具体的剩余公共分母，同时允许乘数变化。

## 累积乘数

取
\[
 L=b_0\prod_{r=1}^J \gcd(2^r-1,b_r).
\]
证明对任意固定 \(\rho>0\)，正比例的 p 满足 \(\log L<\rho p\)。由[首行估计](gamma_cm_gregoryfirstsize_zh.md)首因子对数为 \(o(p)\)。令 \(n=p-1\)，对奇素数 q 记 \(h_q=\operatorname{ord}_q(2)\)。若最后一个 q 倍数 \(i=q\lfloor n/q\rfloor\) 赋值为 1 且为[最高赋值](gamma_cm_gregoryhalf_zh.md)唯一最大位置，称为通常情形。此时 \(i\ge p/2>J\)，若 q 对后段乘积有贡献，必有 \(h_q\mid\lfloor n/q\rfloor\)。这是因为从每个 \(r\le J\) 往后，首个与 i 同余模 \(q-1\) 的位置已取得当前分母指数上界。

给定足够大的固定 T。先限制到 \(p\equiv-1\bmod F\)，其中 \(F=\prod_{q\le T}q^A\) 遍历素数 q。对所有奇 \(q\le T\)，取 A 充分大，使 \(q-1\mid F\)。由[固定素数的排除估计](gamma_cm_gregoryblock_zh.md)，在此级数内除至多四分之一比例的素数外，所有这些 q 都属通常情形，且 \(i=p+1-q\equiv-1\bmod(q-1)\)，故无贡献。这里在固定模数 F 上再加 q 的高次条件时，相对比例只取决于新增因子 \(q^{j-A}\)，所以同一证明适用于该 F。

## 较大素数的条件平均

以下概率均按该级数中的素数计，隐常数不依赖 T 或 F，起始 X 可依赖 F。称 q 为坏的，若它不属通常情形或 \(h_q\mid\lfloor n/q\rfloor\)，只计 \(T<q<p\)。由[最大分母指数上界](gamma_cm_gregoryhalf_zh.md)，每个坏 q 对 \((\log L-\log b_0)/p\) 的贡献至多 \(C\log q/q\)。对第二项 \(v_q(i)\le\log_q p\) 所需的不等式为 \((\log p)/p\ll(\log q)/q\)。

不属通常情形时，有某个 \(q^j\le2X,\ j\ge2\) 的倍数与 p 相距不超过 \(1+j(q-1)\)。若 \(q^j\le X^{1/3}\)，由 [Brun–Titchmarsh 不等式](https://encyclopediaofmath.org/wiki/Brun-Titchmarsh_theorem) 对模 \(Fq^j\) 求和，相对比例 \(O(jq^{1-j})\)。若 \(q^j>X^{1/3}\)，直接计整数给 \(O_F(j\log X\,q^{1-j})\)，这里 \(q^{j-1}>X^{1/6}\)，故后者按 \(\log q/q\) 加权总和为 \(o_F(1)\)。

若 \(q\le X^{1/6}\)，记 \(g=\gcd(F,h_q)\)。所需整除条件等价于
\(p\bmod qh_q\in\{1,\ldots,q-1\}\)，因为 \(p>q\)。与原级数相容的剩余类至多 \(2q/g\) 个。用同一素数上界，比例至多
\[
 O\left(\frac qg\frac{\varphi(F)}{\varphi(\operatorname{lcm}(F,qh_q))}\right)
 \ll 1/\varphi(h_q).
\]
最后一步用 \(\varphi(g)\le g\)。若 \(q>X^{1/6}\)，可能的 p 落在至多 \(2X/(qh_q)\) 个长度 q 的区间内，在各区间对模 F 用素数上界，得 \(O(1/h_q)\)。

故大素数的平均贡献至多
\[
 C\sum_{q>T}\frac{\log q}q(1/q+1/\varphi(h_q))+o_F(1).
\]
尾和趋零。事实上在 \([Y,2Y]\) 中阶小于 \(Y^{1/3}\) 的素数对数和为 \(O(Y^{2/3})\)，由 \(\prod_{l\le Y^{1/3}}(2^l-1)\) 得到，其余用 \(\varphi(h)\gg\sqrt h\) 即可。先取 T 使尾和充分小，再取 A 和 X。由 Markov 不等式及固定模数的素数定理得到正比例断言。

## 正性和实端

按[定号初段](gamma_cm_gregorypositiveearly_zh.md)起步，每行只用 \(t=2\)。先乘旧式以 \(\gcd(2^r-1,b_r)\)，再取 \(U_{r,2}\) 的非负倍数完成匹配，倍数小于 \(b_r\)。所有项同号。对 \(r\le p/100\)，取最接近 \(p/3\) 的奇数 a。对 \(i=1,2\)，在 \(s=(1-t)/t\) 下
\[
 t^p s^{ia-1}|1-(-s)^i|^r\le t^{p-i(a+r)+1}(1-t)^{ia-1}.
\]
额外因子 \(1-2X\) 至多再损失 i 次 t 和常数 2。因此二元熵给出的范数指数严格超过 \(1/2\)，足以吸收 \(\log b_r\le(1/2+o(1))p\)。

对其余行取最接近 \((1/2-\delta)p/2\) 的奇数 a。两个指数均为 \(\gg_\delta p\)，由[相邻比上界](gamma_cm_gregoryradix_zh.md)有 \(\log b_r=O(\sqrt p\log p+\log^2 p)\)。初值也有固定指数节省。于是取 \(\rho\) 小于所有净节省的一半及 \(\eta\)，即得断言。

[逐行核验](verify_gamma_gregorypositivehalf.py)在 \(\delta=2/5\) 时，直接取 1009 得 817 位二进制乘数，误差约 \(2.29\cdot10^{166}\)。筛掉奇素数出现最大位置并列或 \(2^i\equiv1\bmod q\) 的长度，取 587、733、809、1151、1489，所得乘数依次占 11、11、11、12、12 位。最后一组实端误差约 \(3.43\cdot10^{-98}\)，截断和既约分母仍占 8923 位。
