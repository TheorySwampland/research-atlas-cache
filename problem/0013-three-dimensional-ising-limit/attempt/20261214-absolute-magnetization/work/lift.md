# 从移动角表回到固定物理角

采用[圆角势 (5)–(7)](fillet.md)、[角度传输 (1)–(3)](transport.md)、[正多边形 (1)–(10)](polygon.md)、[内探头 (6)–(8)](inner.md)、[有限伸长的净损失 (2)](finitearm.md)及各自候选前件。所有半径在形成势以前已经按格步计。本页只用零直长。固定 $0<\alpha<1/8$，$k=k_\alpha$，选择能同时使用上述各页的充分小固定 $p>0$。

## 两个独立的倍率

取 $I=(-\log 4,\log 6)$，$\langle\cdot\rangle$ 表 $I^2$ 上归一 Lebesgue 积分，倍率记为 $a=e^\xi,b=e^\zeta$。写
$$
 \begin{aligned}
   H_\epsilon(t,\xi,\zeta)&=
            \Psi_{\epsilon,0}(e^{t+\xi},e^{t+\zeta}),\\
   A_\epsilon(t,\xi,\zeta)&=(k*H_\epsilon)(t,\xi,\zeta),\qquad
                M_\epsilon(t)=\langle A_\epsilon(t)\rangle,\\
   D_\epsilon&=k*(S^{m_\epsilon^*}-x),\quad
   C_\epsilon=k*S^{h_\epsilon},\quad
   Z_\epsilon=\langle\mathcal W_\epsilon\rangle .
 \end{aligned}
$$
$Z_\epsilon$ 此处表示两端圆角余量的卷积，原格单帽按角分布的量仍写 $Z_v(t,\theta)$。$m_\epsilon^*=m_\epsilon-C_0(p+\epsilon^{1/12})h_\epsilon$，$h_\epsilon=\min((\theta/\epsilon)^p,\epsilon/\theta)$。由表达式直接可见 $m_\epsilon^*$ 随 $\epsilon$ 减小非降，取 $p,\epsilon$ 足够小即可。$C_0$ 选到[角度传输 (3)](transport.md)能保留两份正余量。$H_\epsilon$ 和 $A_\epsilon$ 本身关于 $\epsilon$ 非降。

有常数 $v_*,c,C,\nu>0$，对每个充分小的 $\epsilon_0>0$ 有时刻 $T(\epsilon_0)$，当 $t\ge T(\epsilon_0)$，$\epsilon_0\le\epsilon\le\epsilon_*$，则
$$
 \begin{split}
       D_\epsilon(t+\xi)&\ge-C\epsilon^\nu
                                    \qquad(\xi\in \bar I),\\
  \partial_t M_\epsilon -v_*\partial_{\log\epsilon} M_\epsilon
         &\ge c(Z_\epsilon+C_\epsilon)-C\epsilon^\nu,\\
  \partial_t M_\epsilon&\ge c[Z_\epsilon+k*S^{m_\epsilon^*}]-C .
 \end{split}                                                        \tag{1}
$$
第二式亦适用于沿任一对数速度绝对值不超过 $v_*$ 的路径求导。第三式不须晚时刻。时间一律作卷积后读取。以下说明第一式，避免把不带收敛速度的极限传递用于随时间选取的小长度。

令 $J$ 为[正多边形](polygon.md)中幂指数 $1/4$ 的斜率平均。按该稿 (1) 及 $S^{m_\epsilon^*}\ge S^{m_0}/2$，只要 $k*S^{m_\epsilon^*}$ 有一固定上盖，就有统一的 $k*J$ 上盖。对 $0<v<1$，
$$
      k*S^{m_\epsilon^*}
           \ge k*F(\cdot;v)/v
             -C \epsilon^\delta(1+k*S^{m_0})/v ,
         \qquad F(t;v)=F_{\exp t}(v\exp t).
$$
这是因为 $v S^m\ge F^m(\cdot;v)$，且 $F-F^m$ 随长度非降。固定 $\epsilon$，取 $v=\epsilon^{\delta/2}$。若 $D_\epsilon$ 的晚时刻下极限不大于一，可在有界卷积的列上转到真实磁极限 $X$。由[接触的内紧传递](../../20261214-fixed-point-subtraction/work/transfer.md)，$k*F(\cdot;v)/v$ 的下极限至少是[有限伸长稿](finitearm.md)的 $L_X(v)$。该稿自 (3) 起适用，因为
$$
      F(t;u)\le C u^{1-1/4}J(t),\qquad 0<u<1 .
$$
其证明只需 $2\alpha-1+1/4<0$ 及固定的卷积上盖。由该稿 (2) 和条带率传递，下极限至少是对应的 $k*x$ 极限减去 $C v^{\nu_0}$。因而 $\liminf_{t\to\infty} D_\epsilon(t)\ge-C\epsilon^\nu$，可取 $\nu<\min(\delta/2,\nu_0\delta/2,1/32)$。另一情形自动成立。对二幂 $\epsilon$ 取晚时刻，用角权单调补齐相邻值，最后在 $[\epsilon_0,\epsilon_*]$ 上只需有限个时刻。给 $I$ 所需的时间平移留足余量，得第一式。

在[角度传输 (3)](transport.md)中用正多边形稿 (1) 上盖 $k*\bar F$。卷积在固定平移范围内对非负量只变固定倍。因此可先从主项保留固定比例的 $D_\epsilon$，余项中用 $k*S^{m_\epsilon^*}=D_\epsilon+k*x$，$k*x$ 一致有界。这证明 (1) 后两式。对两倍率分别作导数也有
$$
 \begin{split}
  \partial_\xi A_\epsilon(t,\xi,\zeta)
     &\ge\frac\pi2 D_\epsilon(t+\xi)
                      -C\epsilon^{1/32}(1+k*\bar F(t)),\\
  \partial_\zeta A_\epsilon(t,\xi,\zeta)
     &\ge\frac\pi2 D_\epsilon(t+\zeta)
                      -C\epsilon^{1/32}(1+k*\bar F(t)).
 \end{split}                                                        \tag{2}
$$
在 (2) 各自所需的 $W$ 可先舍去。用任意有界的非负紧支倍率测试，对一端作分部即可。对固定时间窗，(5) 的单根和力矩表达式有局部可积上盖，故可按绝对连续代表或弱偏导使用，且 $\partial_t A_\epsilon=\partial_\xi A_\epsilon+\partial_\zeta A_\epsilon$。由 (2)、(1) 第三式和正方形上的一范数 Poincaré 不等式，
$$
   \langle |A_\epsilon(t)-M_\epsilon(t)|\rangle
            \le C [\,C_1+\partial_t M_\epsilon(t)\,] .              \tag{3}
$$
确实先控制两偏导负部，再用其和的积分控制正部。在 (1) 的晚时刻，还可以把右边换成 $C[\partial_t M_\epsilon+C_2\epsilon^\nu]$。

## 严格增量与取等

若 $\epsilon_j\downarrow0,t_j\to\infty$，则
$$
     \liminf_j \partial_t M_{\epsilon_j}(t_j)\ge0 ;
$$
当 $Y_{t_j}$ 与伸缩固定集保持给定正距时，下极限严格为正。确实若导数有上盖，则由 (1) 第三式和正多边形的上盖，误差趋零。按[内探头 (7)](inner.md)对每个固定时间平移取下盖，非负下极限或严格正下极限由净损失给出。若中心磁律极限非固定，其每个伸缩像也非固定。负部有界，按倍率积分即可。也可对
$\partial_t M_\epsilon-v_*\partial_{\log\epsilon}M_\epsilon$
使用相同论证。

若再有 $\partial_t M_{\epsilon_j}(t_j)\to0$ 及 $Y_{t_j}\to Q$，则 $Q$ 固定，$i_*=i_Q(2)=c_1(Q)$，并有
$$
 \begin{split}
    Z_{\epsilon_j}(t_j)+C_{\epsilon_j}(t_j)&\to0,\\
    k*|S^{m_{\epsilon_j}^*}-i_*|(t_j)+k*|x-i_*|(t_j)&\to0,\\
    k*|F(\cdot;v)-F_Q(v)|(t_j)&\to0\qquad(v>0).
 \end{split}                                                        \tag{4}
$$
用上述下盖与正项，先知积分中各非负余量相加趋零。取一条固定平移使 $D_{\epsilon_j}$ 在抽取子列上趋零，再用[内探头 (8)](inner.md)恢复截角量。中心处与任意固定平移后指数核之比均有界，可将绝对误差传回中心。对每个子列都能作此证明。由[正多边形 (1)](polygon.md)补回两端即得完整 $F$。用三份 $F$ 得全部有限两臂。固定长度的紧段一致性由非降凹性及有限点网得到。没有把 $y$ 本身换成一范数收敛的量。

## 所需的时间窗和角度窗

下面取
$$
     t_j\ge T(\epsilon_j)+2L_j,\qquad
     L_j=10(1+v_*^{-1})(1+|\log\epsilon_j|),
$$
并在 (4) 的列上另要求
$$
     \sup_{|u|\le L_j}
         |M_{\epsilon_j}(t_j+u)-M_{\epsilon_j}(t_j)|\to0 .          \tag{5}
$$
[下降区间的选取](closure.md)将给出此种列。对任何固定小角上限 $\eta$，在 $|u|\le2$，
$$
     0\le M_\eta(t_j+u)-M_{\epsilon_j}(t_j+u)
                      \le C\eta^\nu+o_j(1).
                                                                    \tag{6}
$$
左边用角度单调。右边从 $t_j+u$ 的 $\eta$ 出发，以对数速度 $-v_*$ 降到 $\epsilon_j$，沿路使用 (1)。总负误差至多 $C\eta^\nu/(v_*\nu)$，到达时间仍在 (5) 内。这里的负误差按**当前口径**积分，不乘整个窗口长度。

由 (6)，在 $[t_j-1,t_j+1]$ 积分 (1) 第二式，$\partial_{\log\eta}M_\eta\ge0$，而两个非负卷积在单位时间内可比，得到
$$
        \limsup_j [Z_\eta(t_j)+C_\eta(t_j)]\le C\eta^\nu .          \tag{7}
$$
对 $\beta\in[\eta/4,\eta/3]$ 用任一归一、密度至多 $C/\eta$ 的平均。由于 $V_\eta$ 在此窗有 $c_p/\eta$ 下界，所用倍率在 $I^2$ 内有有界密度，则
$$
          \limsup_j\mathbf E\,\frac{W_R(\beta)+W_r(\beta)}{\beta}
                         \le C\eta^\nu .                           \tag{8}
$$
这里 $R,r$ 是固定物理倍率乘 $e^{t_j}$。从 $k$ 平均去到固定倍率平均时，可把 $(\xi,\zeta)$ 同时平移极小量，在仍属于 $I^2$ 的测试内紧段换元，再用核在此段的正下盖。这一论证只用非负性。单个倍率的其它非负上盖也同样传递。


## 换回物理倍率

设未作角平均的量为
$$
 H^\beta(t,\xi,\zeta)
       =\tfrac12[b(R)+b(r)]+\pi U_{R,r}(\beta,l=0),\qquad
             R=e^{t+\xi},\quad r=e^{t+\zeta}.
$$
取 $I^2$ 内固定的光滑紧支概率密度 $\chi$，另取光滑紧支时间概率密度 $\varphi$。仍在 $\beta\in[\eta/4,\eta/3]$ 上用如前的角窗。则
$$
 \boxed{\quad
  \lim_{\eta\downarrow0}\limsup_j
     \left|\int\chi(\xi,\zeta)\varphi(s)
             \,\mathbf E_\beta H^\beta(t_j+s,\xi,\zeta)
                 ds\,d\xi\,d\zeta-M_{\epsilon_j}(t_j)\right|=0 .
        \quad}                                                      \tag{9}
$$
这里不预设 $M_{\epsilon_j}(t_j)$ 自身有下界。$\varphi$ 可取在很短的固定段，以便其它倍率仍在 $I$ 内。

由 (3) 晚时刻版本，可把 $M_{\epsilon_j}$ 换成对 $\chi$ 平均的 $A_{\epsilon_j}$，误差 $o_j(1)$。为把 $k$ 换成 $\varphi$，先说明未作时间卷积时的变分。若 $g\ge0$ 且它及前两阶导数的绝对值均由 $C_g k$ 上盖，则
$$
    \liminf_j \int\chi\,g(s)
           \partial_s H_{\epsilon_j}(t_j+s,\xi,\zeta)
                            ds\,d\xi\,d\zeta\ge0 .                 \tag{10}
$$
用[圆角 (5)](fillet.md)作角度分部，保留或丢掉非负项。对[角表 (BX)–(BY)](arc.md)的点态式 (BY) 用 $g$，余项 $R_\beta$ 非负，直接用 $C_g k$ 和 (BX)。角移项和第二组角误差合计至多为
$$
   C'_g\left[\epsilon_j^{1/32}(1+k*\bar F)+
                       (p+\epsilon_j^{1/12})k*S^{h_{\epsilon_j}}\right]
$$
在各自倍率处的值，故由 (4) 消失。主项 $\int_0^{2\theta} V_{\epsilon_j}$ 和 $m_{\epsilon_j}^*$ 之差也只付 $C S^{h_{\epsilon_j}}$。当 $\theta\ge\epsilon_j$ 时前者为一，其余角上二者均在 $[0,C(\theta/\epsilon_j)^p]$ 内。故 (4) 的绝对误差即给 (10)。这对任一有界非负倍率权都适用。用 $g=k$ 并以补权凑成 $I^2$ 上的均匀权，由 $\partial_t M_{\epsilon_j}(t_j)\to0$ 得 $\chi$ 上的 $k$ 积分趋零。

令 $g_0(s)=\int_{-\infty}^s(k-\varphi)$。两尾的原函数由 $C k$ 上盖，故在 (10) 用 $Ck\pm g_0$，即得 $g_0$ 作测试时积分趋零。分部便可把 $k$ 换成 $\varphi$。尾截断由[圆角势的多项式上盖](fillet.md)逐列去掉。

最后，对 $\epsilon/\eta$ 充分小，统一有
$$
       0\le H^\beta-H_\epsilon\le C_p(H_\eta-H_\epsilon),
                       \qquad\eta/4\le\beta\le\eta/3 .             \tag{11}
$$
事实上设 $P_d(x)$ 为密度 $\rho_d$ 的右尾概率。相对于非负测度 $d_x H^x$，前一差的权为 $\mathbf1_{x\le\beta}-P_\epsilon(x)$，后一差为 $P_\eta(x)-P_\epsilon(x)$。在 $x<\epsilon$ 用
$1-P_\eta(x)\le C(\epsilon/\eta)^p[1-P_\epsilon(x)]$；在 $\epsilon\le x\le\beta$ 用 $P_\eta(x)\ge c_p>0$。若有原子可取单侧版本再对角窗平均。$\chi\varphi$ 由固定常数倍的均匀倍率密度乘 $k$ 上盖，故 (6) 给换入 $H^\beta$ 的平均误差至多 $C_{\chi,\varphi}\eta^\nu+o_j(1)$，即得 (9)。

## 供闭环计算使用的输入

在 (4)–(5) 下，[零直长闭环 (85)](disk.md)的两份误差在所需的内紧倍率平均上均按绝对值趋零，极限顺序同 (9)。对第一份，$\theta\ge\beta/2$ 时 $m_{\epsilon_j}^*\to1$ 一致。在 $\theta\le\beta/2$ 上由 $\beta\le\eta/3$ 得
$$
          m_{\epsilon_j}^*-m_\eta^*\ge c_p m_{\epsilon_j}^*
$$
当 $\epsilon_j/\eta$ 充分小。$\theta<\epsilon_j$ 时比较两幂，其余部分靠近 $\epsilon_j$ 时 $m_\eta^*$ 可任意小，远离时 $m_{\epsilon_j}^*$ 可任意接近一，而 $m_\eta^*\le 6^{-p}$。由 (4) 和 (1) 第一式，
$$
       \limsup_j k*(S^{m_{\epsilon_j}^*}-S^{m_\eta^*})(t_j)
                                                    \le C\eta^\nu .
$$
故删去 $\theta\le\beta/2$ 后有 (85) 第一式。第二式由[角度传输 (2) 证明中的单角上盖](transport.md)取 $\gamma=\beta$。此时 $k*\bar F$ 有界，$\beta\int_{c\beta}^{\pi/2} Z_\infty(\phi)d\phi/\phi$ 与 $\int_0^{\beta/2}\phi^{1/12}Z_\infty d\phi$ 均由 $C S^{h_\eta}$ 支付，卷积后由 (7) 消去。$W_s/\beta$ 的上盖已是 (8)。

[固定内角的短扫条件 (9)](interior.md)也成立。对固定 $d>0$ 和任意小的固定 $v>0$，
$$
 \int_d^{\pi/2} Z_v\,d\theta
      \le\frac{S^{m_{\epsilon_j}^*}-j_v^{m_{\epsilon_j}^*}}
                    {\inf_{\theta\ge d}m_{\epsilon_j}^*(\theta)} .
$$
由截角量收敛及从 $v$ 到 $2v$ 的割线，右边核平均的上极限至多为 $i_*-[F_Q(2v)-F_Q(v)]/v$，随 $v$ 趋零消失。倍率紧段内可将 $v$ 放大固定倍，由反射得完整内角。故该稿自 (9) 得到的薄环远部 (8)、内角传递和短扫自身成本消失都能使用，无须另取该稿 (6) 的对数直长表。由 (4) 对可数长度表及紧倍率窗抽取几乎处处收敛，再用[完整分片恢复](../../20261214-fixed-point-subtraction/work/saturate.md)与[曲切口接回](../../20261214-fixed-point-subtraction/work/restore.md)及其同题前件。实际比较盘最后只用固定有限臂，可在非例外半径选择。需要对半径积分时用 (4) 的一范数收敛，在固定倍率几何中也可对终端盘在正紧倍率段内平均，用所得统一上盖控制参数尾部。
