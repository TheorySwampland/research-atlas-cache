# 真空通量各个环带由位置跳跃单独控制

采用[环带对偶 (1)–(6)](dual.md)、t16x [远参考 (1)–(3)](../../20261211-ising-kac-fold/mirror/reference.md)、05 [两根 (4)](../../20261211-ising-c4-05/energy/kernel.md)和[伸缩通量 (2)–(4)](../../20261211-ising-c4-05/energy/trace.md)。均为同题候选推导。在任一真实切线上，取 t16x 的同一份远磁方向 $h_\infty$。它只定到依赖记录的正比例，不影响以下表达式。
$$
   \mathfrak j_\infty(v)=
       E\iint k(y,z)h_\infty(y)h_\infty(z)
           \left|\frac{v_y}{h_\infty(y)}
                     -\frac{v_z}{h_\infty(z)}\right|^2 M(dy)M(dz)
                        \le\mathfrak h(v,v).
$$
不等号对联合闭型域成立。以下仅要求 $v\in\mathscr E=L^2(\pi M)$ 且 $\mathfrak j_\infty(v)<\infty$，无需面记录方向的导数。

## 结论

对所有二幂 $s$ 记 $\mathcal B_s$ 为同一嵌套网格中边长 $s$ 的方片。$q$ 是固定实光滑环带权，支于 $1\le|z|\le2$。在标记位置 $y$ 的纤维取
$$
 P_s(y)=\lim_{t\downarrow0}
        D_y u_{T_{33}(s^2q((\cdot-y)/s),t)}.
$$
正高度也可直接用 $0<t\le s$，可以随 $s$ 变化。此处 $P_s$ 的下标是半径。$K$ 为[标记生成元](transfer.md)。则存在统一常数，使任意有限组有界紧支实或复权 $f_s$ 满足
$$
 \boxed{\begin{aligned}
 \left|\left\langle v,\sum_s f_s P_s\right\rangle_{\mathscr E}\right|^2
   &\le C_q\mathfrak j_\infty(v)
                  \sum_s s^2\sum_{D\in\mathcal B_s}\sup_D |f_s|^2,\\
 \left\|K^{-1/2}\sum_s f_s P_s\right\|^2
   &\le C_q\sum_s s^2\sum_{D\in\mathcal B_s}\sup_D |f_s|^2 .
 \end{aligned}}                                                    \tag{1}
$$
第二行由第一行和远参考不等式立即得到。特别无须把位置权限制在梯度张成。设
$$
          a_s(y)\,d^2y=E[\overline v_y P_s(y) M(dy)] .
$$
局部绝对连续由 $E M$ 的局部绝对连续及 Cauchy 得出。第一行等价于
$$
 \boxed{\quad
    \sum_s s^{-2}\sum_{D\in\mathcal B_s}
               \left(\int_D |a_s(y)|\,d^2 y\right)^2
                     \le C_q\mathfrak j_\infty(v).
 \quad}                                                            \tag{2}
$$
从 (1) 取每片相位及任意有限个非负系数即得，反向用 Cauchy。对 $v=D u_F$，$F$ 是固定有界正高度实读数，零高度的 $P_s$ 还给
$$
          a_s(y)=-\int s^2q((z-y)/s)Q_F(y,z)\,d^2z,\quad
          Q_F(y,z)\,d^2y\,d^2z=E[k c_F M(dy)M(dz)] .              \tag{3}
$$
这是 [05 伸缩通量 (2)–(4)](../../20261211-ising-c4-05/energy/trace.md)的分离支撑式，允许 $q$ 的中心随 $y$ 移动，在固定档以有限张量逼近即可。因此 (2) 约束真实伸缩响应，右侧只读标记的远参考位置差。

## 各档位置投影的总量

用 $\mathcal P_\ell$ 表在 $\mathcal B_\ell$ 每片中按 $L^2(D,M)$ 正交投到 $h_\infty|_D$，不改面记录。远参考稿的 $h_D=D u_{A_\ell^{o_D}}$，$o_D$ 是片心，$m_D=\int_D h_D^2dM$。置
$$
           J_\ell(v)^2=
              E\sum_{D\in\mathcal B_\ell}m_D
                         \int_D |v-\mathcal P_\ell v|^2\,dM .
$$
远参考稿逐片的下盖可以对所有 $\ell$ 同时求和，
$$
                      \sum_\ell J_\ell(v)^2
                              \le C\mathfrak j_\infty(v).           \tag{4}
$$
为证，在一片内将 $h_\infty$ 逐记录归一到与 $h_D$ 一致可比，按两份加权方差的公式，上式左侧该片的被积函数至多
$$
   C\, h_D(y)h_D(z)\,h_\infty(y)h_\infty(z)
      \left|\frac{v_y}{h_\infty(y)}-\frac{v_z}{h_\infty(z)}\right|^2
$$
乘 $M(dy)M(dz)$。对 $r=|y-z|$ 有
$$
            h_D(y)h_D(z)\le C (r/\ell)^{2p} k(y,z)
                     \qquad(y,z\in D,\ y\ne z) .                   \tag{5}
$$
当 $r\ll\ell$ 时先把两个端点到 $c r$ 各自的近根振幅提出。两根协方差在该乘积的固定倍以上，而各端点到 $A_\ell^{o_D}$ 的响应还须经过从 $r$ 到 $\ell$ 的一段，按[两段及严格壁臂 (1)](residue.md)各付 $(r/\ell)^p$。端点宽度趋零后参考分母消去。相近时按[两根比较](../../20261211-ising-c4-05/energy/kernel.md)即可。故在给定的互异 $y,z$ 处，(5) 的系数沿容纳二者的各级以几何级数求和。$M$ 无原子，得 (4)。

## 各档源与投影的相对高度

按 t16x 远参考稿记
$$
 N_\ell(F)^2=
   E\sum_{D\in\mathcal B_\ell}
       \frac{|\int_D F h_\infty\,dM|^2}{\int_D h_\infty^2dM}
                      \left(1+\frac1{\ell m_{\widehat D}}\right),
$$
$\widehat D$ 为二倍母片。令 $A_s^2=s^2\sum_{D\in\mathcal B_s}\sup_D|f_s|^2$。有 $\tau>0$ 使
$$
    N_\ell(f_s P_s)\le C_q s^{-1/2}A_s
                \begin{cases}
                   (s/\ell)^{1/4},&\ell\le s,\\
                   (s/\ell)^{1/2+\tau},&\ell>s .
                \end{cases}                                      \tag{6}
$$
大半径是[环带对偶 (6)](dual.md)按 $s$ 为单位。小半径先以 $\int_D |f_sP_s|^2 dM$ 取代投影平方，用长度 $s$ 的单位。在每个边长一的片 $B$ 上，写 $\lambda=\ell/s\le1$。按远参考稿的全部负矩，
$$
   \left\|\max_{D\subset B,\,\ell(D)=\lambda}
            (1+(\lambda m_{\widehat D})^{-1})\right\|_b
                     \le C_b\lambda^{-2/b}\quad(1\le b<\infty).
$$
这是对至多 $\lambda^{-2}$ 个变量先取 $b$ 次幂再相加。取充分大固定 $b$，与[环带对偶 (2)](dual.md)中 $\int_B|P_1|^2\,dM$ 的严格大于一的矩作 Hölder。各 $B$ 使用各自的 $f_s$ 上确界。取平方根后损失的 $\lambda^{-1/b}$ 可放宽为 $\lambda^{-1/4}$。这里的 $P_1$ 指单位半径的环带，正高度抵面或保留均可。这就给 (6)。

## 合并

配对第 $s$ 份源时，在所有二幂 $\ell$ 处使用
$$
    \left\langle(\mathcal P_\ell-\mathcal P_{2\ell})(f_sP_s),v\right\rangle
           =\left\langle\mathcal P_\ell(f_sP_s),v-\mathcal P_{2\ell}v\right\rangle .
$$
绝对值至多 $C\sqrt\ell\, N_\ell(f_sP_s)J_{2\ell}(v)$，按母片权 Cauchy。粗端由 (6) 消失。细端的 $\mathcal P_\ell$ 强趋恒等，给定记录后在 $h_\infty^2M$ 上逼近 $v/h_\infty$，因各紧集有一致的正上下界可比，亦可先在有限片上用嵌套条件期望，再二次逼近。于是
$$
    |\langle v,f_sP_s\rangle|
       \le C_q A_s \sum_{\ell} \min\!\left((\ell/s)^{1/4},
                                        (s/\ell)^\tau\right) J_{2\ell}(v).
$$
对 $\log_2 s$ 是一次可和核的卷积，故 (4) 和序列 Cauchy 给 (1)。

(1) 仍允许取同一模长覆盖 $N$ 个环带时，负半次幂范数以 $\sqrt N$ 增长。它没有使 05 [零动量谱恒等式 (2)](../../20261211-ising-c4-05/energy/band.md)的对数主项消失。
