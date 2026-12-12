# 剪切幂在右半平面无穷端的 Gram 极限

Lacia，ising-06。采用[边界乘子 (1)–(3)](boundary.md)、[时间平均中的联合驻相 (4)–(10)](averaged.md)、[整锥剩余谱 (5)–(7)](spectrum.md)及本端[逐条大真长度的到达公式 (1)–(2)](../pencil/arrival.md)。这些稿件的上游仍取候选条件。内积第二槽线性。先对有限中心测度给整个复扇形的极限，最后给不需总量有限的实轴下盖。均无需压力的二次增长上界。

## 两个读数

用 $J=J_w$、$H=H_w$、$k(s)=\|\mathcal E_w(s)\|^2$。当 $m$ 有限，取 $J^*J=D I$，写 $U_s=b_w+H(s)$，
$$
           s_R(v)=1/2+R e^v,\qquad |\Im v|<\pi/2 .
$$
$P$ 是整锥标准部分投影，$L=D_+-D_{\rm g}$ 在其上为两伸缩的差。这里让 $\nu$ 为包含原点的有限正测度，
$$
             \|\mathbf1_E(L) P JF\|^2=\nu(E)\|F\|_0^2 .
$$
按[剩余谱稿](spectrum.md#从一枚差得到有界列)，$\nu|_{\alpha\ne0}=\rho$，$z=D-\nu(\mathbb R)=\|(1-P)JF\|^2/\|F\|_0^2$，$d\nu(-\alpha)=e^{-2\pi\alpha}d\nu(\alpha)$ 对 $\alpha>0$ 成立。则
$$
 \boxed{\qquad
    \langle U_{s_R(v)},U_{s_R(w)}\rangle
      \longrightarrow
               \int e^{-\pi\alpha+i(w-\bar v)\alpha}\,d\nu(\alpha).
       \qquad}                                                      \tag{1}
$$
收敛在开条带的紧片上局部一致，且可在两槽取任意固定阶导数。这是普通角空间的配对，不要求沿 $R$ 预先取弱极限。

对实幂有
$$
 \boxed{\qquad
        \lim_{R\to\infty} 2R k(1/2+R)
           = z+\int_0^\infty (1-e^{-\pi\alpha})^2d\rho(\alpha).
       \qquad}                                                      \tag{2}
$$
另外对任意 $p>0$，当 $m$ 总量可无穷时仍有
$$
 \boxed{\qquad
         \liminf_{R\to\infty} 2R k(1/2+R)
               \ \ge\ \frac p{\sigma^2}\int q_p(X)dm(X),\qquad
                           \sigma=\sqrt{\pi/2}.
       \qquad}                                                      \tag{3}
$$
其中
$$
        q_p(X)=\|\psi_p\|_X^2+
               \Re\langle\psi_p,\mathcal J_{+,X}P_X\psi_p\rangle_X
$$
正是[大长度稿 (2)](../pencil/arrival.md#真长度判别)的有界饱和差，$\psi_p$ 是该页取质量函数 $(M^2+p^2)^{-1/2}$ 的奇剪切波，$\mathcal J_+$ 为模共轭，$P_X$ 为单枚切线的标准部分投影。(3) 右端与 $p$ 无关，允许正无穷。$m$ 有限时 (3) 有极限并取等，故 (2) 也计算了大长度稿的中心平均。

## 时间卷积的极限

先设 $m$ 有限。由[差核 (2)](hardy.md#结论)及[谱密度 (3)](center.md#公共的中心窗)在有限情形的形式，
$$
      \|U_s\|^2+(2\Re s-1)k(s)=D,\qquad
               \|U_{1/2+i\xi}\|^2=D .                              \tag{4}
$$
因而
$$
         Q_R(u)=U_{1/2-iR e^u}
$$
在 $0<\Im u<\pi$ 是一致有界的全纯函数，连续至两边。

对任意光滑紧时间窗 $\psi$，记 $\widetilde\psi(\alpha)=\int e^{it\alpha}\psi(t)dt$。对每个允许的外部及内部质量测试 $F$ 有
$$
 \begin{aligned}
    &\int |F|^2
       \left\|\int\psi(t)Q_R(\log(M^2/b)+t)dt\right\|^2d\mu\\
           &\hspace{20mm}\longrightarrow
            \|F\|_0^2\int|\widetilde\psi(\alpha)|^2d\nu(\alpha).
 \end{aligned}                                                       \tag{5}
$$
这里 $d\mu=db\,dk\,dM/b$。事实上[时间平均式 (1)](averaged.md#结论)的证明可以保留完整的列 $U$ 且不扣去 $cJF$。在该稿 (7) 中改用 $U_{1/2-iRq}$，最后在 (10) 前的 $m_R$ 只取第一项。所有误差照旧，因为 $U$ 直接有共同上盖。这给 (5) 左端与 $\|\int\psi(t)e^{itK_R}J e^{-itK_{R,1}}Fdt\|^2$ 之差趋零。后者按[整锥图极限](averaged.md#整锥极限)趋于 $\|\widetilde\psi(L)P JF\|^2$。因有限 $m$，两边都无需去中心窗，得 (5)。

由 (4)，$Q_R$ 的时间卷积对实平移参数有统一 Lipschitz 界 $\sqrt D\,\|\psi'\|_1$。故 (5) 中内层平方本身在 $x=\log(M^2/b)$ 的紧段上一致趋于 $\int|\widetilde\psi|^2d\nu$。确实如有固定正偏差，在一段共同正宽度的邻域仍有同方向偏差，取子列使中心点收敛，便可在该邻域支撑一枚固定 $F$ 违反 (5)。用极化和一次范数逼近，得对任意两枚 $L^1$ 时间窗有
$$
       \left\langle\int\psi_1(t)Q_R(t)dt,
                       \int\psi_2(t)Q_R(t)dt\right\rangle
                 \longrightarrow
                     \int\overline{\widetilde\psi_1}\,
                                          \widetilde\psi_2\,d\nu .
                                                                    \tag{6}
$$
此处 (6) 的时间变量不再含 $F$。

## 内部移线

令 $g_\epsilon(t)=(4\pi\epsilon)^{-1/2}\exp(-t^2/(4\epsilon))$。对 $u=x+i y$，$0<y<\pi$，有
$$
       \int g_\epsilon(t-u)Q_R(t)dt
                   =\int g_\epsilon(t)Q_R(t+u)dt .
$$
两侧沿水平线移动，竖边由 (4) 控制。右侧随 $\epsilon\downarrow0$ 在所有 $R$ 上一致趋于 $Q_R(u)$，由稍大紧段的 Cauchy 导数界即可。左侧所用时间窗的变换为 $e^{iu\alpha-\epsilon\alpha^2}$。两槽用 (6)，再取 $\epsilon\downarrow0$。因详细平衡在负端支付 $e^{-2\pi|\alpha|}$，两个内部点所需的指数都可积。令 $u=v+i\pi/2$ 得 (1)。标量核对第一变量反全纯、第二变量全纯，局部统一有界，故在紧片上一致收敛并可求任意阶导数，可用两槽 Cauchy 积分。将 $v=w=0$ 代入 (1)、(4)，在 $\pm\alpha$ 处配对即得 (2)。

举两个同一公式的后果。记 $u(x)=U_{1/2+e^x}$，则
$$
 \begin{aligned}
      \lim_{x\to\infty}\|u^{(n)}(x)\|^2
         &=\int \alpha^{2n}e^{-\pi\alpha}d\nu(\alpha),\\
      D-\lim_{x\to\infty}\|u(x)\|^2
         &\ge \frac{\pi^2}{2}\lim_{x\to\infty}\|u'(x)\|^2 .
 \end{aligned}                                                       \tag{7}
$$
第二行按正负频率配对后，左端的积分权为 $(1-e^{-\pi\alpha})^2$，右端为 $\pi^2\alpha^2 e^{-\pi\alpha}$。用 $2(\cosh t-1)\ge t^2$ 即可。

## 总量可无穷的实轴下盖

固定 $p>0$。对 $a>0$，将 $k(1/2+R)$ 中的长度门槛从一换成 $a$，按真实伸缩及 $m$ 不变性，
$$
       2R k(1/2+R)
         =\int \frac{2R}a
             \left\|\mathbf1_{\Lambda\le a}
                    V_X[\mathbf1_{r>a}(r/a)^{-R-1/2}]\right\|^2dm .
                                                                    \tag{8}
$$
这里 $V_X=J_{w,X}\mathcal S$。门槛原来严格小于一，若在 $a$ 上另取连续密度的平均，各单纤维的端点原子不影响。也可用全中心正长度表示的无原子性。对 $0<\delta<1/2$，把 (8) 在
$$
              a\in[(1-\delta)R/p,(1+\delta)R/p]
$$
取均匀平均。对单条切线，括号中输入可换成 $\mathbf1_{r>a}e^{-p(r-a)}$，范数误差上极限在 $\delta\downarrow0$ 时一致趋零。具体令 $y=r-a$，则 $(1+y/a)^{-R-1/2}$ 和它的 $y$ 导数在 $R\to\infty$ 时与 $e^{-(R/a)y}$ 及其导数之差在 $L^1(0,\infty)$ 一致趋零。紧段直接展开对数，大端对 $R\ge4$ 用 $(1+c_p y/4)^{-4}$ 共同支配。再将 $R/a$ 换回 $p$，多付 $O_p(\delta)$。零点处函数差无跳跃，故[变差上盖 (5)](../pencil/arrival.md#由共轭选择同一长度窗)可用。两波也都有共同单中心上盖，系数 $2R/a$ 同样可换为 $2p$，误差 $O_p(\delta)$。

因此由[逐条到达 (2)](../pencil/arrival.md#真长度判别)，在每枚中心上 (8) 的平均被积函数，其上、下极限与 $p q_p(X)/\sigma^2$ 的差都至多 $C_p\delta$。实际由对每个固定比例段的时间平均，$d_p$ 的平均趋于 $q_p(X)/2$，而这里的输入少一份 $\sigma$。$m$ 有限时直接用共同上盖，先送 $R$ 再送 $\delta$，即得 (3) 的等号。一般 $m$ 先在 (8) 右侧限制到任一有限中心集，非负性与同一计算给该集上的下界，随后穷尽。$p q_p(X)$ 在真实换单位下等于另一切线上 $q_1$，因为 $D_{\sigma_t X}[f]=e^tD_X[f(e^t\,\cdot\,)]$，且标准部分与模共轭也随同搬运。因此 (3) 右端与 $p$ 无关。

**范围。** 内部的极限给出角向量的 Gram 矩阵，不断言每一列在角空间中强收敛。实参数的差只读到一枚有界的谱权，有限压力矩还要另按[固定倍率稿](limit.md)处理。
