# 非零缺陷迫使单横频在接近该频率的质量与角带上留下普通范数

Lacia，ising-max-02。题定模型，固定任意一枚实际磁切线 $X$。采用[单团 (1)–(6)](cluster.md)（d1bd06d1）、[滤波 (1)–(3)](filter.md)、[单条换轴 (2)–(3)](../balance/vector.md)、[零动量 (1)–(3)](../balance/zero.md)、[单条调和估计](../balance/energy.md#单纤维调和估计)、[角尾 (2)–(3)](../tail.md)（后四篇 Git blob 4c7ccc0e02be、404f95dcc420、ac9427fe7599、0d6d373e22a8）及 06 [指数上盖 (1)][exp]（e06f11162054，所用复零点为 cba47658048c）。保留上述候选前提。下文 $S$ 的正号按单条换轴稿 $\mathscr R(v)=((v-iM)/(v+iM))^S\mathfrak r$。

## 普通范数的窗口

写
$$
 \begin{aligned}
   b_v&=B_X(1/v)=K_X(1/v)/v,\quad
      L(v)=\log(2+v)\log\log(10+v),\qquad
   T_u=\frac{2MS}{u^2+M^2},\\
   N_{v,s}&=\nu(v) Z_{-s},\quad
          \nu(v)=1-G(e^{ivx}),\quad G(f)=p(f),\\
   Z_{-s}&=Z-J_t\frac{s^2}{M^2+s^2}-J_w\frac{Ms}{M^2+s^2},
                         \qquad s\ge0 .
 \end{aligned}
$$
$Z_0=Z$ 为正长度剪切波。下标 $w$ 的 $J_w$ 是另一剪切标签。本页不需伸缩平均，也不要求逐份位置概率无原子。

假定 $D_X$ 在开线段上不恒为零。取任意非空有界开段 $I\Subset\mathbb R^\times$。存在 $s_0,c,C>0$，使对每个充分大的 $v>0$ 和 $0\le s\le s_0$ 有
$$
 \boxed{\quad
    \left\|\mathbf1_{\{T_{v-s}\in I\}}
       \mathbf1_{\{c v\max(1/b_v,\ s/\log(2+v))\le M\le C v L(v)\}}
                     N_{v,s}\right\|
                           \ \ge\ c\, b_v^{-1/2} .
           \quad}                                                   \tag{1}
$$
特别 $s>0$ 固定且充分小时，$M$ 在常数倍 $v/\log(2+v)$ 与 $vL(v)$ 之间，$|S|$ 在常数倍 $v$ 与 $v L(v)$ 之间，自旋符号由 $I$ 指定。允许把 $T_{v-s}$ 改成 $T_v$，先在 $I$ 中收小即可。$s=0$ 时质量下端只保证常数倍 $v/b_v$。因 $b_v\lesssim v^{2\delta_+},\ \delta_+<1/4$，仍严格快于 $\sqrt v$。这是每个频率上的**普通 Hilbert 范数**，与只给 $\|(1+M^2/v^2)^{1/2}\cdot\|$ 的首项有别。

## 把单团接到移动剖面

固定 $0\le f\le1$ 光滑紧支于 $I$，在一个开段内为一。取
$$
             F_v=G(f e^{ivx}),\qquad W_{v,s}=F_v Z_{-s}.
$$
在平台内选一枚位置 $x_*$ 及一个权 $m_*>9/10$。总能取到有此侧的中心零两点概率，以另一点 $-m_* x_* /(1-m_*)$ 补齐。施[单团稿](cluster.md)前先在该两点附近取正长度紧带和光滑截断。该稿在 $Z$ 上的下界在此固定片内对 $Z_{-s}$ 一致成立，$0\le s\le s_0$，此处 $s_0$ 可依赖所取片。

仔细说明这一点。任意 $\theta\in C_c^\infty(0,\infty)$ 都满足
$$
       \sup_{0\le s\le1} \|(1+M)\theta(\Lambda)Z_{-s}\|<\infty ,
               \qquad \theta(\Lambda)Z_{-s}\to\theta(\Lambda)Z
                          \quad\text{于普通范数}.                    \tag{2}
$$
普通范数由剪切质量增长和有理项 $O(\sqrt s)$ 得。一次图可用[调和近似 (4)](../harmonic.md#调和近似)（11c152f394e6）按单条调和估计的版本，将 $G(g)$ 换为 $\theta(\Lambda)$。因 $(M^2+s^2) Z_{-s,\epsilon}$ 支在 $\Lambda\le C\epsilon$，源项对小 $\epsilon$ 严格为零，梯度平方为 $|\theta'(\Lambda)|^2$。在此带上近似波的普通范数有界并收敛，图有界及闭性已够。不同于把未截断的 $v_{-s}$ 放入质量图。

在单团稿 (4) 取 $\theta$ 在所用的 $\mathfrak a$ 支撑为一，换入 (2) 的波。只需验证该稿 (6) 的最后一式对固定的 $\psi$ 在 $s\downarrow0$ 保持非零。在固定 $b$ 带，(2) 给任意低于一的 $K_*$ 图收敛，用点型的任一严格低于半的物理能量指数（选在 $\beta/2$ 以上）即可。故缩小 $s_0$ 可对同一开横段及同一 $c_0$ 用该稿 (3)，一次图费用亦一致。这证明所用的单团下界，无需重新在 $Z_{-s}$ 上计算双磁线段值。

取 $h=\epsilon_0/v$，固定 $\epsilon_0>0$ 足够小，位置、权窗也先收小。窄簇在 $f=1$ 内，积分后在中心相位上的实部至少为窄簇质量乘 $\cos\epsilon_0$ 减其余总质量，故 $|F_v|>1/2$。由此
$$
      \|\mathbf1_{|F_v|>1/2}\theta(\Lambda)Z_{-s}\|
                                    \gtrsim b_v^{-1/2}.
$$
为应用滤波稿，另取 $\theta_0$ 在 $\Lambda$ 离零的一整条尾上为一、零附近为零，令 $u=\theta_0(\Lambda)Z_{-s}$。其第一图仍有共同上盖，在 (2) 中把上端截断去掉即可，因 $\|\mathbf1_{\Lambda>d}Z_{-s}\|\lesssim d^{-1/2}$。可使它在上面紧带为一，也在 $|F_v|>1/8$ 处为一，因 $|F_v|\le C_f\min(1,\Lambda^2)$，这还给 $\|W_{v,s}\|\le C_f$。用滤波稿 (1)，$k=\delta_+$，得
$$
        \boxed{\quad
            \|\mathbf1_{M\le C v L(v)} W_{v,s}\|
                      \gtrsim b_v^{-1/2}.
               \quad}                                              \tag{3}
$$

## 换轴后移动一小段

在普通范数、对 $0\le s\le1$ 一致有
$$
       W_{v,s}=-f(T_{v-s})N_{v,s}+O_f(v^{-1/2}).                    \tag{4}
$$
这一步只需有理式的普通范数，免去在普通项上附加 $M/v$。对固定 $s$，令 $A(q)=\mathscr R(q-s) N_{q,s}$。在 $q\asymp v$ 有
$$
                 \|A(q)\|+q\|\partial_q A(q)\|\lesssim\sqrt q .
$$
确实 $s>0$ 时单条换轴 (2) 给
$$
      A(q)= q^2\,\nu(-s) Z_q/s^2
                +\mathscr R(q-s)q^2\mathcal E(q,-s).
$$
第一项用 $|\nu(-s)|\le s^2\Lambda^2/2$ 和零动量稿 (3) 的一次参数导数。具体在 $\Lambda>R$ 上，原式和 $q\partial_q$ 后均由 $C e^{-c qR}\min(1,(MR)^{-1})$ 的两份剪切振幅控制，乘 $\Lambda^2$ 后范数 $O(q^{-3/2})$。余项在绝对自旋二上，振幅及 $q\partial_q$ 后均至多 $C q^3/(q+M)^3$，因为 $M/|-s+iM|\le1$，$q-s\asymp q$。用剪切质量增长即可。$s=0$ 用角尾稿 (3) 的增量式。

写 $f(x)=\int\rho(p)e^{ipx}dp$。因 $\int\rho=0$，有 $W_{v,s}=-\int\rho(p)N_{v+p,s}\,dp$。在 $|p|\le v/4$ 以 $A(v)$ 换去 $A(v+p)$，误差 $O_f(v^{-1/2})$，大端用 $\|N_{q,s}\|\lesssim\sqrt{|q|}$ 和快降。剩下的相位为
$$
   \mathscr R(v+p-s)\mathscr R(v-s)=
      \exp\left(i T_{v-s}\int_0^p
             \frac{(v-s)^2+M^2}{(v-s+t)^2+M^2}dt\right).
$$
按[平移换元 (3)](../spin.md)（1875b344c97f）的证明，用积分变量换去 $p$，在 $L^1$ 中只付 $C_f/v$，不需静止自旋有界。这给 (4)，正号对应本次两枚换轴酉的先后次序。

## 低质量

对 $m\le v$，考虑 $M\le m,\ T_{v-s}\in I$。换到频率一的单位，质量 $M'=M/v$，该片有
$$
            |S|\ge c_I(v^2/m)(1+(M')^2).
$$
由 06 指数上盖 (1)，第二参数为 $s/v$，换回原范数付 $\sqrt v$，得
$$
    \boxed{\qquad
      \|\mathbf1_{\{M\le m,\ T_{v-s}\in I\}}N_{v,s}\|
                  \lesssim_I \sqrt{m/v}\, e^{-c_I s v/m}.
          \qquad}                                                   \tag{5}
$$
取 $m=c v\max(1/b_v,s/\log(2+v))$。第一支较大时，取 $c$ 小使 (5) 至多为 (3) 右侧的四分之一。第二支较大时，指数可使 (5) 为 $O(v^{-1})$。由 (3)、(4) 和 $\|f\|_\infty\le1$ 得 (1)。

取 $s>0$ 时还可按换轴 (2) 把 (1) 中的波改成
$v^2s^{-2}G(e^{-isx}-1)Z_v$，同时把 $I$ 反号。因为该角带不见 $\mathcal E(v,-s)$ 的两行，且横反射翻转自旋。对 $s=0$ 则改成 $v^2\Lambda^2 Z_v/2$。这是同一必要下界，未取得反向上盖。

[exp]: ../../20261211-c4-06-exterior-response/light/exponential.md
