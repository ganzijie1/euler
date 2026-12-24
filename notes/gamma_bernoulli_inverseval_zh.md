# 四个小素数已经阻止五节点逆差分逼近

对[逆差分逼近](gamma_bernoulli_inverse_zh.md)中的 \(R_b,\ m=210^b\)，有
\[
 \log\operatorname{den}(R_b)\ge
 (2\log2+\log3+\tfrac12\log5+\tfrac13\log7)m-O(\log m).
\]
系数约为 \(3.94\)，大于误差指数 \(3\log3\)。因此清最简分母后，严格为正的误差趋于无穷。

## 逆级数的赋值

设 \(\lambda_p=2/(p-1)\)。则
\[
 v_p(a_k)\ge-\lambda_p k,
\]
当 \(p=2\) 或 \(p\) 为奇素数且 \((p-1)/2\mid k\) 时取等号。事实上 \(a_k\) 是把 \(k\) 写为有序正整数和后，将各部分对应的 \(B_j^*\) 相乘再求和。奇素数由[公分母](gamma_bernoulli_newtonlog_zh.md)知
\[
 -v_p(B_j^*)\le\lfloor\log_p(2j+1)\rfloor\le 2j/(p-1).
\]
取等仅在 \(2j+1=p\) 成立，因为 \(p^a-1>a(p-1)\) 对 \(a>1\) 成立。对 2 有 \(-v_2(B_j^*)\le1+\lfloor\log_2(2j+1)\rfloor\)，仅 \(j=1\) 可达 \(2j\)。因此等号情形只有一个分拆达到最低赋值。

## 末项唯一

对 \(p=2,3,5,7\)，\(m\) 满足上述等号条件。对五个节点和所有 \(1\le k\le m\)，\(v_p(U_k(n))=O(\log m)\)，因为分母是两段长 \(k\) 的连续整数乘积，逐个素数幂计数各差至多常数。因而 \(T_m(2m)\) 中距末项超过 \(C\log m\) 的项在充分大的固定 \(C\) 下均不可能达到末项赋值。

写 \(1\le j\le C\log m\)，则
\[
 \frac{U_{m-j}(2m)}{U_m(2m)}
 =\frac{\prod_{i=1}^j(m+i)\prod_{i=0}^{j-1}(3m-i)}
 {\prod_{i=1}^{2j}(2m-i)}.
\]
因 \(p^b\mid m,\ p^b>2j\)，该比值的赋值为
\[
 v_p(3m)-v_p\left(j\binom{2j}j\right)=b-O(\log(j+1))>0.
\]
所以末项在本节点唯一最低。其余四个节点截到 \(m-\lfloor\sqrt m\rfloor\)，赋值至少高出 \(\lambda_p\lfloor\sqrt m\rfloor-O(\log m)\)。调和项赋值也不低于 \(-O(\log m)\)，而外部整数权重只改变 \(O(\log(b+1))\)。故 \(v_p(R_b)=-\lambda_p m+O(\log m)\)，相加即得结论。
