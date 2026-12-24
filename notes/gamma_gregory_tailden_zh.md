# Gregory 尾矩的共同分母至线性误差

设 \(J_n\) 是 \(g_1/1,\ldots,g_n/n\) 的最简分母的最小公倍数。则
\[
 \log J_n=\log(n!)+\vartheta(n)+O(\sqrt n\log n)=n\log n+o(n).
\]
若 \(\gamma\) 有理，[尾和](gamma_gregory_globalrigid_zh.md) \(T_0,\ldots,T_n\) 的共同分母在充分大的 n 就恰为 \(J_n\)。事实上这些尾和生成的加法群由 \(\gamma\) 与全部相邻差生成，且每个固定分母最终都整除 \(J_n\)。

## 大素数

若 \(\sqrt n<p\le n\)，令 \(b=\lfloor n/p\rfloor\)。则
\[
 v_p(J_n)=b+1+\mathbf1_{b=p-1}.
\]
当 \(1\le b\le p-2\) 时，非 p 倍数的指标有 \(\lfloor j/(p-1)\rfloor\le b+1\)，而 p 倍数至多 bp，相应上界为 b，再计入除以 j 的一个 p。为证明达到下界，取 \(j=bp\)，置 \(A(X)=-\log(1-X)/X\)。倒数级数的 j 次项要达到赋值 \(-b\)，在几何展开中需使用 b 次 \(X^{p-1}/p\)。其他 p 分母项的次数至少 \(2p-1\)，代价超出余下的 b 次。故
\[
 -p^b g_{bp}\equiv(-1)^b[X^b]A(X)^{-b-1}
 =1/b!\pmod p .
\]
最后等式由留数换元 \(Y=-\log(1-X)\)，\(dX=e^{-Y}dY\) 得到。若 \(b=p-1\)，则 \(j=p(p-1)\) 由[整除公式](gamma_gregory_globalrigid_zh.md)贡献 \(p+1\)，其他指标至多有该指数。这一边界只可能有一个素数。

## 小素数

若 \(p\le\sqrt n\)，有
\[
 \lfloor n/(p-1)\rfloor\le v_p(J_n)\le\lfloor n/(p-1)\rfloor+\lfloor\log_p n\rfloor.
\]
故与 \(v_p(n!)\) 的差为 \(O(\log_p n)\)。对所有小素数累加给出所需误差。唯一可能的大于 n 的素数 \(n+1\) 至多另引入 \(\log(n+1)\)。

[分数递推核验](check_gamma_gregory_tailden.py)在 \(n\le384\) 上检查原系数共同分母、增量的整除界与 14106 组大素数公式，均通过。
