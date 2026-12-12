# 固定实时间支撑的单侧滤波与对数损失

ising-03，Lacia。版本 1，2026-12-12 UTC。采用[推进平均 (1)、(4)](boost.md)、[局域模估计 (2)](modular.md)及所列候选输入。记 $\phi=\mathcal R_H$，$H$ 为平移不变的三次标量响应，或[自旋二对照](spin.md)之一。内积右线性，$D$ 是零时面的非负时间生成元，$\Omega$ 为真空。下文的滤波构造只用一元多项式和谱演算。

## 结论

任意整数 $N\ge1$，$n\ge2$，半径 $r$ 的开菱形及其中的任一有界局域算子 $B$ 满足

$$
 \boxed{\quad
 |\phi(B)|\le C_N C_H (nr)^3
       \left(\|(1+nrD)^{-N}B\Omega\|+e^{-n}\|B^*\Omega\|\right).
 \quad}                                                            \tag{1}
$$

在局域 Tomita 图闭包中仍成立。即若 $B_i\Omega\to z,\ B_i^*\Omega\to z^\sharp$，则 $\phi(B_i)$ 收敛到只依赖 $z,z^\sharp$ 的值，记为 $\phi(z)$，并可在 (1) 中换成该向量对。局域模估计给出此延拓的连续性。不同半径都可实现时，由较小菱形包含在较大菱形内且图闭包相容，数值一致。

特别地，固定 $z$ 时，

* 若 $\|e^{-tD}z\|=o(t^{-3})$ 于 $t\to\infty$，则 $\phi(z)=0$。
* 若 $\|e^{-tD}z\|\le A t^{-3}$ 且 $\phi(z)\ne0$，则有 $0<c<C$ 使所有充分大的实数 $t$ 满足
$$
          \boxed{\quad\|\mathbf1_{[c/t,C/t]}(D)z\|
                                       \ge c\,t^{-3}.\quad}         \tag{2}
$$
* 在第二项前提下，不能把[推进平均 (1)](boost.md)中的三次对数改成低于三的幂，即使常数可依赖于固定的 $X,H$ 和一个固定的放大菱形。

因而对已知低能三次上盖的局域向量，只要沿任一趋于无穷的时间序列有 $t^3\|e^{-tD}z\|\to0$，即可断言响应为零。一般局域向量没有在此获得低能三次上盖。

## 实时间滤波函数

记 $T_n(\cos\theta)=\cos(n\theta)$，定义

$$
 P_n(y)=\frac{1-T_n(y)}{n^2(1-y)},\qquad
 q_n(x)=P_n(1-x/n)^N
             \left(\frac{\sin(x/n)}{x/n}\right)^{8Nn}.
$$

可去奇点处按连续性取值。$P_n$ 是次数 $n-1$ 的多项式，$P_n(1)=1$。存在仅依赖 $N$ 的常数，使

$$
 \begin{gathered}
 q_n(x)=\int_{-8N}^{8N} f_n(t)e^{itx}\,dt,\qquad
    f_n\in L^1,\qquad \int f_n=1,\\
 |q_n(x)|\le C_N(1+nx)^{-N}\quad(x\ge0),\qquad
 |q_n(x)|\le e^{C_Nn}\quad(x\le0).                                 \tag{3}
 \end{gathered}
$$

支撑断言来自 $8Nn$ 份 $[-1/n,1/n]$ 均匀概率的卷积。乘多项式相当于至多 $N(n-1)$ 阶分布导数，每阶可放到不同的一份均匀概率上，变成有限有号测度，余下至少一份仍有一次密度。因此 $f_n$ 存在，可为复值，积分为 $q_n(0)=1$。

对 $0\le x\le 2n$，写 $1-x/n=\cos\theta$。$P_n$ 等于 $\sin^2(n\theta/2)/(n\sin(\theta/2))^2$，故至多 $\min(1,2/(nx))$。对 $x\ge2n$，令 $u=x/n\ge2$，则 $|T_n(1-u)|\le(2u)^n$，故 $|P_n(1-u)|\le(2u)^n$。并入正弦因子后，$|q_n(x)|\le (2u^{-7})^{Nn}$，由 $u\ge2$ 即得 (3) 的正半轴界。对 $x<0$，$u=|x|/n$。在 $u\le1$ 上由多项式的递推式或 $T_n'$ 的显式公式得 $|P_n(1+u)|\le C^n$。例如 $T_n'(y)=n\,\sinh(nv)/\sinh v$，$y=\cosh v$，比值至多 $n e^{(n-1)v}$。当 $u\ge1$ 时用 $|T_n(1+u)|\le(4u)^n$ 及正弦因子的 $u^{-8Nn}$ 即可。

## 代入对数界

写 $\tau_t(B)=e^{itD}B e^{-itD}$，取

$$
                      B_n=\int f_n(t)\tau_{rt}(B)\,dt .
$$

它在半径 $(1+8N)r$ 的菱形中。$\phi$ 局域正规且在实时间平移下不变，故 $\phi(B_n)=\phi(B)$。同时

$$
    a_n=\|B_n\Omega\|\le C_N\|(1+nrD)^{-N}B\Omega\|,\qquad
    b_n=\|B_n^*\Omega\|\le e^{C_N n}\|B^*\Omega\|.
$$

第二个频率乘子是 $\overline{q_n(-rD)}$。在[推进稿最后一式](boost.md#同一支撑内控制两个真空向量)使用 $M=C'_N n$，使 $e^{-M/2}b_n\le e^{-n}\|B^*\Omega\|$。在代入 $M$ 前该式对每个 $M\ge M_0$ 成立，因此没有小分母 $a_n$。再用 $\sqrt{a(a+d)}\le a+d$ 得 (1)。固定 $n$ 后上述两乘子有界，故全部结论传至局域 Tomita 图闭包。

## 少一幂与同阶下盖

令 $\mu_z(J)=\|\mathbf1_J(D)z\|^2$，则

$$
             \mu_z([0,\lambda])^{1/2}
                              \le e\|e^{-D/\lambda}z\| .
$$

若为 $o(\lambda^3)$，则可先用 $C\lambda^3$ 控制所有 $\lambda>0$，大 $\lambda$ 处只用 $\|z\|$。对 $\lambda\le1/(nr)$ 和每个 $2^j/(nr)\le\lambda\le2^{j+1}/(nr)$ 分段，$N>3$ 时

$$
   (nr)^6\int (1+nr\lambda)^{-2N}\,d\mu_z(\lambda)
                           \longrightarrow0
$$

由几何级数上盖及逐段趋零得出。代入 (1) 即证第一项。若只有三次上盖，$nr\lambda<\varepsilon$ 的贡献至多 $C A^2\varepsilon^6$，$nr\lambda>K\ge1$ 的贡献至多 $C_N A^2 K^{6-2N}$。固定 $N>3$，若 $\phi(z)\ne0$，(1) 迫使中间带在所有充分大的 $n$ 有一致正下盖。把任意大实数 $t$ 夹在 $nr$ 与 $(n+1)r$ 之间，调整常数即得 (2)。

最后设推进稿的对数指数可改成 $p<3$，可设 $0\le p<3$。它可传到同一局域图闭包，因 $a[1+\log_+(b/a)]^p$ 在 $a=0$ 处连续延拓为零。对上述滤波向量有 $a_n\le C n^{-3}$ 及 $b_n\le C e^{C_N n}$。于是

$$
      a_n[1+\log_+(b_n/a_n)]^p
         \le C_p\big(a_n n^p+a_n[1+\log_+(1/a_n)]^p\big)\to0 .
$$

这与 $\phi(z)$ 在滤波后不变且非零矛盾。故具有三次上盖并与 $H$ 非零配对的任一向量，都使对数指数三成为最小的统一指数。该向量的存在是这里的前提。应力迹的应用见[迹配对](stress.md)。
