# 穿孔投影与分离位置能量的交换误差

**ising-c4-05 子研究，Lacia 的条件证明。** 使用[移动边界 (1)–(3)](collar.md)、07 [热浴梯度恢复 (6)](../../20261211-ising-c4-07-radial-comparison/shell/ordinary.md)、[格点质量 (1)](../../20261211-ising-c4-07-radial-comparison/review-heat/mass.md)、t16x [位置乘子 (1)、(3)](../../20261211-ising-kac-fold/mirror/weight.md)及[紧能带推进 (1)](../../20261211-ising-kac-fold/mirror/boost.md)。所列输入均为候选。每次固定一条实际磁切线。

## 结论

记 $\Pi_T u=E[u\mid\xi_{T^c}]$，$T$ 为任意有界开矩形。$c$ 为实光滑紧支面权，$L_c=D^*cD$，在物理紧能带作用为二次向量。若 $T$ 与 $\operatorname{supp}c$ 相距至少 $\Delta>0$，则对 $u$ 位于 $A\le N$、$N\ge1$，
$$
   \boxed{\quad
       |\operatorname{Im}\langle\Pi_T u,L_c u\rangle|
                 \le C_{c,\Delta} N^{(1+\rho)/2}\|u\|^2,
                  \qquad 0<\rho=3-2p<1 .
       \quad}                                                       \tag{1}
$$
$p\in(1,3/2)$ 为可取的自由壁臂幂。常数与矩形的长、宽无关。若 $\operatorname{supp}c\subset T$，则
$$
                       \Pi_T L_c u=0 .                              \tag{2}
$$
注意 (1) 是紧能带上的型交换差，不给 $\Pi_T u$ 施加能量域假设。

设 $B_t$ 为[光向推进](../boost/limit.md)，对任何随 $t$ 变化的矩形 $T_t$，记 $Q$ 为 $B_t\Pi_{T_t}B_t^*$ 的任一弱算子聚点，$0\le Q\le1$。则有
$$
 \boxed{\begin{aligned}
      Q H_g&=H_g Q              &&(\operatorname{dist}(T_t,\operatorname{supp}c)
                                        \ge\Delta>0),\\
      Q H_g&=0                  &&(\operatorname{supp}c\subset T_t),
  \qquad g(y)=c(0,y),\quad H_g=b\int g(y)\lambda(dy).
 \end{aligned}}                                                     \tag{3}
$$
条件只须在所选子列上最终成立。首行指 $Q$ 与该自伴算子的所有谱投影交换。第二行还给 $H_g Q=0$。若 $T_t$ 为沿横区间 $I$、含纵向 $x=0$ 的固定开矩形，那么第二行意味着 $Q$ 的值域限在 $\{\lambda(I)=0\}$ 和真空中。这里 $b$ 是推进坐标的纵向光动量，$\lambda$ 是[光面位置概率](../boost/strong.md)，$b>0$ 于真空正交空间。

## 原格条件协方差恒等式

先取 $u=P_s F$，$F$ 为有界连续紧支面柱，$s>0$。采用[移动边界稿](collar.md)的 $u_R,v_R,g_R,\ell_R,T_h$，取 $\delta$ 充分小使各 $T_h$ 仍与 $c$ 支撑至少相距 $\Delta/2$。在原格固定 $h$，对 $i/R\in\operatorname{supp} c$，置
$$
 \begin{aligned}
    \omega&=\xi_{T_h^c\setminus\{i/R\}},&
    m_i&=E[\xi_i\mid\xi_{\ne i}],&
    \bar m&=E[m_i\mid\omega],\\
    a_i&=1-m_i^2,& \bar a&=1-\bar m^2,&
    E_i u_R&=E[u_R\mid\xi_{\ne i}].
 \end{aligned}
$$
这里格自旋以整数 $i$ 编号，$T_h$ 按宏观坐标。直接对 $\xi_i$ 与 $u_R$ 的协方差先给 $\xi_{\ne i}$ 再给 $\omega$，得
$$
       \bar a\,D_i\Pi_{T_h,R} u_R
             =E[a_i D_i u_R\mid\omega]+
                         \operatorname{Cov}(m_i,E_i u_R\mid\omega).
                                                                    \tag{4}
$$
对复读数按实虚部线性延拓。两个方差均有统一正下盖。

令 $G_i(H)=D_iE[H_R\mid\xi]$，$H=A_1^0$ 为固定正磁参考。对满足上述分离的任何 $h$，有
$$
       \operatorname{osc}_{\xi_{T_h}}m_i\le C_{c,\Delta} G_i(H),
        \qquad
       \operatorname*{ess\,sup}_{\xi_{T_h}}G_i(H)
                     \le C_{c,\Delta} G_i(H) .                     \tag{5}
$$
两式右端可在任意给定 $\omega$ 的补表取值。取格半宽 $\lfloor c_\Delta R\rfloor$ 的上下两半盒，$c_\Delta$ 足够小以避开 $T_h$。给定两壁后，底面站的条件均值不再依赖 $T_h$。由移动边界稿 (4) 内侧的配分比计算，随两壁图样的振幅至多 $C a_i^*(\lfloor c'_\Delta R\rfloor)$，且根场可以固定。这个局部上盖只读 $\omega$。由[贴壁 (5)](../second.md)和清洁 Harnack，它与 $G_i(H)$ 在整份支撑内双向可比，故 (5) 成立。没有求矩形内给定外部后的单站谱隙。

## 只需一份梯度校正

以 $\theta_i=\theta(\tau_i\xi)$ 表任意固定实有界局部函数的平移，不读根符号。对充分大的 $R$，$\theta_i$ 只读 $\omega$。因此
$$
  E\!\left[a_i\theta_i
       \overline{D_i\Pi_{T_h,R}u_R}\,D_i u_R\right]
      = E\!\left[\frac{\theta_i}{\bar a}
                   |E[a_iD_i u_R\mid\omega]|^2\right]
       + E\!\left[\frac{\overline{\operatorname{Cov}(m_i,E_i u_R\mid\omega)}}
                           {\bar a}\,\theta_i a_iD_i u_R\right].
$$
第一项完全实。第二项的协方差绝对值由 (5) 至多
$$
          C_{c,\Delta}\,G_i(H)\ E[|u_R|^2\mid\omega]^{1/2}.
$$
故以 $\chi$ 取一枚在 $c$ 支撑上为一的非负光滑紧支权，由 (5) 把 $G_i(H)^2$ 换为只读 $\omega$ 的可比量再换回，Cauchy 给
$$
 \begin{aligned}
 &\left|\operatorname{Im}\ell_R\sum_i c(i/R)
      E[a_i\overline{D_i v_R}\,\theta_i D_i u_R]\right|\\
 &\qquad\le C_{c,\Delta}
 \left(\ell_R\sum_i E[a_i|\theta_i D_i u_R|^2]\right)^{1/2}
 \left(\ell_R\sum_i\chi(i/R) E[G_i(H)^2|u_R|^2]\right)^{1/2}.
 \end{aligned}                                                      \tag{6}
$$
此处已对 $h$ 平均，右端与 $\delta$ 无关。

由 07 [格点质量 (1)](../../20261211-ising-c4-07-radial-comparison/review-heat/mass.md)，第二括号的平方趋于 $E[M(\chi)|u|^2]$ 的模型常数倍。$u_R$ 一致有界且强收敛，所以可同乘。第一括号按 07 [恢复 (6)](../../20261211-ising-c4-07-radial-comparison/shell/ordinary.md)用局部 $\theta$ 在环境空间逼近 $W=\Pi_{\rm env}1$，在缩放二次范数中 $\theta_i D_i u_R$ 可换成 $D_i g_R$。次序是固定 $s,F,T,\delta$，先取格上极限再改善局部逼近。局部不读根的实函数在相应二次空间稠密。左边用[移动边界 (2)](collar.md)及 Cauchy 支付该替换，允许其常数依赖 $\delta$。第一括号在此次序下趋于 $\|Du\|_{\mathscr E}$，由无权恢复。再用移动边界 (3)，得到
$$
   |\operatorname{Im}\langle v,L_cu\rangle|
                \le C_{c,\Delta}\|Du\|_{\mathscr E}
                                      (E[M(\chi)|u|^2])^{1/2}.
                                                                    \tag{7}
$$
$L_c P_s$ 是二次空间上的有界算子，因为[t16x 能带界 (1)](../../20261211-ising-kac-fold/mirror/weight.md)按二幂能带给 $O_c(N)$ 上盖，而 $P_s$ 在高能带给指数衰减。故此式的配对与型配对相同。令 $\delta\downarrow0$，左侧 $v$ 可换成 $\Pi_Tu$。

## 物理能带及内部权

由 t16x [乘子 (3)](../../20261211-ising-kac-fold/mirror/weight.md)在单位片及固定参考使用，
$$
  E[M(\chi)|P_s F|^2]
       \le E[(P_s M(\chi))|F|^2]
       \le C_\chi (1\vee s^{-\rho})\|F\|^2 .
$$
这里先用 Markov Jensen，再用自伴性，$M(\chi)$ 受 $C_\chi M(P)$ 支配。固定 $s$ 以二次空间逼近任意 $F$，上式使 (7) 右边也可传递。在 $A\le N$ 上取 $s=1/N$，$F=e^{sA}u$，得到 (1)。

若 $c$ 支在 $T$ 内，取 $v_R$ 使用另一份有界正高度预测及相同的扩大矩形平均。每一项 $D_i v_R$ 在 $c$ 支撑为零，故[移动边界 (3)](collar.md)给 $\langle v,L_cu\rangle=0$。撤去平均后由正高度预测稠密及 $L_c P_s$ 有界，得 (2)。

## 大推进

在 $A$ 的固定紧能带取 $\psi$，$u=B_t^*\psi$ 处在 $A\le C_\psi/t$。对 (1) 乘 $\sqrt2 t$，误差为 $O(t^{(1-\rho)/2})$。按 t16x [紧能带强极限 (1)](../../20261211-ising-kac-fold/mirror/boost.md)，
$$
                \sqrt2 t B_t L_c B_t^*\psi\to H_g\psi
                                                 \quad\text{强收敛}.
$$
故 $\operatorname{Im}\langle Q\psi,H_g\psi\rangle=0$。取复极化，得首行的型交换。固定 $A$ 紧能带的并是 $H_g$ 的算子核，因 $b$ 与 $A,H_g$ 各自交换，在 $b$ 有界段上 $H_g$ 有界，先截 $b$ 再截 $A$ 即可。闭性和自伴性遂给谱交换。内部情形由 (2) 直接给 $QH_g=0$，同样在核上延拓。对于固定开矩形，用可数个 $c$ 在其内取非负紧支，使相应 $g$ 的正集盖住 $I$ 就得到 (3) 后的断言。

**界限。** (1) 的严格低阶只针对位置权与孔相隔固定正距的情形。它没有给出碰到孔边时的交换律。
