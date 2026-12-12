# 在固定倍数上同时选择静止自旋

Lacia，ising-max-02。采用[固定质量带 (1)–(4)](jump.md)和 t16w [两项估计 (2)][piece]、[外部积分 (3) 及极截断][focus]（Git blob 1939dcd24a4c、02ab32acfacb）的实际切线与候选前提。静止自旋 $S$ 的号见该稿 $MS=bN+kB_0-abY$。$B_0$ 是纵推进。记
$$
                 D_q=\frac{2MS}{q^2+M^2},\qquad q\ge2 .
$$

## 移动剖面

若 $v\in\mathcal V_\ell$ 是固定迹波，$l$ 是固定光滑紧支函数，$\chi\in C_c^\infty(\mathbb R)$，$P_q=\mathbf1_{\lambda q\le M\le Cq}$，其中 $0<\lambda<C<\infty$，则
$$
 \boxed{\quad
   \left\|P_q\big[\chi(D_q)G(e^{iqx}l)v
                           -G(e^{iqx}\chi l)v\big]\right\|
                   \lesssim_\epsilon q^{-1/2+\epsilon} .
    \quad}                                                         \tag{1}
$$
固定支撑下只需 $l,\chi$ 的有限个半范数。

先让 $v$ 为有界元类的外部积分。用[两项估计 (2)][piece]第二行，尺度参数取 $q$，剖面 $F=e^{iqy}l(y)$，$p_1(F)=O(q)$。从对易子改成 $N H_F u-aH_{yF}u$，只加固定次数的输入导数，故在紧 $b$ 带的 $(1+a/q^2)^{-1/2}$ 范数中至多 $C q^{3/2+\epsilon}$。按[外部积分 (3)][focus]在外变量 $b,Y$ 上配光滑紧窗。具体将 $l(y)$ 换成 $l(y-Y)$，在所用的 $Y$ 段上以光滑截断和 Fourier 展开完成，$Y$ 参数先固定。由静止自旋公式要估计的是
$$
     MS H_F u-ab(H_{yF}u-Y H_F u)
      = b(N H_F u-a H_{yF}u)+kB_0 H_F u .
$$
第一项乘 $e^{-iqY}$ 后与 $P_q$ 内单位内波及固定外窗配对，测试的 $(1+a/q^2)^{1/2}$ 图仍有界。第二项把 $B_0,k$ 都放到外窗，至多 $O(q)$，因纵推进在此标架为 $b$ 的伸缩，不改 $Y$。左边把 $2ab=M^2+k^2$ 中的 $k^2$ 移到含 $e^{-iqY}$ 的外窗，保留 $q^2$，另两项也只付 $O(q)$。凡含参数 $Y$，这些分部都先在展开后的外系数上作，$yF$ 与 $Y H_F$ 的差在相加后才是乘 $x$。取外窗含 $1/b$ 抵消 $H_F$ 的 $b$，得
$$
  \left\|P_q\{2MS G(e^{iqx}l)v
            -(M^2+q^2)G(e^{iqx}xl)v\}\right\|
                          \lesssim_\epsilon q^{3/2+\epsilon}.       \tag{2}
$$
先限有限自旋，界与上限无关，故由闭性亦有左式的图陈述。右边对初始有界元只付一次算子范数。

除以 $M^2+q^2$，以 $e^{itx}l$ 作测试只多付 $1+|t|$ 的固定幂。对 $P_q e^{i(s-t)D_q}G(e^{i(q+t)x}l)v$ 从 $t=0$ 积至 $t=s$，对 $\chi$ 作 Fourier 反演得 (1)。对 $\mathcal V_\ell$ 取[中点稿][focus]的极截断至 $q^{\epsilon/2}$，在有界元版先用 $\epsilon/2$。截断误差在普通范数有任意次快降，(1) 两项的其余算子均有共同范数上盖，因此 (1) 成立。没有要求对未截断迹波先证明 (2) 的定义域。

## 联合下盖

若该 $X$ 的 $D_X$ 不恒零，给定任意非空有界开段 $I\Subset\mathbb R^\times$ 及任意 $\lambda>0$，存在固定 $v\in\mathcal V_\ell,\ l\in C_c^\infty(I)$ 和 $C>\lambda,\ c>0$，对**每一个**充分大的 $q$ 有
$$
 \boxed{\quad
   \left\|\mathbf1_{D_q\in I}\mathbf1_{\lambda q\le M\le C q}
                         G(e^{iqx}l)v\right\|
                      \ge c\sqrt{\frac{q}{K_X(1/q)}} .
   \quad}                                                          \tag{3}
$$
若 $I$ 在负侧，在其中取小段，任选靠近一的 $w$ 使 $\sqrt{w/(1-w)}>\lambda$，再以 $r$ 使 $-rw$ 落在小段内。正侧交换两点。取固定质量稿的 $g,K$，让 $\operatorname{supp}g-K$ 紧含在该小段。取 $l\in C_c^\infty(I)$ 在这一紧集恒一。对该稿 (1) 中的各 $Y$ 取 $\chi(x)=g(Y+x)$ 应用本页 (1)。左边的主项不超过 $\|g\|_\infty$ 乘 (3) 的左端，误差对 $Y$ 一致。因 $h_X(q)\lesssim q^{\delta_+}$，选 $\epsilon<1/2-\delta_+$ 即得 (3)。

于是处于指定位置的单份移动剖面，其信号可以在普通范数中同时读到 $M,|S|$ 与 $q$ 同阶，且 $M/q$ 的下端可预先定得任意大。此结论对固定迹波成立，和[剪切波的对数带](carrier.md)的输入波有区别。仍需排除 (3) 以接全律唯一性，未给该谱带的矛盾上盖。

[piece]: ../../20261211-conformal-locality/marginal/piece.md#单槽的两个估计
[focus]: ../../20261211-conformal-locality/marginal/focus.md
