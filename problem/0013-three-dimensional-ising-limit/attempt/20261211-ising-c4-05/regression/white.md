# 归一化后的非线性余量有常数平均谱

**候选条件证明。** 在[每档斜率稿](balance.md)的 C 失败分支中使用该稿指定的测度 $\mu$。另用[迹上盖 (1)–(2)](trace.md)及 t13v [逐槽谱 (1)–(3)](../../20261211-ising-kac-fold/generator/spectrum.md)。$X$ 以轴距一二点归一。$c_X$ 是真面磁谱密度，$n_X$ 是 $N_X=(1-\Pi_X)V_X$ 的谱密度。两者均按 $d^2p/(2\pi)^2$ 积分。$v_X=1+(p\cdot\nabla\log c_X)/2$，$j_X$ 为[角向量 $J_2$ 的密度](balance.md#定频版)。

## 无穷测度的有限积分

存在一个与 $p$ 无关的常数 $0<\lambda<\infty$，使几乎每个 $p\ne0$ 上
$$
 \boxed{\qquad
  \int\frac{n_X(p)}{c_X(p)}\,d\mu(X)=\lambda,\qquad
  \int\left(\frac{j_X(p)}{c_X(p)}
                  -v_X(p)(1-v_X(p))\right)d\mu(X)=-2\lambda .
 \qquad} \tag{1}
$$
两式绝对可积。对任意固定非零实 Schwartz 窗 $f$，以及几乎每个固定 $p$，[每档斜率稿 (1)、(6)](balance.md) 的所有区间积分均有限。正测度区域的结论现在是严格负有限数。

证明时令 $a(X)$ 为[迹上盖 (1)](trace.md)可用的统一有界数。若 $\mu$ 有限，可取共同常数。若 $\mu$ 总质量无穷，按[每档稿 (4) 的证明](balance.md#从分离点传至真面谱)可取 $C H(X)$，其中 $\rho$ 任取充分小正数。因此某个 $r_*<1$ 满足
$$
            \int a(X)^{r_*}\,d\mu(X)<\infty,\qquad
            \int(a(X)+a(X)^2)\,d\mu(X)<\infty .
$$
[迹上盖 (2)](trace.md)给 $\int D_f\,d\mu<\infty$，因 $F_f$ 在实际切线紧集有正下界。代回每档斜率稿 (2) 即得固定窗的断言。对 $p$ 的任一避零紧环带，取 Fourier 变换在其上恒一的实 Schwartz 窗，则
$$
       \int \|N_X(f)\|_2^2\,d\mu(X)\le C_f\int a(X)^2\,d\mu(X).
$$
$c_X$ 在该环带有统一正下界，故 $m(p)=\int (n_X(p)/c_X(p))d\mu(X)$ 局部可积。联合可测性见每档斜率稿 (6) 之后。

按逐槽伸缩和磁线性闭张成的协变性，有
$$
   n_{\sigma_s X}(p)=\frac{e^{-2s}}{K_X(e^s)}n_X(e^{-s}p),\qquad
   c_{\sigma_s X}(p)=\frac{e^{-2s}}{K_X(e^s)}c_X(e^{-s}p)
$$
作为密度等式。第一式也可先在窗上用逐槽配对的唯一性，再对 $\Pi_X$ 取正交投影。由 $\mu$ 不变，径向局部可积函数 $m$ 在全部正倍率下不变，故为常数。具体地令 $|p|=e^u$，所得局部可积函数的分布导数为零。常数有限，由[逐槽谱判据](../../20261211-ising-kac-fold/generator/spectrum.md)和 Fubini 严格正。这给 (1) 首式。第二式及绝对可积性由每档斜率稿 (5)–(6) 和 $\int |(p\cdot\nabla)v_X(p)|\,d\mu<\infty$ 得出。

## 以二点谱归一的窗口

对实 $f$ 且 $\widehat f$ 光滑、紧支、避零，写
$$
     W_X f=\mathcal F^{-1}(\widehat f/\sqrt{c_X}),\qquad
     Y_X(f)=\xi_X(W_X f),\qquad
     R_X(f)=N_X(W_X f).
$$
则
$$
 \boxed{\begin{aligned}
   E_X[Y_X(f)Y_X(g)]&=\langle f,g\rangle_{L^2},\qquad
   E_X[R_X(f)Y_X(g)]=0,\\
   \int E_X[R_X(f)R_X(g)]\,d\mu(X)
                              &=\lambda\langle f,g\rangle_{L^2}.
 \end{aligned}}\tag{2}
$$
末式由 (1) 极化，按二次连续性可延至 $f,g\in L^2$，此时 $R$ 只保证在联合的二次空间定义。式 (2) 不含独立性或高斯性。

对任意有限组上述避零窗，任取一阶导数有界的 $C^1$ 函数 $\Psi$，记 $G(X)=E_X\Psi((Y_X(f_i))_i)$。有
$$
 \begin{aligned}
        \dot G(X)&=-\sum_i E_X[R_X(f_i)\partial_i\Psi],\\
        \int|\dot G(X)|^2\,d\mu(X)
             &\le\lambda\left(\sum_i\|f_i\|_2
                                    \|\partial_i\Psi\|_\infty\right)^2 .
 \end{aligned}\tag{3}
$$
确实 $Y_{\sigma_s X}(f)$ 同律于 $Y_X(f^{[s]})$，其中 $\widehat{f^{[s]}}(p)=e^s\widehat f(e^sp)$，有限组共同变换。其零时导数在 $\xi_X$ 上的频窗为
$$
 \frac{(1+p\cdot\nabla)\widehat f}{\sqrt{c_X}}
          =(p\cdot\nabla+v_X)\frac{\widehat f}{\sqrt{c_X}} .
$$
空间微分部分由[逐槽恒等式 (3)](../../20261211-ising-kac-fold/generator/velocity.md)在期望中改为 $-V_X$，乘子部分正是 $\Pi_X V_X$，证明首式。逐槽恒等式从多项式到指数用磁指数矩和二次 Cauchy，再用 Fourier 反演及平滑截断得上述测试。末式用 (2) 及 Minkowski。第一式的右边也在 $L^1(\mu)$ 中，因为 $W_X f_i$ 在 Schwartz 拓扑一致有界，且 $\|N_X(W_X f_i)\|_2\lesssim_{f_i}a(X)$。

## 同一尺度的两种比较

设仍是上述避零窗，$f\ne0$。令 $d\omega=|\widehat f(p)|^2d^2p/((2\pi)^2\|f\|_2^2)$。则
$$
    \int D_{W_X f}(X)\,d\mu(X)
          =\lambda+\int\operatorname{Var}_\omega(v_X)\,d\mu(X).
 \tag{4}
$$
这是磁线性投影及 (1) 的直接分解，左侧按迹上盖有穷。另一方面
$$
     \int Q_{W_X f}(X)\,d\mu(X)
          =-2\lambda-\int\operatorname{Var}_\omega(v_X)\,d\mu(X).
 \tag{5}
$$
这里 $Q$ 用[每档稿](balance.md)的定义。对 $W_X f$，$\eta$ 是 $\int v_X\,d\omega$，代入 (1) 即得 (5)。换序对 $L_p v_X$ 用每档稿紧环带上的共同上盖，对 $n_X/c_X$ 用非负性。由于窗本身随 $X$ 变化，若在此直接套用固定窗的 (1)，方差项会多一倍。

式 (1)–(5) 给出待排除的有限强度。尚未从 $R_X$ 的几何来源排除 (2) 中的严格正 $\lambda$。

## 弱交换差在平均后必有长程项

再用 t13v [弱交换稿 (4)](../../20261211-ising-kac-fold/generator/commutator.md)。记 $Z_X(p)=n_X(p)-c_X(p)L_pv_X(p)/2$ 为角向稿 $Z_f$ 的谱密度，$L_p=p\cdot\nabla_p$。在位置差 $r=y-x$ 的约定下，弱交换差 $\mathcal C_{a,X}(f,g)$ 的核为 $2r_a\mathcal F^{-1}Z_X(r)$。Fourier 变换取负号指数。则存在
$$
 \kappa=\int (1-v_X(p))\frac{n_X(p)}{c_X(p)}\,d\mu(X)
                    \quad\text{几乎处处与 }p\text{ 无关},
            \qquad 0<\kappa<\lambda/2 ,
$$
使对任意实 Schwartz 窗 $f,g$，
$$
 \boxed{\quad
   \int \mathcal C_{a,X}(W_X f,W_X g)\,d\mu(X)
       =\frac{2\kappa}{\pi}\iint f(x)g(y)
                              \frac{y_a-x_a}{|y-x|^2}\,d^2x\,d^2y .
 \quad} \tag{6}
$$
若 $\widehat f,\widehat g$ 并非紧支避零，左边用**两窗先共用一个避零紧支频率截断再取极限**定义。这里没有断言未截断窗上的特殊共形导子在二次空间存在。

先在避零紧环带上计算。$\kappa$ 的常数性同 (1)，用 $v_{\sigma_sX}(p)=v_X(e^{-s}p)$。严格界由磁质量谱给 $1/2<v_X(p)<1$，因为 $v_X=1-E_p[b]/2$，其中 $b$ 为[角向稿 (3)](angular.md)的乘子，$E_p$ 是定动量按 $d\rho(m)/(2\sqrt{m^2+|p|^2})$ 归一后的平均。严格滑动幂排除纯零质量。按[每档斜率稿 (3)](balance.md)对 $v_X(p)$ 和 $(1-v_X(p))^2$ 作沿流微分，
$$
       \int \frac{Z_X}{c_X}\,d\mu=\lambda,\qquad
       \int (1-v_X)\frac{Z_X}{c_X}\,d\mu=\kappa .
$$
由此在分布意义下
$$
 \begin{aligned}
   \int\frac{2i\partial_{p_a}Z_X}{c_X}\,d\mu
    &=2i\partial_{p_a}\int\frac{Z_X}{c_X}\,d\mu
             +2i\int\frac{Z_X}{c_X}\partial_{p_a}\log c_X\,d\mu\\
    &=-4i\kappa\,\frac{p_a}{|p|^2}.
 \end{aligned} \tag{7}
$$
导数是在除以 $c_X$ 之前取的。两窗经 $W_X$ 换元恰在谱配对中乘 $1/c_X$，这里没有对非线性谱密度假设普通可微性。

核对截断。由 (1) 及 $\int |L_pv_X|d\mu$ 有限且按不变性与 $p\ne0$ 无关，有 $\int |Z_X|/c_X\,d\mu\le C$ 几乎处处。若 $q(p)=\widehat f(p)\widehat g(-p)$，则 (7) 左边作为配对的 $L^1(\mu)$ 范数受
$$
               C\int_{\mathbb R^2}
                   \big(|\nabla q(p)|+|q(p)|/|p|\big)\,d^2p
$$
上盖。把 $q$ 换为两窗共用截断后得到的乘积时，内半径 $\epsilon$ 附近来自截断一阶导数的费用为 $O(\epsilon)$，外半径趋无穷的费用按 Schwartz 速降。故在 $L^1(\mu)$ 中有唯一的这一截断极限。(7) 右侧在原点局部可积，故没有点质量。由 $\Delta\log|r|=2\pi\delta_0$ 和 $\nabla\log|r|=r/|r|^2$，或直接对径向高斯积分，逆变换即得 (6)。这里 $\nabla\log|r|$ 为负一次齐次分布，其 Fourier 变换同为负一次，避零公式决定全部分布。

特别
$$
        \sum_{a=1}^2\int
           \mathcal C_{a,X}(W_X f,W_X(x_a f))\,d\mu(X)
                       =\frac{\kappa}{\pi}\left(\int f\right)^2 .
 \tag{8}
$$
由 (6) 交换 $x,y$ 并平均即可。若只测试避开零动量的 $f$，(8) 右端恒零，即使 (6) 的两窗核仍非零。$W_X(x_a f)$ 与 $x_a W_X f$ 不能交换。要据 (6) 排除失败分支，仍须在真实模型上独立排除这项一次逆距离的平均配对。
