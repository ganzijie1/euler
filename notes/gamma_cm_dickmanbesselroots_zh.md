# 贝塞尔截断的公因子与重根

记[截断和](gamma_cm_dickmanharmonicrec_zh.md)之比为 \(r_m(x)=S_m(x)/I_m(x)\)，x 是正整数。设
\[
 A_m=(m!)^2 I_m(x),\qquad R_m=A_m(H_m-r_m(x)).
\]
则 \(A_0=1,R_0=0\)，而
\[
 A_m=m^2A_{m-1}+x^m,\qquad R_m=m^2R_{m-1}+m A_{m-1}.
\]
故两者均为整数。若 \(g_m=\gcd(A_m,R_m)\)，则
\(A_m/g_m\) 是 \(H_m-r_m(x)\) 的最简分母。它与 \(r_m(x)\) 的最简分母各自整除另一个乘以 \(\operatorname{lcm}(1,\ldots,m)\)。

## 素数幂检验

取奇素数 \(p\nmid x\)。用下降阶乘定义
\[
 F_b(z)=\sum_{j=0}^b x^{-j}\big(z(z-1)\cdots(z-j+1)\big)^2.
\]
当 \(b\ge m\)，有 \(F_b(m)=A_m/x^m,\ F_b'(m)/2=R_m/x^m\)，因为超过 m 的项有二重零点。模 p 时可统一取 \(b=p-1\)，更长的乘积含 p 的倍数，求导后仍至少保留一个完整乘积。故 \(p\mid g_m\) 等价于 \(m\bmod p\) 是 \(F_{p-1}\) 的重根。

设此根为 \(0\le a<p\)，对 \(m\equiv a\pmod p\) 取 \(b\ge m\)。一次展开得
\[
 A_m/x^m\equiv A_a/x^a\pmod {p^2}.
\]
若 \(p^2\nmid A_a\)，则整条剩余类都恰好约掉一次 p。此结论不需要检查更高导数。

[复算](verify_gamma_dickmanbesselroots.py)遍历小于 4000 的所有合格奇素数及全部剩余类。下表列出所有重根和检验余数。

| x | p | a | \(A_a/p\bmod p\) | \(R_a/p\bmod p\) |
|---|---|---|---|---|
| 1 | 229 | 187 | 44 | 183 |
| 4 | 53 | 18 | 12 | 42 |
| 9 | 41 | 27 | 32 | 29 |

另两个参数 16、64 在同一范围无重根。程序还核对每个参数前 50 阶截断比。没有对更大素数的数量或大小作推断。
