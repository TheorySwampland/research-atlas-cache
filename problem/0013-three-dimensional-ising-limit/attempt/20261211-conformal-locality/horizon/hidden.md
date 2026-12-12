# 磁波正交补上的单尺度条件

用[两种权 (1)–(5)](confined.md)及其前提，另用 07 [固定实虚度比 (1)][ratio]的全内部余项。沿用 $X^{[s]},m_X(s),P_t,D_t,h_s,W_s$。这里 $W_s$ 用正权，$F_s=e^{-s^2\kappa/2}\xi$ 用负权。对 $\xi=P_t\xi$ 有
$$
      |\langle W_s,F_s\rangle|
       =|\langle U_s,\xi\rangle|\le C m_X(t)\|\xi\|.
$$
因此可以只在一个余维一的空间上查振子。下文给出还允许去掉一族磁测试的版本。全文条件候选。

## 只扣一项

取一个换单位不变的切线族。若某个 $\lambda>\delta_+$ 满足
$$
        v\perp W_1\quad\Longrightarrow\quad
                 h_1(v)\ge\lambda\|v\|^2                          \tag{1}
$$
于该族每条切线，则对所有 $\sigma>\delta_+$ 有一致上盖
$$
   \boxed{\qquad
      \|\mathbf1_{\Lambda\le1/r}D_t^{-\sigma}\|
                    \le C_\sigma\,m_X(t)/m_X(r),
                           \qquad 0<t\le r .\qquad}                     \tag{2}
$$
这项判据可以有一个更低的振子方向，且不要求 $W_1$ 是本征向量。

给定 $\delta_+<\lambda'<\min(1,\lambda)$。将 $v$ 沿 $W_s$ 正交分解，正交分量的振子型由 $2ab\le\epsilon a^2+\epsilon^{-1}b^2$ 和[正权 (1)](confined.md#两种权)支付，得
$$
    h_s(v)\ge\lambda'\|v\|^2
               - C |\langle W_s,v\rangle|^2/\|W_s\|^2 .
$$
这里 (1) 先在 $X^{[s]}$ 应用。故对 $\|\xi\|=1,\xi=P_t\xi$，按[负权 (5)](confined.md#负权和反向积分)，$t\le s$ 时
$$
   \frac{d}{d\log s}\|F_s\|^2\le-2\lambda'\|F_s\|^2+
       C\left(\frac{m_X(t)}{m_X(s)}\right)^2+(t/s)^2 .
$$
用积分因子 $(s/r)^{2\lambda'}$ 积分。第二项只多付 $(r/s)^{2\delta_+}$ 即可把分母改为 $m_X(r)$；第三项的积分为 $O((t/r)^{2\lambda'})$。由 $\lambda'>\delta_+$ 得 $\|F_r\|\le C m_X(t)/m_X(r)$。再按振子稿在硬质量窗外分带求和得 (2)。

## 失败时的一组必要条件

若对某个 $\sigma>\delta_+$，(2) 在该族上不成立，则有该族内切线 $Y_i$，其内部普通向量 $w_i$，以及 $0<\epsilon_i\to0$，满足以下全部条件。以下 $M,\mu,\kappa,J$ 运行于 $Y_i$，$u_i=e^{-\kappa/2} w_i$。
$$
 \boxed{\begin{aligned}
  &P_{\epsilon_i}w_i=w_i,\qquad
   \|u_i\|=1,\qquad m_{Y_i}(\epsilon_i)\|w_i\|\to0,\\
  &\|\mathbf1_{\Lambda\le R}w_i\|\le C R^{\delta_+}
                        \qquad(R\ge1),\\
  &\|\Lambda u_i\|^2\le\delta_++o(1),\qquad
         \|M u_i\|^2-\|\Lambda u_i\|^2\longrightarrow0 .
 \end{aligned}}                                                     \tag{3}
$$
并且对任意偶 Schwartz 函数 $f$，有
$$
 \boxed{\qquad
       \langle w_i,\mu(G)J f\rangle\longrightarrow0,\quad
          G\in C_b(\mathbb R)\quad\text{或}\quad G(x)=x^2 .
       \qquad}                                                      \tag{4}
$$
$G=1$ 包括原磁腿，$G=x^2$ 给 $\kappa$。若 $\|e^{c\Lambda}J f\|$ 有界，(4) 中的 $G=1$ 仍按通常配对，不要求 $e^{\kappa/2}Jf$ 是普通向量。局部还有
$$
 \limsup_i\|M\chi(\Lambda/R)w_i\|\le C_\chi R^{-1+\delta_+}
           \qquad(R\ge1)                                           \tag{5}
$$
对实偶紧支光滑 $\chi$ 成立。这些条件仅涉及一列单位振子向量和每个固定尺度上的检验。不要求其跨切线强收敛。若只证明 (3) 与 (4) 对任意这样的列不能并存，同样得到 (2)。

### 一次取纪录

由分带求和，(2) 失败时，硬质量窗的相同上盖也失败。选 $X_i$、$0<t_i\le r_i$ 和 $P_{t_i}$ 中的单位向量 $\xi_i$，使
$$
     \frac{m_{X_i}(r_i)}{m_{X_i}(t_i)}
                  \|e^{-r_i^2\kappa/2}\xi_i\|\longrightarrow\infty .
$$
在 $[t_i,r_i]$ 上令 $p(s)=\|e^{-s^2\kappa/2}\xi_i\|$，在 $s^{\delta_+} p(s)$ 的最大点 $s_i$ 取值。滑动上幂给
$$
             \frac{m_{X_i}(s_i)}{m_{X_i}(t_i)}p(s_i)
                   \longrightarrow\infty,\qquad s_i/t_i\to\infty .
$$
把 $\xi_i/p(s_i)$ 等距搬到 $Y_i=X_i^{[s_i]}$，得到 $w_i$。取 $\epsilon_i=t_i/s_i$。这证 (3) 首行。在 $1\le R\le s_i/t_i$，用 $p(s_i/R)\le R^{\delta_+}p(s_i)$ 得第二行。更大 $R$ 直接由 $\|w_i\|=1/p(s_i)$ 及首行得到，增大常数可涵盖有限首项。左端导数 $\partial_{\log s}\log p(s_i)\ge-\delta_+$，而这个导数恰是 $-\|\Lambda u_i\|^2$。这里取左导数是因为最大点可以是右端点。又
$$
     \|M^2 w_i\|\le \epsilon_i^2\|w_i\|=o(\epsilon_i^{2-\delta_+}).
$$
由长度截断式 (3) 用于 $e^{-\kappa/2}$ 或 $\chi(\Lambda/R)$，得 (3) 末项及 (5)。

### 从固定虚度比到任意磁测试

取 $q>0$ 固定，$G(x)=\cos(qx)$ 或 $\sin(qx)$。令 $z$ 在右半平面，写
$$
     V_z=J[(m^2+z^2)^{-1}],\qquad
     b_i(z)=\langle w_i,\mu(G)V_z\rangle .
$$
对实 $z>q$，由 07 [固定比 (1)][ratio] 换单位，有
$$
              \|P_{\epsilon_i}\mu(G)V_z\|
                          \le C_{q,z}m_{Y_i}(\epsilon_i).
$$
确实将质量单位改为 $\epsilon_i$，此时横频 $q/\epsilon_i$ 趋无穷，虚度平方比为 $z^2/q^2>1$，只读固定输出带。磁波换元带一次 $m_{Y_i}(\epsilon_i)$，原始分母另有固定 $q^{-2}$。由 (3) 得 $b_i(z)\to0$。$G=1$ 由磁谱本身即得。

对右半平面的每个紧集，有一致指数长度尾，见本端[预解式的指数图][residue]。由 (3) 逐长度带作 Cauchy，$b_i$ 在该半平面构成正规族。唯一性给局部一致趋零。现在固定 $a>0$，定义分布
$$
           L_i(f)=\langle w_i,\mu(G)J f\rangle
$$
于偶 Schwartz 空间。在质量变量写成
$f(m)=\int_{\mathbb R}\eta(l)\cos(ml)\,dl$，$\eta$ 取偶。对支在 $[-R,R]$ 的光滑 $\eta$，$R\ge1$，两次分部、磁谱上盖及长度支撑给
$$
       |L_i(f)|\le C R^{\delta_+}
                               (\|\eta\|_1+\|\eta''\|_1).
$$
对一般 $\eta$ 可在长度上用单位分片及其反射求和，得到共同 Schwartz 连续性。为从 $b_i$ 还原极限，先取 $\eta$ 紧支，令 $\eta_a(l)=e^{al}\eta(l)$ 在整轴光滑取值。取 Fourier 核 $e^{-ivl}$，有
$$
      f(m)=\frac{1}{2\pi}\int_{\mathbb R}
         \widehat{\eta_a}(v)\,
             \frac{2(a-iv)}{(a-iv)^2+m^2}\,dv .
$$
确实只在 $l\ge0$ 反演，再用 $2\int_0^\infty e^{-(a-iv)l}\cos(ml)\,dl$。在 $\Re z=a$，$|b_i(z)|$ 有至多共同多项式增长，因为同一指数图分片用两次分部只多付 $(1+|z|)^2$ 及分母 $|z|^{-1}$。故可先传至磁 Hilbert 向量，再把配对极限送进 $v$ 积分。由紧支 $\eta$ 的稠密性，得 (4) 的各个固定三角测试。

### 去掉三角测试

对固定 $f$，(3) 和磁腿任意阶长度矩给
$$
   \sup_i\int (1+x^2)\,d|\gamma_i|(x)<\infty,\qquad
              \gamma_i(dx)=\langle w_i,\mu(dx)J f\rangle .
$$
确实在 $\Lambda\le1$ 和各二幂长度带分别用正算子值测度的 Cauchy，长度带 $R\le\Lambda\le2R$ 的上盖为 $C R^{2+\delta_+}\|\mathbf1_{\Lambda\ge R}Jf\|$。其和收敛且大端一致趋零。由三角测试及对光滑紧支测试作 Fourier 反演，$\gamma_i$ 弱趋零，二阶矩给紧性。得到 $C_b$ 的断言。

二次函数需另外保证 $x^2$ 的一致可积性。只需 06 [磁远尾 (2)][far] 中正实预解参数的结果。

具体取 $f(m)=(m^2+z^2)^{-1}$，$z>0$ 固定。对 $\mathbf1_{\Lambda\le R}w_i$ 配该磁腿，截去 $|x|\ge L$ 的 $x^2$ 读数，Cauchy 上盖为
$$
      C R^{1+\delta_+}
        \left(\int_{|x|\ge L}x^2\,
             \,\langle V_z,\mu(dx)V_z\rangle\right)^{1/2},
$$
其中积分记号表示位置测度 $\langle V_z,\mu(dx)V_z\rangle$。先固定 $R$ 再送 $L\to\infty$，由 06 磁远尾趋零。大长度由上一段的二幂带上盖一致去掉。有界测试的结论对 $V_z$ 本身已由三角测试和同样的二阶上盖给出。故 $G=x^2$ 时 $b_i(z)$ 在全体正实数趋零。把正规族及半轴反演论证用在这个 $G$ 上，每个长度带多付至多 $(2R)^2$，就得全部 $f$ 的结论。

**边界。** (3) 的长度增长允许 $w_i$ 逃出任意有限段，(4) 只对一份位置读数成立，不能直接把任意位置乘积或 $e^{-\kappa}w_i$ 作为已覆盖的测试。(5) 不推出 $u_i$ 的强预紧。此处没有证明 (1)，也没有从 (4) 得到磁测试张成整个内部空间。

[ratio]: ../../20261211-ising-c4-07-radial-comparison/pole/ratio.md
[residue]: ../light/residue.md#单个长度窗
[far]: ../../20261211-c4-06-exterior-response/recovery/far.md
