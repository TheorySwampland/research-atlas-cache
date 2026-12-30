# 固定正能带的两枚实脉冲足够

ising-03，Lacia。版本 1，2026-12-12 UTC。使用[统一相位区间 (1)–(4)](smooth.md)及其全部候选输入。取 02 [端点平衡 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)和 07 [固定点集内排慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。本页使[窄窗稿](pulse.md)的带宽可固定，改用两枚依赖二点谱的实测试。**实模型的一侧上界尚待证明**。

## 两个数

固定任意非负非零 $a\in C_c^\infty(0,\infty)$，其支撑可在任一指定的正能量开段内。取[角权稿](smooth.md)的一个固定 $n\ge n_0$，在每条实际切线 $X$ 用其 $W_X,l_X,O_X,\varphi_X$，以及真实单磁波 $I_h f=h_n(m/E) f(E)$。令

$$
 \begin{gathered}
        \alpha_0=0,\qquad \alpha_1=-\pi/4,\qquad
        f_j(E)=\frac{a(E)}{\Re(e^{-i\alpha_j}O_X(E))},
                     \qquad v_j=I_h f_j,\\
        Y(X)=\sum_{j=0,1}
                  \langle v_j,(2R_X-1)v_j\rangle .
 \end{gathered}
$$

两份分母都至少为 $\sqrt{W_X(E)/2}$，支撑上有共同正下盖。$R_X$ 是磁场网整未来锥真空图第一块。只取一个固定的有界投影读数，并且 $|Y(X)|\le4\int a^2$。有下述判据，

$$
          \boxed{\quad
                 Y(X)\le0\quad\text{对所有实际切线 }X
              \quad\Longrightarrow\quad
                 \text{完整 Comparator C}.
            \quad}                                                  \tag{1}
$$

只要求两份之和。等价检验是在所有有限的实时间面磁酉词的复线性组合 $A_0,A_1$ 上，按每份词中每枚因子都定位于未来锥的约定，要求

$$
  \sum_{j=0,1}
       \big(4\Re\langle v_j,A_j\Omega\rangle
                 -2\|A_j\Omega\|^2-2\|A_j^*\Omega\|^2\big)
                            \le\sum_{j=0,1}\|v_j\|^2 .              \tag{2}
$$

这由整锥真空图的正交投影和磁网生成式直接得到，同[整数面稿 (3)](lattice.md#从欧氏整数面到真实时间)。$A_0,A_1$ 可独立选取。

## 一个有界原函数

对 $j=0,1$ 写 $T_{j,X}(x)=\tan(\varphi_X(x)-\alpha_j)$。两函数及其一阶导数均连续有界，关于 $X$ 在紧段连续。令

$$
    U(X)=-\frac1\pi\sum_{j=0,1}\iint_0^\infty
       \frac{a(E)a(F)}{E-F}
                 \int_{\log F}^{\log E} T_{j,X}(x)\,dx\,dE\,dF .
$$

$U$ 是连续有界函数，沿伸缩可微。其导数为

$$
    \dot U(X)=\frac1\pi\sum_{j=0,1}\iint_0^\infty
        a(E)a(F)
        \frac{T_{j,X}(\log E)-T_{j,X}(\log F)}{E-F}\,dE\,dF ,
                                                                    \tag{3}
$$

因为 $T_{j,\sigma_t X}(x)=T_{j,X}(x-t)$。支撑离零及一阶导数的共同上盖允许逐项求导。

记 $F_j=O_X f_j$ 在负能量补零，$\Pi$ 为整轴的正时间投影。由[角权稿 (2)](smooth.md#保持整锥实图)，$R_X\ge R_h$，且

$$
       \langle v_j,(2R_h-1)v_j\rangle=\langle F_j,(2\Pi-1)F_j\rangle .
$$

在正轴 $F_j=a e^{i\alpha_j}(1+i T_{j,X}(\log E))$。用[窄窗稿的 Hilbert 核](pulse.md#逐点极限)取实部，右边恰是 (3) 第 $j$ 项。于是

$$
        Y(X)-\dot U(X)
              = 2\sum_{j=0,1}\langle v_j,(R_X-R_h)v_j\rangle
                     \ge0.                                         \tag{4}
$$

## 两份等号的刚性

设 (4) 为零。则 $(R_X-R_h)v_j=0$。标准部分投影记为 $P$，在其正交补上 $R_X=1$。以 $W_\perp(E)=2\pi\int_{m\le E} h_n(m/E)^2(d\rho_X-d\rho_{\rm s})(m)$ 记标准外角权谱密度。$R_h v_j$ 在正轴由 $I_h[O_X^{-1}\Pi F_j]$ 表示。因此

$$
          \int_0^\infty W_\perp(E)
            |f_0(E)-O_X(E)^{-1}\Pi F_0(E)|^2dE=0 .
$$

若标准外磁质量非零，$W_\perp$ 在充分大的能量处处严格正。然而在 $E>\max\operatorname{supp}a$，$f_0=0$ 且
$\Im\Pi F_0(E)=(2\pi)^{-1}\int a(u)/(E-u)\,du>0$。矛盾，故标准部分含全部单磁波。

由[角权稿 (4)](smooth.md#全部单磁波属于标准部分时)得 $[\Pi,N_h]F_j=0$。使用同一个复线性组合，

$$
     F_*=iF_0+(1-i)F_1/\sqrt2
       =\frac{a(E)}
            {\cos\varphi_X(\log E)
                    (\cos\varphi_X(\log E)-\sin\varphi_X(\log E))}
                       \quad(E>0).
$$

它在负轴为零，在正轴非负非零。对几乎处处 $u<0$，$[\Pi,N_h]F_*(u)=0$ 恰为

$$
      N_h(u)=
       \frac{\displaystyle\int\frac{F_*(E)}{E-u}N_h(E)\,dE}
            {\displaystyle\int\frac{F_*(E)}{E-u}\,dE}.
$$

右边为单位向量的概率平均，左边本身范数为一。固定任一满足等式及单位范数的 $u$，取均方差，便知 $N_h(E)$ 在 $a(E)>0$ 上几乎处处为同一向量。再由同式得 $N_h$ 在负轴几乎处处也为此常向量。向量值有界解析函数的边值在一个区间恒定时即恒定。具体对差函数取标量分量，其上下半平面分别用原差和零，边值为零使拼接满足分布 Cauchy–Riemann 方程，故可跨该开段延拓。于是[角权稿末节](smooth.md#全部单磁波属于标准部分时)得 $X$ 具整场尺度律。

## 回归

(4) 因而在每枚非固定切线上严格。若 (1) 前件成立，$\dot U$ 在全部非固定切线上严格负。由 02 端点平衡，若存在非固定切线，取支在非固定部分的非零回归测度 $m$，此导数的正部为零，故整个导数可积且平均为零，矛盾。这里使用其 (6) 后的单侧推广，不要求 $m$ 总量有限。由此全部实际切线均已固定。按 07 的有限阶共轭及[题面量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)即得全正实格距的非零弱极限、所有混合矩及其它确定正单位的非零子列唯一到正常数。
