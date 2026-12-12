# 大推进下相交法向交换差的主项

**第三批，候选条件证明。** 用[三阶余量 (1)–(9)](current.md)、本端[推进强极限 (1)](../boost/strong.md)、[图上盖 (2)、(4)](../action/graph.md)、[两楔磁波 (1)–(4)](../energy/packet.md)、[二阶矩 (1)](../energy/tail.md)、[单磁谱 (3)](../boost/spin.md)，t16x [一次权 (1)](../../20261211-ising-kac-fold/generator/loss.md)和 02 [固定切线剖面 (1)](../../20261211-ising-c4-02-entropy/balance/ward.md)。本页保留各前提，不预设尺度律。面点为 $Y=(x,y)$，$x$ 为推进方向。内积右线性。

## 结论

沿用推进稿的 $B_\epsilon$、$\tau=\sqrt2\epsilon$、$E_\epsilon=\tau B_\epsilon A B_\epsilon^*=b+\epsilon^2 a$。令 $\psi_\epsilon=B_\epsilon^*\psi$，$\phi_\epsilon$ 同理。取两枚光滑紧支实面权 $f,g$，$v=g\nabla f-f\nabla g$，$v_x$ 为纵向分量。若 $\phi,\psi$ 是两楔磁波稿中具有两份 Schwartz 表示的单磁波，则
$$
 \boxed{\quad
  \lim_{\epsilon\downarrow0}\tau
   \big(\langle L_g\phi_\epsilon,L_f\psi_\epsilon\rangle
            -\langle L_f\phi_\epsilon,L_g\psi_\epsilon\rangle\big)
        = i\langle\phi,H_{v_x(0,\cdot)}\psi\rangle .
 \quad}                                                            \tag{1}
$$
这里 $H_l=bG_l$，$G_l$ 是同一光向剖面的一次位置平均。若 $\int_{\mathbb R}v_y(x,t)\,dt=0$ 对每个 $x$ 成立，(1) 可用任意两枚时空 Schwartz 单磁波。此时不需两楔表示。

特别，当 $\chi=1$ 于零附近且光滑紧支，$f=x\chi(x)l(y)$，$g=\chi(x)m(y)$，主项是 $iH_{lm}$。在左右分别乘 $\tau$ 的两次法向积极限中，反对称差为零。式 (1) 只乘一次 $\tau$。下文的误差估计对消去一阶速度的部分为 $O(\tau^{p-1})$，没有对光向一次位置极限给同样的速率。

## 仿射位置权与测试域

记 $B_x=L_x,B_y=L_y$ 为两个一次位置权。在单磁谱的相位 $e^{inx-iky}$，$E=(n^2+k^2+m^2)^{1/2}$ 中，由一次权稿
$$
               B_x=-i E\partial_n,\qquad B_y=i E\partial_k .
$$
初始域为 $P_t\xi(f_0)$ 的复线性张成，$t>0$，$f_0$ 光滑紧支。这些预测有有界正高度紧支代表。特别 $B_{e^{-r}}$ 在单磁谱上为 $e^{ir B_x}$，因为它将自变量 $b=(E+n)/\sqrt2$ 换为 $e^r b$。这里使用的是标量扇区上的作用公式。

所有时空 Schwartz 单磁波在上述初始域的 $(1+A,B_x,B_y)$ 联合图闭包内。说明逼近。单磁谱量为 $dn\,dk\,d\rho(m)/E$，$m=0$ 无原子，质量增长与零端见[磁质量 (1)](../../20261211-conformal-locality/light/scalar.md)。先用质量截断限于 $0<c\le m\le C$，它不影响两个动量偏导。再截断 $n,k$，误差按 Schwartz 衰减趋零。余下波可写成 $(n,k,E)$ 上的一枚光滑紧支函数在质量壳的限制，靠近 $E^2=n^2+k^2$ 可取为零。以 $u=e^{-E}\in[0,1]$，将函数除以 $u$，在 $u=0$ 附近仍为零。以 $u$ 多项式和光滑紧支 $(n,k)$ 系数在一阶范数内逼近，例如先对 $u$ 导数用 Bernstein 逼近再积分，动量导数也可同取。乘回 $u$，所得误差有共同的 $e^{-E}$ 因子，所以在上述图中收敛。每个系数的逆 Fourier 变换为 Schwartz 函数，再由紧支光滑面窗在 Schwartz 空间内逼近。每个固定 $\epsilon>0$ 推进后的波仍为时空 Schwartz 单磁波。

因此凡用[三阶余量 (1)](current.md)时，可把所有紧支第一权、紧支或仿射第二权的有限组合配对传到这组波。确实紧支权 $L_f$ 由图上盖稿 (2) 在 $\operatorname{Dom}A$ 上连续，仿射权用上述逼近，右边按物理型域连续延拓。若还要用三阶余量稿 (2)，在延拓后直接使用其积分式。此处不假设 $L_f\psi_\epsilon$ 属于仿射权的算子域。

## 两种基本速度

写 $C(f,g)=[L_g,L_f]$，用弱配对。若 $F$ 有界光滑且一、二阶导数有界，$F_0=F(0,\cdot)$，则
$$
 \begin{aligned}
    \tau\langle\phi_\epsilon,C(F,1)\psi_\epsilon\rangle
        &= i\tau\langle\phi_\epsilon,L_{\partial_x F}\psi_\epsilon\rangle
             +\tau\,\langle\phi,[a,\mathscr L_{\epsilon,F}]\psi\rangle,\\
    \mathscr L_{\epsilon,F}&=\tau B_\epsilon L_F B_\epsilon^* .
 \end{aligned}                                                       \tag{2}
$$
确实 $n$ 是 $x$ 动量，$\tau B_\epsilon n B_\epsilon^*=b-\epsilon^2 a$。故 $B_\epsilon A B_\epsilon^*= B_\epsilon nB_\epsilon^*+\tau a$。由平移协变 $[n,L_F]=i L_{\partial_x F}$ 于光滑波的配对，取支撑平移相位 $e^{inx}$ 即得此号。第二项中 $a$ 移至两输入，$\mathscr L_{\epsilon,F}$ 在固定波上有界，由图上盖稿 (4)。所以
$$
 \boxed{\begin{aligned}
   \tau\langle\phi_\epsilon,C(F,1)\psi_\epsilon\rangle
      &\longrightarrow i\langle\phi,H_{\partial_x F(0,\cdot)}\psi\rangle ,\\
   \tau\langle\phi_\epsilon,C(F,x)\psi_\epsilon\rangle
      &\longrightarrow -i\langle\phi,H_{F_0}\psi\rangle .
 \end{aligned}}                                                       \tag{3}
$$
第二行因 $B_x$ 与推进对易，移到两输入后只需 $\mathscr L_{\epsilon,F}\to H_{F_0}$。在单磁波间的配对 $[B_x,H_l]=-iH_l$，由 $H_l=bG_l$ 及 $G_l$ 不依赖 $b$，或沿同一推进求导。用的是两输入的导数，不需 $H_l$ 将单磁子空间送回自身。

特别 (2) 还有下一项的极限，
$$
 \boxed{\quad
  \lim_{\epsilon\downarrow0}
   \langle\phi_\epsilon,(C(F,1)-iL_{\partial_x F})\psi_\epsilon\rangle
                     =\langle\phi,[a,H_{F_0}]\psi\rangle .
 \quad}                                                              \tag{4}
$$
该式不取三阶余量。对一般 $F$ 同时取 (1) 的下一项时，余量尚没有相应上盖。

## 用纵向推进表示任意速度

若 $F$ 光滑紧支，写
$$
              D_i(F)=\tfrac12\big(C(Y_iF,1)-C(F,Y_i)\big).
$$
它的速度恰为 $F e_i$，位置权为
$(Z_i-Y_i)(F(Y)+F(Z))/2$。置
$$
        U(x,y)=\int_{-\infty}^y v_y(x,t)\,dt,\qquad
        d(x,y)=v_x(x,y)-\partial_x U(x,y).
$$
两函数有统一紧支的 $x$ 投影。若 $U$ 紧支，$C(f,g)-C(U,1)-D_x(d)$ 的速度为零。用三阶余量稿 (1)，取 $s=\tau\le1$，由于 $\tau\|D\psi_\epsilon\|^2=\langle\psi,E_\epsilon\psi\rangle$，其配对乘 $\tau$ 后为 $O(\tau^{p-1})$。由 (3)，$D_x(d)$ 给 $iH_{d(0,\cdot)}$，$C(U,1)$ 给 $iH_{\partial_x U(0,\cdot)}$，两项合并正是 (1)。

一般情形，取固定 $\chi$ 为一于 $[-1,1]$ 的光滑紧支截断，$\chi_R(y)=\chi(y/R)$。对足够大的 $R$ 写
$$
    U_R=\chi_R U,\qquad d_R=v_x-\partial_x U_R,\qquad e_R=-\chi'_R U .
$$
则
$$
     C(f,g)-C(U_R,1)-D_x(d_R)-D_y(e_R)
$$
的速度为零。其反对称位置权符合三阶余量稿 (2) 的条带版本，因为 $D_i$ 已显式写成一次差，$e_R$ 及其前三阶导数为 $O(1/R)$。对于两楔表示的磁波有
$\tau\|(1+|Y|)D\psi_\epsilon\|^2\le C_\psi$，故此差的配对乘 $\tau$ 后仍为 $O(\tau^{p-1})$，常数与 $R$ 无关。

先固定 $\epsilon$，对配对送 $R\to\infty$。$L_{U_R},L_{x d_R},L_{d_R}$ 分别按型趋于对应不截断的值。确实各位置权一致有界，点态收敛，而两槽包括 $A,B_x,B_y$ 作用过的波都在物理型域。$D_y(e_R)$ 的两枚有界位置权为 $y e_R,e_R$，都逐点趋零且一致有界。故只剩 $C(U,1)+D_x(d)$ 和上述统一小量。现在用 (3)，证得 (1)。此证明专门把 $B_y$ 的项在固定推进下先去掉，避免直接对其使用纵向推进的交换律。

**边界。** (1) 给真面二次梯度反对称部分的首项，由交换差转换而来。没有对同一剖面内两次抽样的对角概率给出上盖，也还没有得到质量导数判据需要的符号。
