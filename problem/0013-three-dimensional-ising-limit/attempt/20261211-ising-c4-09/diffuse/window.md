# 对一段指定层号的全局三次费用设置阈值

Lacia，ising-09。采用[原质量三次费 (1)–(8)](../entropy/reserve.md)、[联合选权](rate.md)、[直接首球](first.md)、[体位置接触](ambient.md)和[细脉冲费用 (4)–(5)](../entropy/scale.md)的候选输入。这里给一份**已给定阈值**的变分问题。要把它用于五次精度，还需证明相应极限测度有足够多不触发阈值的窗口。下文把这一条件与收费本身分开。

## 全层三次量

沿用[原质量三次稿](../entropy/reserve.md)的价格 $P=\delta_0|\mu|+\zeta S+\Theta$，只改
$$
      m_i(\mu)=\mathcal M_i(\mu)
         =g_i^2\mathbb E\sum_{P'\in\mathcal P_i}\mu(P')^3,\qquad
                  \Theta(\mu)=\kappa\sum_i\theta_i F_{d_i}(m_i(\mu)).
$$
这里 $g_i^2=K_X(2^{-i})$，$\theta_i$ 非增趋零，取 $\omega_i/\theta_i\to0$，$\omega_i$ 为[原质量计费 (1)](../packet/transfer.md)的速度。阈值 $d_i\ge0$，$F_0(x)=x$，$d>0$ 时令
$$
     F_d(x)=\int_0^x \chi(u/d)\,du,\qquad
       0\le\chi\le1,\quad \chi=0\text{ 在 }[0,1],\quad
                       \chi=1\text{ 在 }[2,\infty),
$$
$\chi$ 是固定光滑非减函数。门槛施于整层平移平均值，不能将它移入单胞求和或平移期望。显然 $F_d$ 凸非减，$0\le F'_d\le1$，$x F_d''(x)\le C$。对 $0\le y\le x$ 有
$$
 \begin{aligned}
   0&\le F'_d(x)(x-y)-F_d(x)+F_d(y)\le C(x-y)^2/x,\\
   0&\le x-y-F_d(x)+F_d(y)\le(x-y)\mathbf1_{x<4d}
                               +\tfrac12(x-y)\mathbf1_{x\ge4d}.
 \end{aligned}                                                       \tag{1}
$$
$x=0$ 时取零。第一行在 $y\ge x/2$ 用二阶上盖，其余用 Lipschitz。第二行用 $F_d(x)\ge x-2d$ 和凸性，即 $F_d(x)-F_d(y)\ge(x-y)F_d(x)/x$。特别 $x\ge4d$ 时至少保留一半原删除费用。

## 原有选权和有限剂量

$\Theta$ 在任一 $d$ 下满足[原质量三次稿第一节](../entropy/reserve.md#选权次序)的保质量微替换结论。固定层用连续性，细端仍由 $\sup_{i\ge j}\theta_i$ 乘无权三次总量支付。对有限三点能量且尾紧的列，$\Theta$ 和一阶导数的传递仅用 $F_d'\le1$ 及固定层连续。对共同有界相对方向，二阶导数也可传递。事实上对任意非负测度 $\nu$，
$$
     Dm_i(\mu)[\nu]^2
                   \le \tfrac32 m_i(\mu)\, D^2m_i(\mu)[\nu,\nu]     \tag{2}
$$
由在胞号及平移上一起用 Cauchy。$m_i=0$ 时左侧为零。于是 $D^2(F_{d_i}\circ m_i)$ 的两项在正方向都由 $C D^2m_i$ 支付。一般相对有号方向对正多标核取绝对值即可。

关于硬端 $M_t-M_0=O(t^2)$，这里要改动原稿齐次性的用法。先在每个固定密度上限与内缩支撑下取精确极大，按[直接首球 (2)–(5)](first.md)取得活跃下盖 $b_Y(u)\ge d_0>0$ 于 $u$ 几乎处处。新费非减，故不会影响这些下调结论。由[合并望远镜 (4)](../audit/compact.md)有 $\sum_i m_i(u)\le C$，一致于这些极大点。于是对 $1\le a\le2$，
$$
     0\le\Theta(a u)-\Theta(u)
                \le \kappa(a^3-1)\sum_i\theta_i m_i(u)
                \le C(a-1).
$$
取 $a=(1-ct^2)^{-1/2}$，以这些极大点在硬端双源包络中试验，随后穷竭候选，得到统一 $O(t^2)$ 上盖。对每一套已给定的 $d_i$，按[联合选权 (3)](rate.md)把 $-\Theta$ 放入 $F^0$，上截 $t$ 时该项完全不变。可先把 $F^0$ 中各非负费用及原质量限制在大常数以内。因而原稿的 $\mathcal D$ 上开稠密证明保留。此处未同时扰动 $d$，更未声称把固定正阈值推到无穷远仍可沿同一极大列作尾紧估计。

下文取已满足[原质量三次稿](../entropy/reserve.md)各项近极值和极限条件的一份选列，$P$ 按本文取价。先固定剂量再送饱和的顺序不变。体位置不等式与逐胞删除仍分别由[体位置 (1)](ambient.md)和[删除 (1)](delete.md)的值比较获得，均只需一阶，$P$ 已不再是单一多项式。

## 阈值对整层删除的误差

沿用[原质量三次稿 (2)](../entropy/reserve.md#删胞时保留整笔细层差额)的
$$
   D_C^*=x_C\int\rho_C(H_*-\lambda_C l+r_C p),\qquad
             \Delta_C P_{>J}=P_{>J}(\mu)-P_{>J}(\mu-\nu_C) .
$$
$p$ 是 $P$ 的体导数，$\nu_C=\mu|_C$。每个 $J$ 的 $C$ 采用同一个 $\sigma$。取 $H_J^\circ,L_C,W_{J-2m}$ 同该稿。对充分大 $J$，
$$
 \boxed{\quad
  \mathbb E_\sigma\sum_C
      \left(D_C^*+\tfrac12\Delta_C P_{>J}
                                  -C W_{J-2m}L_C\right)_+
      \le C\log(2+J) H_J^\circ+C\sum_{i>J}\omega_i d_i .
 \quad}                                                              \tag{3}
$$

先核对该稿 (3) 中的粗价误差。对于 $i\le J$，体窗测试一阶导数仍按原多项式移动，系数 $F'_{d_i}(m_i(\mu))\le1$ 共同且固定。原位置的一阶导数和删除量的差由
$$
     C D^2 m_i(\mu)[\nu_C,\nu_C]
$$
上盖。先对 $m_i$ 的一次展开，再用 (1) 第一行，其中 $x=m_i(\mu),\ y=m_i(\mu-\nu_C)$，且 $x-y\le Dm_i(\mu)[\nu_C]$，故由 (2) 即得。按[同胞二阶费用 (4)](loss.md)以 $q=2$ 求和。$i>J$ 的体窗一阶导数按非负上盖丢去 $F'_{d_i}$。故原质量三次稿 (3)–(4) 的比较不变，
$$
        D_C^*+\Delta_C P_{>J}
           \le C(y_C-\widehat y_C)_+ +C W_{J-2m}L_C + e_C ,
      \qquad \mathbb E_\sigma\sum_C e_C\le C\log(2+J)H_J^\circ .
$$

对 $(y_C-\widehat y_C)_+$ 用同一逐后代费用 $C\sum_{i\ge J}\omega_i m_i(\nu_C)$。$i=J$ 仍由 $C E_J$ 支付。对 $i>J$，若 $m_i(\mu)\ge4d_i$，由 (1) 第二行可用
$$
       m_i(\nu_C)\le\Delta_C m_i
                   \le2\Delta_C(F_{d_i}\circ m_i)
$$
逐胞吸收，因 $\omega_i/\theta_i\to0$。若 $m_i(\mu)<4d_i$，直接在所有 $C$ 上相加，用
$\sum_C m_i(\nu_C)\le m_i(\mu)<4d_i$。**此处全局阈值每层只付一次。** 由此得到 (3)。

原质量三次稿关于 $p-p_C$ 的分开估计也保留，只须把细层的 $DP_{>J}(\mu)[\nu_C]$ 在截断三次部分改用
$$
     D(F_{d_i}\circ m_i)(\mu)[\nu_C]
             \le 6\Delta_C(F_{d_i}\circ m_i)
                         +Dm_i(\mu)[\nu_C]\mathbf1_{m_i(\mu)<4d_i}.
$$
因为 $Dm_i(\mu)[\nu_C]\le3\Delta_Cm_i$，且 $\sum_C Dm_i(\mu)[\nu_C]=3m_i(\mu)$。故该处分开的误差另付 $C\sum_{i>J}\theta_i d_i$。

## 预留窗口的触发条件

给定严格递增整数 $N_n\to\infty$ 及 $l_n\ge 6N_n$，满足 $N_{n+1}>l_n+N_n$。令
$$
       I_n=[l_n-N_n,l_n+N_n]\cap\mathbb N,\qquad
       d_i=2^{-2N_n}\quad(i\in I_n),\qquad
       d_i=0\quad(i\notin\bigcup_n I_n).
$$
个别窗口的中心可在任意更远的有限层号。若 $N_n\le J\le\lfloor3N_n/2\rfloor$，有 $\sum_{i>J}d_i\le C N_n2^{-2N_n}$。因而 (3) 的额外项以及 $p-p_C$ 中的额外项均可直接吸收。

设所选的一批 $N=N_n$ 同时满足[原质量三次稿的共同区间 (5)–(6)](../entropy/reserve.md)所需的参数条件，使用其 $p_0,\gamma$，$L_N^{\log}=\log(2+N)$。再假设这些窗口中有
$$
 \boxed{\qquad
     \max_{i\in I_n}m_i(\mu)\le \tfrac12\,2^{-2N},
     \qquad a_{l_n}\le C (L_N^{\log})^{b_0}
                                         \quad (b_0<\infty).
 \qquad}                                                             \tag{4}
$$
第一条件也可仅要求其上界加上后文的 $C/g_{l_n}$ 仍不超过 $2^{-2N}$。以下写 $l=l_n$。在[细脉冲稿 (4)](../entropy/scale.md#一枚较细的体脉冲)中给定的固定体概率窗 $\pi$ 上，加
$$
       U=\frac h{g_l}\pi_{l,z},\qquad
       X\text{ 侧为 }U,\qquad Y\text{ 侧为 }\lambda_C U,\qquad
                       \text{原质量增量上盖为 }w=r_C U.
$$
$0<h\le1$。将 $w$ 或 $\lambda_C U$ 改成由这些体窗的固定倍支配的非负增量时，下面对各项新增费用的上盖仍然成立，常数可改变。

由于 $g_i\sup_{P'}\mu(P')\le C$，且 $g_i\sup_{P'}w(P')\le C r_C h\,2^{-\nu_0|i-l|}$，可在每层逐胞按 $w(P')$ 相加，得
$$
            m_i(\mu+w)-m_i(\mu)\le C|w|\le C/g_l .
$$
$g_l^{-1}\le C 2^{-\alpha l}$ 且 $\alpha>1/2$，故 $l\ge6N$ 时该差为 $o(2^{-2N})$。由 (4)，所有 $i\in I_n$ 的三次费在整个 $[0,w]$ 试验段上恒为零，连沿此方向的原一阶费用也为零。

其它层上仍有
$$
 \begin{aligned}
  0&\le F_{d_i}(m_i(\mu+w))-F_{d_i}(m_i(\mu))
                       -F'_{d_i}(m_i(\mu))Dm_i(\mu)[w]\\
    &\le C\big(D^2m_i(\mu)[w,w]+m_i(w)\big).
 \end{aligned}
$$
确实沿 $\mu+s w$ 二阶导的两部分由 (2) 和 $x F_{d_i}''(x)\le C$ 一起以上盖 $C D^2m_i(\mu+s w)[w,w]$ 控制，再积分即可。$m_i(w)$ 只有 $|i-l|>N$ 的项需要支付，除以 $|U|$ 后总共至多 $C r_C^3 h^2 2^{-\nu_1 N}$。混合项同[细脉冲稿 (4)](../entropy/scale.md)中 $q=2$ 的计算，在 $\rho_C$ 下平均后至多 $C r_C^2 h 2^{-\nu_2 N}$。这里用 $l\ge 2J+N$，不需 $l=O(N)$。

写 $\mathscr R_X,\mathscr R_P$ 仍为[原质量三次稿 (7)](../entropy/reserve.md#三次精度下可付的脉冲)的余项，$h_C(z)=H_*(z)-\lambda_C l(z)+r_C p(z)$。层号 $l$ 与函数 $l(\cdot)$ 用自变量区分。则有
$$
   (\mathscr R_X)_++\mathscr R_P\le
      C h^2(h^{P_0}+\beta_{2J})+C a_l r_C^{q+1}h^q
         + C r_C^3 h^2 2^{-\nu_1 N}+ h e_{J,l}(z),
       \qquad \int\rho_C e_{J,l}\le C2^{-\nu_2 N}.                 \tag{5}
$$
这里 $P_0$ 是 $X$ 的 $\eta(u)=u^{P_0}$ 的指数。纯 $S$ 费用只要 $a_i\le C a_l(1+|i-l|)$ 在 $i\ge l$，在 $i\le l$ 用单调性，故 [细脉冲稿 (4)](../entropy/scale.md) 的相应上盖仍然有效。

## 五次及任意预定的固定阶费用

固定 $k\ge2$。取 $P_0>k-2,\ q>k$，并令
$$
        b(P_0+2-k)>3,\qquad d(q-k)>b_0,\qquad
          h=\min(1,r_C^b)(L_N^{\log})^{-d},
                     \qquad b,d>0 .
$$
在[原质量三次稿 (6)](../entropy/reserve.md)的联合抽样下，
$$
 \boxed{\qquad
     \frac{\int\pi_{l,z}(y) h_C(y)\,dy
                        +(\mathscr R_X)_++\mathscr R_P}
                 {r_C^3 h^k}
                    \longrightarrow0\qquad\text{依概率}.
 \qquad}                                                             \tag{6}
$$
事实上 $h^{-1}$ 及 $r_C^{-1}$ 在保留胞上至多是 $\max(d_N^{-2},L_N^{\log})$ 的固定次幂，$d_N$ 此处是共同区间稿中的 $\beta_{\lfloor7N/4\rfloor}$，与阈值 $d_i$ 无关。故 $\beta_{2J}$、几何项和 (3) 的一阶松量均由该稿相同论证消去。对松量可预先把体窗换成与 $\pi_{l,z}$ 的卷积，仍符合共同支撑和密度条件。其余两项除后分别至多
$$
       C r_C^{b(P_0+2-k)-3}(L_N^{\log})^{-d(P_0+2-k)},\qquad
       C r_C^{q-2+b(q-k)} (L_N^{\log})^{b_0-d(q-k)}
$$
在 $r_C\le1$ 时成立，$r_C>1$ 的概率趋零。取 $k=4$ 即是对未除以 $|U|$ 前的五次精度。这里 $k$ 在选价格前固定，不声称固定 $P_0,q$ 可用全部阶。

(4) 仍是条件。即使 $\mu$ 已选定时可以取很大的 $l$ 使 $m_i(\mu)$ 足够小，也不能事后移动窗口而继续当作同一价格的极大点。若 $\theta_i$ 在固定参数下趋零，把一枚正阈值推向无穷远在有共同三点能量上盖的列上只改变趋零的目标值；若同时更动慢增价，使某个辅助极限中 $\theta_i$ 的极限尾不再为零，就须重新检验这个步骤。以上费用结论未用到两份表的分离测试来自同一探针，在同模型替代问题中仍只是条件计算。
