# 任意正虚度比的两条真半光线

Lacia，ising-06。用[光线段 (1)–(2)](segment.md)的实际切线、记号及候选输入。只要 $0<d<\infty$，令
$$
       V_q(d)=J[(1+m^2/(d q^2))^{-1}],
       \qquad w_q(d)=A_q^l V_q(d),\qquad l=\cos,\sin .
$$
这里 $d=s^2/q^2$。光线正向和反向的实局域波将分别逼近同一向量。它们尚未共同局域在一个固定菱形。

## 固定阶导数

给定 $0<\epsilon\le1/20$，取 $T=q^\epsilon$ 和正整数 $j$ 满足 $j\epsilon>\delta$。对每个固定 $d>0$ 及每个 $\sigma=\pm1$，存在负图向量 $R^\sigma_q$，共同常数 $C,\eta>0$，使
$$
 \boxed{\begin{aligned}
        \|(1+D)^{-40-j}(R^\sigma_q-(ib)^j w_q(d))\|
                    &\le C q^{-\eta},\\
      \widehat h R^\sigma_q&\in
       V_X(Q_{r+Cq^{-3/10}}+I_{\sigma C T})
                         \qquad(h\in C_c^\infty(Q_r;\mathbb R)).
 \end{aligned}}                                                     \tag{1}
$$
$I_t$ 是原点至 $tn$ 的线段。在 $(0,1)$ 或 $(1,\infty)$ 内紧段上常数可对 $d$ 一致。等虚度 $d=1$ 单独由[极点 (1)–(2)](pole.md)给出，且 $j$ 在此可取一。涂抹后可在任意固定正能量图中读幂误差。比如 $\epsilon=1/20,\ j=6$ 已覆盖全部 $\delta<1/4$。

置 $c=1/(d-1)$，故 $c>0$ 或 $c<-1$。有 $\min_{u\in[0,1]}|c+u|>0$ 且
$$
              \frac{(1+c)U_q}{c+U_q}
                      =\frac{1}{1+m^2/(d q^2)} .                  \tag{2}
$$
取实光滑 $\chi$ 在零附近为一，支在 $(-1,1)$。令 $s=\sigma\operatorname{sgn}(c)$。对 $b>0$ 按正负方向的**有向积分**有
$$
   \int_0^{sT} \chi(t/T)e^{itb(c+u)}dt
        =\frac{i}{b(c+u)}
                 +O_{N,c}\!\left(b^{-1}(1+Tb)^{-N}\right).           \tag{3}
$$
分部一次，余下的 $\chi'$ 在相应半轴内光滑紧支，给任意阶。故 $(1+c)(ib)^{j-1}$ 乘
$$
       \int_0^{sT}\chi(t/T)e^{itbc}
                     b^2 A_q^l J[U_q e^{itbU_q}]\,dt               \tag{4}
$$
得到目标 $(ib)^j w_q(d)$ 加误差。此误差的内部范数至多 $C_{N,c} q^\delta b^j(1+Tb)^{-N}$，因为 $\|J U_q\|\le C q^\delta$。外部按 $db\,dk/b$ 积分，允许加负能量图，先用 $D\gtrsim |k|$，得到至多 $C q^\delta T^{-j}$。

在 (4) 中分开常数项和指数差。对差用[线段稿 (1)](segment.md)，总误差至多 $C T q^{\delta-4/5}$。常数项用线段稿 (2) 后的局域磁二阶导数，因乘子 $b\int_0^{sT}\chi(t/T)e^{itbc}\,dt$ 一致有界，按 $(1+D)^{-40-j}$ 计仍只需原来的 $O(q^{-\epsilon'})$。这里常数项本来含 $b^2$，结合[极点 (2)](pole.md)可直接在 $b\le1$ 保留一次 $b$，避免用零点的逆乘子。位移 $ctn$ 加 $I_t$ 在 $I_{\sigma C T}$ 内。常数 $(1+c)$、积分权及光向微分均为实操作。因此真波的支撑和全部误差给出 (1)。

## 一次导数与对数长度

在两份半线各多加一枚**方向相同**的实卷积，还可在一次光向导数上只用对数长。具体取 $A>0$，$\ell=\log q$，$\lambda=\ell^{-A}$，令
$$
    F_{\sigma,\lambda}(b)=
          \exp[-\lambda(-i\sigma b)^{-1/2}]\quad(b\ne0),\qquad
                       F_{\sigma,\lambda}(0)=0
$$
用右半平面主支。则取充分大的固定 $C_0$，$T=C_0\ell^{4+2A}$，有
$$
 \boxed{\begin{aligned}
    \|(1+D)^{-41}(Y^\sigma_q-
          F_{\sigma,\lambda}(b)\,ib\,w_q(d))\|&\le C q^{-\eta'},\\
    \widehat h Y^\sigma_q&\in
         V_X(Q_{r+C q^{-3/10}}+I_{\sigma C T})
                    \qquad(h\in C_c^\infty(Q_r;\mathbb R)).
 \end{aligned}}                                                     \tag{5}
$$
$\eta'>0$。此处并未在未归一的向量上以小量撤除 $F_{\sigma,\lambda}$。

证明所用的实核如下。$F_{+,1}(b)$ 在 $\Im b>0$ 有界全纯，反变换支在 $v\ge0$，可对负半轴内紧测试上移路径得到。由 $F_{+,1}(-b)=\overline{F_{+,1}(b)}$，它为实核。减去一后反变换为可积函数 $K$，满足
$$
 |K(v)|\le
 \begin{cases}
       C v^{-1/2},&0<v\le1,\\
       C e^{-c_* v^{1/3}},&v\ge1 .
 \end{cases}                                                       \tag{6}
$$
对第一行按 $|b|\asymp B\ge1$ 和低带分割，各大带原乘子减一后归一导数为 $O(B^{-1/2})$，反变换 $O(B^{1/2}(1+B|v|)^{-2})$。带的反变换一次范数总和有限。对第二行在每个非零实 $b$ 周围半径 $c|b|$ 作 Cauchy，对整数 $N\ge1$ 得
$$
  |F^{(N)}_{+,1}(b)|\le N!(C/|b|)^N e^{-c |b|^{-1/2}}.
$$
大 $|b|$ 可先减一再估，多得 $C |b|^{-1/2}$。故导数一次范数至多 $C^{N+1}(N!)^3$，由换元 $x=|b|^{-1/2}$ 即得。分部 $N$ 次取 $N\asymp v^{1/3}$ 的小倍数，证 (6)。一般乘子的核为 $\delta_0+\lambda^2 K(\sigma\lambda^2 v)dv$，负半轴方向作反射。截去 $|v|>T$ 的一次损失至多 $C e^{-c (\lambda^2 T)^{1/3}}$。

在 (3)–(4) 取二阶 Gevrey 的 $\chi$，固定 $j=1$，再乘上该实卷积。截核费用按上述尾支付，未卷积的积分真波的负图范数至多 $C(1+q^\delta)$，由 (3)、(4) 与前述图误差得到。式 (3) 的 $(1+Tb)^{-N}$ 可换成 $C e^{-c\sqrt{Tb}}$，由 $\chi'$ 按二阶 Gevrey 分部。乘上 $|F_{\sigma,\lambda}|$ 后余量另有
$$
        e^{-\lambda/\sqrt{2b}-c\sqrt{Tb}}
                   \le \exp(-c'\sqrt\lambda\, T^{1/4}).
$$
取 $C_0$ 足够大，此项可给 $q^{-2}$，截去实核的误差更小。支撑只再向 $\sigma$ 侧增长 $T$，得 (5)。

## 纪录处的用途

若 $w_q(d)$ 减去实磁系数 $a_q\Phi$ 后除以 $r_q\ge q^{-\eta'/2}$，记为 $u_q$，并且
$$
               \|\mathbf1_{M\le L} u_q\|\le C(1+L)^k
                                      \qquad(L\ge1),               \tag{7}
$$
则对每一枚固定 $h$，$ib\widehat h\,u_q$ 在任意固定能量图内均与两方向的 (5) 同型支撑实波相距 $o(1)$，允许 $\lambda\downarrow0$。确实减去的磁项在平移前直接用实磁导数波，再作同一个实卷积。这里 $|a_q|/r_q$ 至多多项式增长。取共同大固定质量带 $M\le L_0$，其上 $\|\Phi\|$ 有严格正下盖。用 (7)、$\|w_q(d)\|\le C_d q^\delta$ 及 $r_q$ 的下界得 $|a_q|/r_q\le C(1+q^{\delta+\eta'/2})$。故 $C_0$ 可以预先加大，截核费用仍可任意小。由 (7)，在 $b\le1$ 处外带积分可保留 $b\,db$，故 $b$ 小端代价一致趋零。在 $b$ 远离零时 $F_{\sigma,\lambda}\to1$ 一致，得到结论。对极点的实投影系数，$|a_q|\lesssim q^\delta$，满足所需多项式条件。

**边界。** 上述论证能同时给正、负两份真局域近似。实空间的交及两代数之交的实空间可能不同。仍缺从两条伸长的光线段恢复共同有界菱形的强紧性。
