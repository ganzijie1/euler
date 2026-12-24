# 一串分圆层允许在每个固定素数处指定极限

对任意 \(b_p\in\mathbb Z_p\)，可选递增有限素数集 \(S_n\) 覆盖全部素数及正整数 \(d_n\mid d_{n+1}\)，使同一列[跨层表达式](gamma_prevost_paths_zh.md)
\[
 T_{S_n}(d_n)\to\gamma\quad(\mathbb R),\qquad
 T_{S_n}^{(p)}(d_n)\to b_p\quad(\mathbb Q_p,\ \text{每个固定 }p).
\]
可指定 \(d_n=(\prod_{q\in S_n}q)^{m_n}\)，使每个正整数最终整除 \(d_n\)。

## 调整有限集

第 \(n\) 步从上一步素数集加上所有 \(p\le n\) 开始。对 \(p\ne q\) 令
\[
 c_p(q)=q\log_p(q)/(q-1)\in\mathbb Z_p.
\]
确实若 \(q-1\) 是单位则直接成立，否则用对数幂级数。对 \(p\le n\) 逐个加入新素数，使
\[
 -\sum_{q\in S_n,\ q\ne p} c_p(q)\equiv b_p\pmod {p^n}.
\]
为调整指定的 \(p\)，按中国剩余定理与 Dirichlet 算术级数素数定理取任意多个不同新素数 \(q\)，要求
\(q\equiv1\bmod p^{n+3}\)，而对其他 \(l\le n\) 要求 \(q\equiv-1\bmod l^{n+3}\)。于是 \(c_p(q)\equiv1\bmod p^n\)，且 \(c_l(q)\equiv0\bmod l^n\)。后式在 \(l=2\) 时分母损失一阶，仍有余量。因此为每个 \(p\) 至多加 \(p^n-1\) 个素数即可。

## 选择层高

固定该步的 \(S_n\)。让 \(m_n\) 是前一步指数及所有 \(\varphi(p^n)\)（\(p\le n\)）的公倍数，且 \(m_n\ge n+2\)。于是 \(d_n/p^{m_n}\equiv1\bmod p^n\)，故 \(\log_p d_n\equiv0\bmod p^n\)。先计算 \(T_p\)，其有理部分赋值至少 \(m_n+2\)。再作其他跨层算子，赋值至多损失
\(\sum_{q\in S_n,q\ne p}v_p(q-1)\)。取 \(m_n\) 足够大，余项仍为 \(0\bmod p^n\)。同时实端误差为 \(O_{S_n}(d_n^{-2})\)，可令其低于 \(1/n\)。这样就完成构造。

## 限制

若 \(S_n\) 从固定素数表每次只加一个素数，则对任意固定 \(p\)，上述修正和不会收敛，因为 \(q\equiv1\bmod p^3\) 的素数无穷多，每次这样的增量都是单位。分组方式会改变极限。这里实现的是逐处极限，未验证[固定直线判据](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)所需的共同算术呈示。

