# 单纤维的双位置极限与有限段平方界

Lacia，ising-c4-06。取[单切线稿](fiber.md)及[核公式](kernel.md)的输入。沿用[双位置稿](../light/diagonal.md)的算子值测度 $\mu_X^{[2]}$，在共同谱点的条件概率 $\rho$ 上，它是 $\rho(\{x\})\rho(dx)$。以下不要求给定切线 $X$ 位于有限不变测度的支撑。

## 双位置极限

定义正测度
$$
      \beta_{X,v}(dx,dy)
            =v^4\langle Z_v,\mu_X(dx)\mu_X(dy) Z_v\rangle
                     \quad\text{于 }(\mathbb R^\times)^2 .
$$
在每枚实际切线上，整列 $v\to+\infty$ 有模糊极限 $\beta_X$，满足
$$
 \boxed{\quad
   \iint \overline{g(x)}k(y)\,\beta_X(dx,dy)
       =\int\langle B_g(x),\mu_X^{[2]}(dx) B_k(x)\rangle .
 \quad}                                                            \tag{1}
$$
测试 $g,k\in C_c^\infty(\mathbb R^\times)$。记这个配对为 $\beta_X(g,k)$。极限在同时反射和交换两坐标下不变。$Y=\sigma_{\log a}X$ 时 $\beta_Y(E)=a^5\beta_X(aE)$。本文未断言速度对 $X$ 一致。

证明采用[双位置稿](../light/diagonal.md)的一般范数部分。由[单切线能量上盖](fiber.md#单纤维能量)有
$$
    \iint \bar g(x)k(y)\,\beta_{X,v}(dx,dy)
        =\langle K_v(g),K_v(k)\rangle+O_{g,k}(v^{-1/2}).
$$
图范数一致有界故左端对离轴紧集有局部一致质量界。用中心 $L$、宽度 $H=L^{1/4}$ 的光滑非负概率窗 $w((v-L)/H)/H$ 取平均。右端双位置的相位变成
$$
                e^{iL(y-x)}\int w(t)e^{iHt(y-x)}dt ,
$$
逐位置趋于 $\mathbf1_{x=y}$。由 $\|B_g\|,\|B_k\|$ 的膨胀空间范数控制，支配收敛得 (1) 右端。对左端有
$$
        \|\partial_v(v^2G_X(g)Z_v)\|
           \le C_g (v\|\kappa Z_v\|+v^2\|\kappa\partial_v Z_v\|)
           \le C_g v^{-1/2}.
$$
配合 $v^2G_X(g)Z_v$ 的一致上盖，故平均和中心值相差 $O_{g,k}(H L^{-1/2})$。乘积测试决定极限，实结构、横向反射及单位换元给对称性和伸缩关系。若条件概率有任意接近的不同原子，右端相位的支配收敛没有直接给出统一速率。

## 有限段的零阶上盖

对任意实际切线 $X$ 及实区间 $I$，
$$
 \boxed{\quad
     \int_I\beta_{\sigma_t X}(g,g)\,dt
              \le C(1+|I|)
                           \int |g(x)|^2\,\frac{dx}{|x|^6}.
 \quad}                                                            \tag{2}
$$
这里 $C$ 与 $X$、区间位置和 $g$ 无关。即使所有轨道不变概率都集中在固定点，本式仍适用于给定轨道上的有限区间。

证明只需区间 $[0,1]$。按符号与对数半径写 $x=\epsilon e^s$、$y=\delta e^u$，定义
$$
  d\gamma_X=|xy|^{5/2}d\beta_X,\qquad
     z_\epsilon(s)=e^{-5s/2}g(\epsilon e^s).
$$
$\gamma_X$ 是非负测度，其双线性型正半定。由 $\mu_X^{[2]}\le\mu_X$、[核公式 (1)](kernel.md)及 $\tau_X(x)\le C |x|^{-4}$，有
$$
    \beta_X(g,g)
        \le C\sum_\epsilon\int|(5/2)z_\epsilon+z_\epsilon'|^2\,ds .
                                                                    \tag{3}
$$
把 $\gamma_X$ 在每个符号和每对单位格上的质量记为
$$
    C_{ij}=\gamma_X\{s\in[n,n+1),\ u\in[m,m+1),\ \epsilon,\delta\},
                 \quad i=(\epsilon,n),\quad j=(\delta,m).
$$
则非负矩阵 $C_{ij}$ 在 $\ell^2$ 上有一致算子上界。确实对任意非负有限列 $a_i$，取固定 $\psi\in C_c^\infty(\mathbb R)$，$\psi\ge0$，在 $[0,1]$ 上大于等于一。用 $z_\epsilon(s)=\sum_n a_{\epsilon,n}\psi(s-n)$，(3) 和有限交叠给
$$
                   \sum_{i,j}C_{ij}a_i a_j\le C'\sum_i a_i^2 .
$$
一般复列取绝对值即得相同二次型界，矩阵对称即可。

由伸缩公式，$\beta_{\sigma_t X}(g,g)$ 等于 $\gamma_X$ 对
$\overline{z_\epsilon(s-t)}z_\delta(u-t)$ 的配对。在 $s,u$ 固定的两个单位格内先对 $0<t<1$ 用 Cauchy，绝对值积分至多 $a_i a_j$，其中
$$
              a_{\epsilon,n}^2=\int_{n-1}^{n+1}|z_\epsilon(v)|^2dv .
$$
用矩阵上界且 $\sum_i a_i^2=2\sum_\epsilon\|z_\epsilon\|_2^2$ 即得 (2)。一般区间按长度一分段。此论证对有限中心测度沿单位时间磨光也保持。它未把整个无穷测度上的纯剪切贡献视为可积。

## 小原子的必要性

固定非零 $l\in C_c^\infty(\mathbb R^\times)$，令 $g_p(x)=l(x)e^{ipx}$。从 (1) 左端的正测度性，取光滑离零紧支包络 $h\ge |l|$，有
$$
    \int\langle B_{g_p}(x),\mu_X^{[2]}(dx) B_{g_p}(x)\rangle
                      \le \beta_X(h,h)\le C_l .
$$
将 $\mu_X^{[2]}$ 换为 $\mu_X$ 后，同一积分除以 $p^2$ 趋于 $\int|l|^2\tau_X\,dx$。若采用[统一剪切紧带下界](../../20261211-conformal-locality/choice/comparison/mass.md)，该极限关于 $X$ 一致严格正。因此在各个固定 $X$ 上，以 $B_{g_p}$ 对 $\mu_X$ 的膨胀范数平方为权归一时，条件位置的原子质量 $\rho(\{x\})$ 的期望是 $O_l(p^{-2})$。若所有位置都有共同正原子下界就产生矛盾。允许部分无原子或任意小原子时仍未排除正余项。
