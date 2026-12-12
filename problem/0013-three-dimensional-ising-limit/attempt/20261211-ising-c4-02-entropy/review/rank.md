# 分位数的质量二次型

ising-c4-02，Lacia。使用 [内部型 (1)–(2)](internal.md) 的有界剖面部分。这里无需伸缩平均或二阶矩等号。内部空间可分，交换正算子值测度 $\mu$ 在其共同谱表示中由逐点的标量概率 $\rho$ 给出，允许有重数。$G(g)$ 表乘子 $\rho(g)$。目标是逐点识别 $\rho$ 的每个原子在高频读数中的质量比例，固定坐标的算子测度 $\mu(\{x\})$ 不承担这一角色。与 [06 同点原子](../../20261211-c4-06-exterior-response/light/diagonal.md) 在高频读数的普通范数中所用的对角权一致。

## 结论

取实 $\eta\in C_c^\infty((0,1))$，$\int_0^1\eta=1$。定义
$$
 \begin{split}
   F_\rho(t)&=\rho((-\infty,t]),\qquad
        q_\rho(u)=\inf\{t:F_\rho(t)\ge u\},\\
   K(\rho)&=\int_0^1 q_\rho(u)\eta(u)\,du,\\
   a_\rho(x)&=\int_0^1
        \eta\big(F_\rho(x-)+s\,\rho(\{x\})\big)\,ds,\\
   \gamma(\rho)&=\int a_\rho(x)^2\,\rho(dx)-1 .
 \end{split}
$$
$K$ 是几乎处处有限的实乘子，未假定有界。$a_\rho$ 在原子上取对应分位区间内的均值。总有 $\int a_\rho\,d\rho=1$。则 $e^{ivK}$ 保持 $\operatorname{Dom}M$，在此型域有
$$
      e^{-ivK} M^2 e^{ivK}=M^2+v\,Z_K+v^2\gamma,\qquad
         |Z_K(u,u)|\le2\|Mu\|\|\sqrt\gamma u\|.                      \tag{1}
$$
$Z_K$ 是连续对称型。置 $r_v=(1+M^2/v^2)^{-1}$。对任意 $\psi\in C([0,1])$，
$$
       \mathrm{s}\!-\!\lim_{|v|\to\infty}
              e^{-ivK}\psi(r_v)e^{ivK}
                          =\psi((1+\gamma)^{-1}).                  \tag{2}
$$
特别地，若 $\eta$ 支撑在一个原子 $x$ 的开分位区间
$(F_\rho(x-),F_\rho(x))$ 内，原子质量记为 $w>0$，则
$$
              K(\rho)=x,\qquad (1+\gamma(\rho))^{-1}=w .            \tag{3}
$$
在 (3) 中，$\rho$ 及 $x$ 可以随共同谱点变化。

## 光滑函数的链式法则

先对实乘子 $K=P(G(g_1),\ldots,G(g_m))$，其中 $P$ 为实光滑函数，$g_l\in C_b^\infty$。有 (1)，其中
$$
       a_\rho(x)=\sum_l\partial_lP(\rho(g_1),\ldots,\rho(g_m)) g_l'(x),
       \qquad \gamma=\rho(a_\rho^2)-\rho(a_\rho)^2 .                  \tag{4}
$$
确实 [内部型 (1)](internal.md) 在 $\mathcal E=\operatorname{Dom}M$ 上给双交换子，且各 $G(g_l)$ 保持 $\mathcal E$。先对多项式按 Leibniz 展开，$[G(g_i),[M^2,G(g_j)]]$ 是与所有乘子交换的有界乘子，故双交换子正好是 $2\gamma$。乘子与连续型作积时，在测试槽用其伴随，所有计算都在 $\mathcal E\to\mathcal E^*$ 上。三阶交换子为零，对酉共轭展开即得 (1)。

对于光滑 $P$，可在所含紧矩形附近乘光滑紧截断，作 Fourier 反演。每个指数 $e^{i\sum_l t_lG(g_l)}$ 在 $\mathcal E$ 上的范数至多 $C(1+|t|)$，由有界剖面型及正性。单一指数可在 $\mathcal E$ 上按幂级数逼近，因此有限线性组合再取 Fourier 积分即可。导数在紧矩形上一致收敛，所有右侧的双交换子在算子范数中传递。这证明 (4)。

## 逼近分位数

令 $\zeta$ 为实非负光滑紧支概率密度，支在 $[-1,1]$，$\Phi(s)=\int_{-\infty}^s\zeta(l)\,dl$，$I(s)=\int_0^s\eta(l)\,dl$。记
$$
       F_\epsilon(t)=\int \Phi((t-x)/\epsilon)\,\rho(dx).
$$
以
$$
        K_{\epsilon,R}=\int_{-R}^R
                \big(\mathbf1_{t>0}-I(F_\epsilon(t))\big)\,dt
$$
作近似。其 Riemann 和是 (4) 的乘子，导数函数趋于
$$
       a_{\rho,\epsilon,R}(x)=
         \int_{-R}^R\eta(F_\epsilon(t))\epsilon^{-1}
                                   \zeta((t-x)/\epsilon)\,dt .
$$
固定 $\epsilon,R$ 时，两个逼近误差对所有 $\rho,x$ 一致趋零，因被积函数的 Lipschitz 常数一致，可在零点断开求积。取 $\epsilon=1/n,R=n$，再逐次选网使两误差均至多 $1/n$，得到光滑柱乘子 $K_n$ 和导数函数 $a_{\rho,n}$，后者一致有界。

层蛋糕积分给
$$
  \int_{-R}^R \big(\mathbf1_{t>0}-I(F_\rho(t))\big)\,dt
       =\int_0^1 \eta(u)\max(-R,\min(R,q_\rho(u)))\,du .
$$
卷积 $\rho*\zeta_\epsilon$ 的分位数与原分位数相差至多 $\epsilon$，由上下平移的分布函数夹住。故 $K_n\to K$ 逐点。对每个固定 $x,s$，
$$
      F_\epsilon(x+\epsilon s)
                \longrightarrow F_\rho(x-)+\rho(\{x\})\Phi(s).
$$
代入导数积分，$\Phi(s)$ 在 $\zeta(s)ds$ 下均匀，得到 $a_{\rho,n}(x)\to a_\rho(x)$。$a_\rho$ 的积分等于一，也可将 $\eta(u)$ 对 $q_\rho(u)$ 条件化。因分位函数将均匀分布推到 $\rho$，每个正长常值段正是相应原子的分位区间，其余点 $u=F_\rho(q_\rho(u))$ 几乎处处成立。

## 图极限及预解

在共同谱表示用有界收敛，$\gamma_n\to\gamma$ 强成立，且 $\gamma_{K_n-K_m}\to0$ 强成立，后者在 (4) 中用两导数函数之差。对 $u\in\mathcal E$，$U_n=e^{ivK_n}$ 满足
$$
     \big|\|M U_m^* U_n u\|-\|M u\|\big|
             \le |v|\,\|\sqrt{\gamma_{K_n-K_m}}u\|\longrightarrow0 .
$$
又 $U_m^*U_n u\to u$ 在 Hilbert 范数成立，故图弱收敛加范数收敛给图强收敛。$U_m$ 在图域上的范数一致有界，所以 $U_n u$ 是图 Cauchy 列。这给 $e^{ivK}$ 的图作用，负参数同理。取 $v=\pm1$ 恢复一次项再取所有 $v$ 即得 (1)。

取 $A_v=v^{-2}e^{-ivK}M^2e^{ivK}$，$u_v=(1+A_v)^{-1}w$。由 (1) 的一次型界，$\|u_v\|$ 及 $|v|^{-1}\|M u_v\|$ 一致有界。因此 $u_v/v$ 在 $\mathcal E$ 弱趋零。对固定 $\mathcal E$ 向量测试预解方程，$M^2/v^2$ 和 $Z_K/v$ 两项都趋零，得到预解向量弱趋 $(1+\gamma)^{-1}w$。其他正实预解参数相同。按 [二重对易子 (4)](../metric.md#高强度极限保留楔包含) 的差商论证得强预解收敛。对 $r_v$ 用多项式再一致逼近给 (2)。

若 $\eta$ 支在 (3) 的开区间，所有分位数取同一值 $x$，且 $a_\rho$ 在 $x$ 处等于 $1/w$，在其余点为零。这给 (3)。在 [联合谱窗](joint.md) 中只需可数份这样的 $\eta$。
