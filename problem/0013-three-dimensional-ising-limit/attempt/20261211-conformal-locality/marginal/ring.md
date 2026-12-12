# 两半空间真空对齐能消去整枚横环的荷

Lacia。条件推导。采用[两半空间 (1)](join.md)的模型、宏观单位、记号和候选输入，另用 03 [单向远楔 (1)][half]、[横环的算子 (4)][image]、t16x [单边换腿 (6)][rank]、[楔交 (4)–(5)][diamond]、02 [割缝 (1)][seam]、[二次荷强收敛][cone]、07 [局域实空间紧性 (1)、(8)][transfer]、08 [剖面 (1)–(2)][profile]、[实时间应力 (1)–(2)][stress]、t16y [余弦传播 (1)][tube]及本端[半线 (3)](../horizon/ends.md)、[单轴支撑 (1)](wedge.md)。均用逐实际切线版本。

## 结论

固定任意 $R_i\to_\omega\infty$，宏观坐标为 $(u,v,y)=(u_{\rm lab},v_{\rm lab}/R_i^2,y_{\rm lab}/R_i)$。原列 $a_i,Q_i$ 在这两套单位相同，$b_i$ 下文始终取**原**纵动量。令 $z=[z_i]\in\mathcal T\cap\ker A$ 为单位波。若在此倍率两份宏观等距 $J_+,J_-$ 在 $z$ 上相同，则任意光滑紧支 $g\ge0$，$0\notin\operatorname{supp}g$，均有
$$
 \boxed{\qquad
      Fz=0,\qquad e^{itF}=\big[e^{itF_i}\big]|_\mathcal T,\qquad
      F_i=H_{n,R_i^2g(\cdot/R_i)} .
       \qquad}                                                      \tag{1}
$$
特别地，按[对齐 (1)](join.md)，只要在此倍率**一枚**非零同类窗的一阶域中，即得所有窗的 (1)。对 $z\in\ker A\cap\operatorname{Dom}D$，每一变化倍率都有 (1)。从已经对齐推 (1) 的证明本身不需要 $z$ 的荷图。

## 一个收缩与两个半线

以下应力及区域都读宏观单位。取实光滑 $0\le h_+\le1$，在 $v\le1$ 为零，在 $v\ge2$ 为一，$h_-=1-h_+$。取 $d>0$ 使 $|y|\ge d$ 于横支撑。固定足够大的 $C$ 后取足够小的 $\delta>0$，使
$$
                   d^2/(C^{-1}+8\delta)>4 .
$$
写 $C_*^{-1}=C^{-1}+2\delta$，$W_{Cy^2}$ 是切口在零的抛物线右楔。设
$$
  O_+=\{u<2\delta,\ v>1/2\},\qquad
  O_-= -2\delta e_u+(W_{C_* y^2})' .
$$
第二个开区有 $u>-2\delta,\ v<y^2/(C_*^{-1}+2(u+2\delta))$。它包含 $|u|\le\delta,\,v\le3,\,|y|\ge d$，且与下列**每一个**区域类空，
$$
             -r e_u+l e_v+W_{Cy^2},\qquad
                       2\delta\le r\le3\delta,\quad l\ge0 .          \tag{2}
$$
确实对楔的分母至多是 $C^{-1}+2(u+3\delta)$。按 03 单向远楔用 $V_i=R_i^2/2$，再用单边换腿，存在
$$
       B_i\in\mathcal M_i(O_+)',\qquad \|B_i\|\le1,\qquad
                       \|B_i\Omega_i-z_i\|\to_\omega0 .             \tag{3}
$$
这里需要的是整个单位球态差。两份宏观有限测试的真空等式单独不给 (3)。

取紧支实光滑概率密度 $\rho$ 在 $(-\delta,\delta)$。再用一枚概率密度在 $(-1/8,1/8)$ 沿宏观 $v$ 磨光。半线的原始法向窗为 $\delta_0(u)h_\pm(v)g(y)$，对它进行这两份平移平均，记所得 $T_{vv}$ 的真空腿为 $\xi_{\pm,i}$。则有
$$
  \xi_{+,i}+\xi_{-,i}=0,\qquad
       \xi_{\pm,i}\longrightarrow \xi_\pm\in
               K_Y(O_\pm)\quad\text{宏观强收敛}.                   \tag{4}
$$
这里 $K_Y(O)$ 是 $\mathcal M_Y(O)_{\rm sa}\Omega_Y$ 的实闭包。极限沿原超滤取，不需选定极限应力模板。

具体先在 $v$ 的外端乘 $\gamma(v/L)$ 截断，再作两份平移平均。按[半线 (3)](../horizon/ends.md)与[单侧 (3)](../midpoint/side.md)，余下真空腿在宏观能量至多 $H$ 的带上至多 $C_g(1+H)^m L^{-1/7}$。因尾窗就是尺度 $L$ 上的固定单侧窗。两个平均将真空输出乘以 $a_i,R_i^2 b_i$ 的 Schwartz 窗，故上述尾在普通范数一致趋零。全线在能带间是 $F_i$，其真空腿为零，故有 (4) 第一式。固定 $L$ 后，用有限小菱形分割、实时间应力的能量图和 07 紧性，真空腿属于宏观强收敛副本。沿超滤的说法由同一紧性给出，若到任一固定精度的前若干柱函数张成的距离始终有正下盖，可对角取出一列与子列紧性矛盾。用相反区域中自伴元的共同提升作辛正交测试，得极限在所写实空间。具体 $O_+$ 用普通楔对偶，$O_-$ 用剖面对偶，在对区的生成小菱形中提升有限和积，再在自伴单位球强逼近。等价地，可将普通对楔的提升以 $e^{i C_* Q_i}$ 和平移搬运，其两份真空腿在宏观单位强收敛。撤掉 $L$ 即得 (4)。

## 把两份真空腿移到同一张量因子

对任意 $\epsilon>0$，有一致有界自伴 $P_{\pm,i}\in\mathcal M_i(O_\pm)$，满足
$$
 \begin{aligned}
     \lim_\omega\|P_{\pm,i}\Omega_i-\xi_{\pm,i}\|&<\epsilon,\\
     \lim_\omega\|(P_{+,i}+P_{-,i})z_i\|&\le2\epsilon .
 \end{aligned}                                                       \tag{5}
$$
上盖可依赖 $\epsilon,\rho$。先在 $Y$ 中用紧含于各自区域的菱形代数的有限和积逼近 (4)，取自伴部分。在 $O_-$ 可能跨 $v=0$。对每一枚紧含菱形，按楔交识别放入仍在 $O_-$ 的略大菱形的真实面代数。若需换标架，取该菱形的静止底面。按割缝 (1) 删去底面上 $v=0$ 的直线段，再以严格位于某一半空间内的小菱形代数生成。所选的有限和积因而可以取成**每个因子**都在单独一侧，整体保留各自 $O_\pm$ 的定位。取这一有限表的共同有界提升。由于两份等距相同，其共同像约化每侧代数，且在该像上各自按宏观真空表示作用。故两项和在 $z$ 上的范数等于在 $\Omega_Y$ 上的范数。(4) 的相消给 (5)。这里不要求 $O_-$ 上任意变化算子列都有该性质。

## 只给测试腿加图

取 $X_i$ 一致有界，属于 (2) 中各代数生成的代数，$x_i=X_i\Omega_i$ 在每一项有任意阶物理能量图。先在每一项写
$$
 \begin{aligned}
    F_i(\rho)&=\int\rho(s)e^{isa_i}F_i e^{-isa_i}\,ds ,\\
    \langle F_i(\rho)x_i,B_i\Omega_i\rangle
      &=\langle X_i\xi_{-,i},B_i\Omega_i\rangle
                       +\langle x_i,B_i\xi_{+,i}\rangle .
 \end{aligned}                                                       \tag{6}
$$
内积右线性。先把 $B_i$ 用向对楔内部的紧支平移磨光，使两腿都有任意阶能量图。在有限截长，两半线分别从属于与 $X_i$ 和 $B_i$ 对易的代数，逐小片用闭图对易。先在该项撤外截断。左边按半线的带间多项式界及光滑腿的尾界得到全线，纵磨光因 $[F_i,b_i]=0$ 消去。右边用 (4) 的普通范数收敛。再撤 $B_i$ 磨光，按 $F_i\le C_g R_i^2 b_i$ 在固定 $i$ 即可。此处没有跨项使用这一发散常数。

若另有 $\sup_i\|F_i(\rho)x_i\|<\infty$，则
$$
                      \lim_\omega\langle F_i(\rho)x_i,z_i\rangle=0 . \tag{7}
$$
左边用 (3)。右边用 (5)，$X_i$ 交换 $P_{-,i}$，$B_i$ 交换 $P_{+,i}$，故以代价至多 $2\epsilon\sup_i\|X_i\|$ 得到
$\langle x_i,(P_{-,i}+P_{+,i})B_i\Omega_i\rangle$。先固定 $\epsilon$ 用 (3)，再用 (5) 并令 $\epsilon\to0$。整个论证只需一份收缩，另一份有界制备的代价可以依赖于逼近精度。
## 取出所有横环谱窗

固定 $Z_i\in\mathcal M_i(W_{Cy^2})$ 一致有界。取光滑概率密度 $\lambda,\nu,\theta$，分别紧支于 $(2,3),(0,1),(0,\infty)$。置
$$
     m_\delta(a)=\int e^{-i\delta r a}\lambda(r)\,dr,\quad
     n_\delta(b)=\int e^{i\delta l b}\nu(l)\,dl,\quad
     h(Q)=\int e^{itQ}\theta(t)\,dt ,
$$
并取
$$
             x_i=m_\delta(a_i)n_\delta(b_i)h(Q_i)Z_i\Omega_i .
$$
用共轭平均实现 $X_i$。先用 $t>0$ 的 $Q_i$ 半侧包含，再用 (2) 的位移，注意宏观纵移为 $\delta l/R_i^2$。两动量磨光给出所需能量图。

设 $L_i=\sqrt{Q_i}$。由余弦传播，$\cos(t\sqrt{a_i})$ 在 $L_i$ 谱上的带宽至多 $c|t|$，故它与 $L_i$ 的一次、二次交换子范数分别至多 $C|t|,Ct^2$。例如把 $L_i$ 按宽 $c|t|$ 分块，每块只连有界个相邻块，交换时两侧同扣块心。对 $m_\delta(\lambda^2)$ 用 Fourier 余弦积分，得
$$
 \|\operatorname{ad}_{L_i}^j m_\delta(a_i)\|\le C_j\delta^{j/2}
            \qquad(j=1,2).
$$
同样对 $(e^{-isa_i}-1)m_\delta(a_i)$ 得 $j=0,1,2$ 的上盖 $C_{\delta}|s|$，$|s|\le\delta$。因 $0\le F_i\le C_g Q_i$ 且强对易，$Q_i h(Q_i)$ 一致有界，故
$$
 \sup_i\|F_i m_\delta(a_i)n_\delta(b_i)h(Q_i)\|\le C_{g,\theta},
 \qquad
 \sup_i\|F_i(e^{-isa_i}-1)x_i\|\le C_{\delta,g,\theta,Z}|s| .
$$
第一式对 $0<\delta\le1$ 一致。于是 (7) 可用。固定 $\delta$ 后让 $\rho$ 缩到零，以第二式和 $z_i$ 的 $a_i$ 谱紧性得
$$
                       \lim_\omega\langle F_i x_i,z_i\rangle=0 .
$$

给定任意 $w=[w_i]\in\mathcal T$，由单轴支撑可用 $Z_i\Omega_i$ 在普通范数中逼近。上面的第一式让 $Z_i\Omega_i$ 换成 $w_i$。当 $\delta\downarrow0$，$F_i m_\delta(a_i)n_\delta(b_i)h(Q_i)w_i$ 与 $F_i h(Q_i)w_i$ 的距离在超积中趋零。确实先用 $C_g Q_i$ 上盖差，交换 $Q_i$ 与 $m_\delta$ 的费用为 $O(\sqrt\delta)$，余下是对 $Q_i h(Q_i)w_i$ 撤两动量磨光。这份向量仍在 $\mathcal T$，由 $Q$ 群的约化及 $Qh(Q)\in C_0$ 即得。现在用 $F,Q$ 的联合谱传递，得到
$$
                 \langle Fh(Q)w,z\rangle=0\qquad(w\in\mathcal T).
                                                                    \tag{8}
$$
联合谱传递可先在 $Q$ 紧带做，尾以 $\sup_{\lambda>L}\lambda|h(\lambda)|$ 控制。取一列 $\theta$ 逼近零点质量，$h(\lambda)\to1$。由 (8) 的有界算子伴随及 $F,Q$ 强对易，得到 (1)。

**限度。** 各固定倍率的 (1) 只消去集中在一枚或有限多枚横环中的余量。若二次矩摊开在越来越多的对数尺度，每一枚都趋零，仍不能由此判定 $D=0$。另外没有用 $D$ 有界截断保持 $\ker A$ 这一未经证明的命题。

[half]: ../../20261211-ising-c4-03-even-channel/remote/half.md
[image]: ../../20261211-ising-c4-03-even-channel/remote/image.md
[rank]: ../../20261211-ising-kac-fold/modular/rank.md
[diamond]: ../../20261211-ising-kac-fold/modular/wedge.md
[seam]: ../../20261211-ising-c4-02-entropy/phase/seam.md
[cone]: ../../20261211-ising-c4-02-entropy/infinite/cone.md
[transfer]: ../../20261211-ising-c4-07-radial-comparison/massless/transfer.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
