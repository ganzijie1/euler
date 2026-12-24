# 阶乘塔中投影相容的最小平方和

使用[阶乘塔](gamma_cm_kroneckerfactorial_zh.md)上的正代表。令 \(c_m\) 取整数，在 1 处为零，奇延拓后满足
\[
 c_m(h)=\sum_{a\equiv h\bmod m!}c_{m+1}(a)
\]
（右侧只取模 \((m+1)!\) 的单位）。设
\[
 X_m=\sum_h c_m(h)W_{m!}(h)\longrightarrow y,\quad
 B_m=\sum_h c_m(h)^2 .
\]
对 \(0\le y\le1\)，有精确下确界，且可以达到
\[
 \boxed{\quad \min\limsup_m \frac{\log m}{m}B_m=2e y.\quad}
\]
这是关于有限实数和的命题，不需要指数导子假设。

## 下界

若左侧给定序列的上极限小于 \(C\)，则最终 \(B_m\le Cm/\log m\)。由二范数估计和整数性，对固定 \(A>1\)
\[
 y\le\sum_{m<\ell\le Am,\ \ell\ {\rm prime}} |c_m(\ell)|\frac{\log\ell}{\ell}
 +O_C(1/A)+o_A(1).
\]
对尾部也可以直接用 \(\sum|c_m|\le B_m\) 和 \((\log t)/t\) 递减。

固定大的 \(M\)，在 \(M\le m\le M^2\) 上求和，令 \(m_0=\lfloor\sqrt M\rfloor\)。所有涉及的素数 \(\ell\) 在第 \(m_0\) 层都是互不相同的正代表，因为 \(m_0!>2AM^2\)。对每个 \(\ell\) 记录数值 \(|c_m(\ell)|\) 在所考虑区间内的历史最大值，每增加 1 记一个单位，其首次出现层为 \(v\)。只记录 \(m<\ell\le Am\) 的位置。令 \(F(t)\) 是截至 \(t\) 层记录的单位数。则
\[
 2F(t)\le B_t+B_{m_0}.
\]
事实上在每个 \(\ell\) 对应的第 \(m_0\) 层剩余类中，所有后代的系数和固定为 \(c_{m_0}(\ell)\)。若某一层历史最大值为 \(b\)，该层后代的绝对值和至少为 \(2b-|c_{m_0}(\ell)|\)，且在以后各层不减。不同素数的类互不相交，即使忽略正负号也如此。合并即得。

以 \(1/m\) 为权，一个单位至多贡献
\[
 \frac{\log\ell}{\ell}\sum_{v\le m<\ell}\frac1m
 \le (1/e+o_A(1))\frac{\log v}{v},
\]
因为 \(1<\ell/v\le A\)，且 \(\log t/t\le1/e\)。用 \(F(t)\le Ct/(2\log t)+O_C(\sqrt M)\) 分部求和，有
\[
 \sum_{M\le v\le M^2}\frac{\log v}{v}\Delta F(v)
 \le (C/2+o(1))\log M .
\]
故 \(y\le C/(2e)+O_C(1/A)\)，先让 \(A\) 增大，再让 \(C\) 趋向上极限。
## 达到下界

取相对密度为 \(y\) 的素数子集 \(\mathcal P\)，比如第 \(j\) 个素数是否取入由 \(\lfloor jy\rfloor-\lfloor(j-1)y\rfloor\) 决定。忽略有限多个小素数。对各 \(\ell\in\mathcal P\)，从 \(v=\lceil\ell/e\rceil\) 层起增加两个系数。其一是正代表 \(\ell\) 处的 1，保持到第 \(\ell-1\) 层。其二是系数 \(-1\)，在第 \(v\) 层选择与 \(\ell\) 同余模 \((v-1)!\) 的另一个单位提升。两者在先前层投影相消。

从第 \(\ell\) 层起第一个系数也改为选择单位提升。所有不再需要保持原下标的提升在第 \(m\) 层都选取代表在 \([m!/4,m!/2)\) 内。事实上从一个带符号的上层代表 \(a\) 出发，候选 \(a+j(m-1)!\) 在这个区间内有至少 \(m/4-1\) 个。只有 \(m\) 为素数时会多出一个互素条件，至多排除一个。新入选的素数投影到父层的小代表彼此不同，且与旧的大代表分离，所以所有系数均为 \(\pm1\) 或 0，互不冲突。

于是 \(B_m=2\#\{\ell\in\mathcal P:\ell\le em\}+O(1)\sim 2ey\,m/\log m\)（\(y=0\) 取零列）。大代表在主项中的贡献趋于零，余项由二范数估计为 \(O(1/\sqrt{\log m})\)。剩下
\[
 X_m=\sum_{m<\ell\le em,\ \ell\in\mathcal P}\frac{\log\ell}{\ell}+o(1)\to y
\]
由素数定理及分部求和得到。
 
在[导子假设](gamma_cm_dirichlet_zh.md)下，取 \(y=\gamma\) 时以上导数几乎处处及在所有有限 \(L^r\) 中趋零。而 \(W_{m!}(1)\to\gamma\) 的导数几乎处处趋于 1。给定 \(y\) 的密度选择只是存在性证明，不从中推出 \(y\) 的无理性。

