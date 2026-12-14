# 两次图投影后可以在弱配对中截去模时间两端

用[削角稿 (3)](notch.md)中的时空包含、[磁窗稿 (2)–(3)](packet.md)及[实空间估计 (2)](retention.md)的图映射约定。固定同一实际切线 $X$，一个有正长度的半径紧段 $I\Subset(0,\infty)$，一枚小而**固定**的 $\lambda$ 和有限 $L$。需要时可先在稍大的紧段上做估计。取
$$
       M_r=K(D_r'),\qquad V_r=K(N_{\lambda,L}(r)'),
       \qquad \xi_r=\xi_{\lambda,\epsilon}(r)\in V_r\subset M_r .
$$
撇号用实际代数的交换子。记 $H$ 为物理时间生成元，$U(h)=e^{ihH}$。下文实模时间取 $\Delta^{it}$，与快度差 $2\pi$ 和可能的反向。

## 1　两次损失各折半

在普通空间或图的双份空间取正压缩 $A_r$，假定随 $r$ 非降并有
$$
      A_{r-C|h|}\le U(h) A_r U(-h)\le A_{r+C|h|}.                  \tag{1}
$$
双份时 $U$ 指 $U\oplus\bar U$，物理图权用 $1+|H\oplus(-\bar H)|$。也可对 $1-A_r$ 假定 (1)。设向量 $w_r$ 逐点范数一致有界，且
$$
   \|w_{r+h}-w_r\|_{L^2_r}
          +\|(U(h)-1)w_r\|_{L^2_r}\le C_w |h|^a,\qquad 0<a\le1.
                                                                    \tag{2}
$$
则 $A_r w_r$ 满足指数为 $a/2$ 的同一估计，界只用 (1) 的几何常数、紧段和给定上盖。

事实上，任意 $\tau\asymp |h|$，换变量给
$$
   \int_I\langle w_r,(A_{r+\tau}-A_{r-\tau})w_r\rangle\,dr
                   \le C(|h|+|h|^a).
$$
两个端段只用普通范数，重叠段用第一次平移差。对同一算子区间内的两个自伴压缩，先各减去下端再用正压缩的平方不大于自己，差作用于 $w_r$ 后的平方范数至多是该区间增量二次型的四倍。这同时处理 $A_{r+h}-A_r$ 与 $U(h)A_r U(-h)-A_r$。另一次打在 $w$ 上的差由 (2) 处理。于是对 $0<\eta<a/2$，
$$
            \|(1+|H|)^\eta A_r w_r\|_{L^2_r}\le C_\eta             \tag{3}
$$
由谱定理对 $|h|^{-1-2\eta}dh$ 积分得到。

对 $G_r=M_r,V_r$，加权图投影 $P_{G_r,p}$ 的补满足 (1)，原因是代数随半径增大，交换子的实子空间及其加权图随半径缩小。平移夹逼用[削角 (3)](notch.md)。压到首槽给 $R_{G_r}(p)$ 的同一结论。以上界独立于 $p>0$。固定 $p$ 及物理图和半径一阶有界的测试 $Z(r)$，置
$$
              W(r)=(1-P_{V_r,p})(Z(r),0)=(w_1,\bar w_2).
$$
于是两份 $w_i$ 都满足 (2) 的 $a=1/2$ 版本，再用一次给
$$
  \sup_{q>0}\|(1+H)^\eta R_{M_r}(q) w_i(r)\|_{L^2_r}\le C_\eta
                        \qquad(0<\eta<1/4).                        \tag{4}
$$
这一步作用在**变化的**测试上，不能直接把原来对固定向量的半阶估计连用两次。

## 2　模时间的两端

记 $R(x)=(1+e^x)^{-1}$。取实偶 $\kappa\in C_c^\infty(-2,2)$，在 $[-1,1]$ 取一。对 $l\in\mathbb R$ 及 $b>0$ 定义
$$
    T_{l,b}(x)=\frac i2\operatorname{pv}\int_{\mathbb R}
           \frac{e^{it(x+l)}\kappa(t/b)}{\sinh\pi t}\,dt .
$$
它是实乘子。按[预解 Fourier 核 (5)][kernel]，它是 $R(x+l)-1/2$ 对 $l$ 作卷积，卷积核为 $b\widehat\kappa(b\,\cdot)/(2\pi)$。核的一次范数独立于 $b$。于是有共同上盖，并逐 $x$ 满足
$$
    \lim_{b\to\infty}T_{l,b}(x)=R(x+l)-1/2,\qquad
    \lim_{b\downarrow0}T_{l,b}(x)=0 .
$$
第二式用奇性去掉常数，余项在零点有界。记 $A_r=\log\Delta_{M_r}$，此处 $A_r$ 不再表示 (1) 的压缩。对满足 (2) 且 $a=1/2$ 的任一 $w_r$，(3)–(4) 给 $T_{l,b}(A_r)w_r$ 在 $L^2_r$ 的物理 $\eta$ 阶图一致有界。因此上述两极限先按普通范数用谱支配收敛，再由插值在物理 $\gamma$ 阶图中都成立，取
$$
                   \delta_+/2<\gamma<\eta<1/4 .                    \tag{5}
$$
两极限的 $L^2_r$ 误差于是都可以与 $\xi_r$ 配对，取 $L^1_r$，一致于全部充分小的 $\epsilon$。这里只用 $\sup_r\|(1+H)^{-\gamma}\xi_r\|\le C\lambda^{-1/2}$。固定 $\lambda$ 后，还可将 $\xi_r$ 直接换为厚度为零的分布 $\xi_{\lambda,0}(r)$。由[磁窗 (3)](packet.md)在负图中截高动量，有限带上用厚度相位的连续性，得到一致的负图收敛。没有把零厚度磁弧说成 Hilbert 向量。

## 3　只测实模酉

固定 $l=\log p$，令
$$
    m_\epsilon(r)=\left\langle Z(r),
                 (R_{M_r}(p)-R_{V_r}(p))\xi_r\right\rangle .
$$
由两个图的正交投影，
$$
 \begin{aligned}
   m_\epsilon(r)
      &=\left\langle W(r),J_{M_r,p} R_{M_r}(p)\xi_r\right\rangle,\\
   J_{M_r,p} R_{M_r}(p)\xi_r
      &=\big(R_{M_r}(p)\xi_r,\
               \sqrt p\,\overline{(1-R_{M_r}(1/p))\xi_r}\big).
 \end{aligned}                                                       \tag{6}
$$
后一式用 $\xi_r\in M_r$ 及 $S_{M_r}\xi_r=\xi_r$。常数项 $J_{M_r,p}\xi_r/2$ 被 $W$ 精确消掉。将两槽余项的实乘子分别换为 $T_{l,b}-T_{l,d}$ 与 $-T_{-l,b}+T_{-l,d}$，其中 $b\to\infty,d\downarrow0$。由第 2 节把乘子移到 $w_i$ 上，误差在 $L^1_r$ 趋零，**一致于厚度**。换后的式子就是
$$
   \frac i2\int \frac{e^{itl}(\kappa(t/b)-\kappa(t/d))}
                       {\sinh\pi t}
       \left\langle W(r),J_{M_r,p}\Delta_{M_r}^{it}\xi_r\right\rangle dt .
                                                                    \tag{7}
$$
这是紧支且避开零的普通积分。模群保持 $M_r$，所以图映射作用于实轨道时两个槽自然共轭。第 2 节或 (6) 还给 $m_\epsilon$ 在 $L^1_r$ 的极限。

写 $z_1=-i(w_1+\sqrt p\,w_2)$、$z_2=w_1-\sqrt p\,w_2$。对 $u\in M_r$，
$$
   \langle W,J_{M_r,p}u\rangle
           =\Im\langle z_1,u\rangle+i\Im\langle z_2,u\rangle .
$$
左边在 $u\in V_r$ 为零，故 $z_1,z_2$ 都在 $V_r$ 的辛补，即 $K(N_{\lambda,L}(r))$。这使用标准实空间的交换子定理。两向量满足 (2) 的 $a=1/2$ 版本。由此 (7) 只用两份真实局域实空间对模轨道的辛配对。

最后对任意 $f\in C_c^\infty(\mathbb R\setminus\{0\})$，$F_f(x)=\int f(t)e^{itx}dt$ 是 $R(x+l)$ 在 $l$ 上的 Schwartz 权积分。确实取 $a(l)$ 使
$$
               \int a(l)e^{itl}dl=(2/i)f(t)\sinh(\pi t).
$$
则 $\int a(l)dl=0$，代入 Fourier 式即可。故若 $z_j(r)$ 在 (2) 的 $a=1/2$ 和普通范数上盖一致下趋于 $z(r)$ 于 $L^2_r$，则
$$
     \sup_{\epsilon}
       \left\|\left\langle z_j-z,F_f(A_r)\xi_r\right\rangle
                                      \right\|_{L^1_r}\to0           \tag{8}
$$
由把 $F_f(A_r)^*$ 移到第一槽，再用 (4)–(5) 的同一插值。这里 $j$ 表逼近序号。对固定 $f$，只计其有限的一次核费用，不要求在切掉两个时间端时对任意 $f$ 一致。下一篇[有限时间稿](finite.md)将 $z(r)$ 换成一枚固定局域算子的真空波。

[kernel]: ../../20261211-ising-c4-07-radial-comparison/cone/modular.md
