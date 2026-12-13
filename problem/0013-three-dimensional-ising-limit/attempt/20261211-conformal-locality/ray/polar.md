# 纯剪切扣除后的解析尺度谱

Lacia。采用[复三槽 (1)、(7)](complex.md)、[联合带宽 (1)](width.md)、03 [全倍率比 (1)–(5)][profile] 及 02 [尺度增量 (2)][derivative]与[回归平衡 (7)][return]的候选输入。以[回归稿 (2)](weight.md)的 $m$ 平均，可有无穷总质量。沿 03 的 $j(X)=-729\mathfrak f(X)/(16a_0(X))$，注意 $j$ 在固定轨道上不必为零。写 $\sigma=\pm1$，
$$
 \begin{gathered}
   F_X(\sigma u,v)=u^{-2}c_X(\nu(\sigma u)Z_v),\qquad
   K_X(\sigma u,v)=\frac{1+(\sigma u-v)^2F_X(\sigma u,v)}
                             {(\sigma u+v)^2},\\
   F_{*,X}(\sigma u,v)=-\frac1{(u+v)^2}
       +4j(X)\mathbf1_{\sigma=-1}\frac{uv(u-v)^2}{(u+v)^6},\\
   K_{*,X}(\sigma u,v)=\frac{4uv}{(u+v)^4}
                     (\mathbf1_{\sigma=1}+j(X)\mathbf1_{\sigma=-1}).
 \end{gathered}
$$
令 $u,v>0$，$t=\log(v/u)$。下列二式只对**差**积分，
$$
    f_\sigma(t)=uv\int(F_X-F_{*,X})(\sigma u,v)\,dm,\qquad
    k_\sigma(t)=4uv\int(K_X-K_{*,X})(\sigma u,v)\,dm .
$$
二者定义良好、实偶，存在 $\epsilon>0$，使
$$
 \boxed{\quad
   |\partial_\xi^j\widehat f_\sigma(\xi)|+
   |\partial_\xi^j\widehat k_\sigma(\xi)|
                 \le C_j e^{-(\pi/2+\epsilon)|\xi|}\quad(j\ge0).
 \quad}                                                            \tag{1}
$$
符号与[概率平均](mellin.md)的同名函数有别。此处没有对扣除后的谱断言正性。记 $A=\int(1+d_X(1))dm$ 如 [mixed](mixed.md)。对某 $\eta>0$，
$$
       f_\sigma(t)=A e^{-|t|}+O(e^{-(1+\eta)|t|}),\qquad
       k_\sigma(t)=4A e^{-|t|}+O(e^{-(1+\eta)|t|}).                 \tag{2}
$$

## 实轴与一枚复参数

当 $u,v$ 为实，按 03 全倍率比稿及交换对称，在较大频率为一的单位下两差的上盖均为 $C_\rho P^\rho$，$\theta<\rho<1$，其中 $\int P^\theta dm<\infty$。换单位时 $j$ 随中心一起改变。02 尺度增量给
$$
  |j(\sigma_s X)-j(X)|\le C(1+|s|)e^{\delta|s|}P(X),
     \qquad \int(j\circ\sigma_s-j)\,dm=0 .
$$
第一式对分子、分母分别估计，用 $a_0$ 正下盖。第二式用 $a_0,\mathfrak f$ 的有界性和在固定点的连续性，见该稿末段及其引用的[核连续性][continuity]。故平均只依赖 $t$，交换对称给偶性。取大频为一，[比值 (1)](ratio.md) 给两差的极限 $1+d_X(1)$ 及逐条幂余，小频 $e^{-|t|}$。另有 $C_\rho P^\rho$ 上盖，留 $\theta/\rho$ 次幂以积分，给 (2)。

对 $u>0$ 实，$v$ 在开右半面的固定紧集上，任给 $0<\rho<1$，
$$
   |F_X-F_{*,X}|+|K_X-K_{*,X}|
                       \le C_\rho(1+u)^N P(X)^\rho .               \tag{3}
$$
在 03 全倍率比稿 (5) 可直接把 $r=v$ 取复，左侧第一参数为 $y=\sigma u$。具体为
$$
    F_X(y,v)
          =-\frac1{a_0 v y^2}\sum_{\tau=\pm1}
                            Q_X(\tau v/2,y,-v/2)
                    +O_\rho(P^\rho).
$$
按[复三槽 (2)](complex.md)展开，左槽取共轭参数。外槽主波均为指数，$B_++B_-=-4a_0\zeta$，故所留项完全一致。误项在短端用 $|\nu(y)|/y^2\le\Lambda^2/2$，长端对 $Z+D$ 用指数尾与一次包络插值，见该稿 (7)。原式中 $c_X$ 的代价在 $l$ 环只有 $C\sqrt l$，故同样可和。把 $Q_X$ 换成 $Q_*$ 恰得 $F_{*,X}$，误差由复三槽 (1)、(7) 给出。$K_X$ 的除法只在 $v=u$、$\sigma=-1$ 需留意，分子差在此处二阶消失，取稍大紧集上同一估计再用最大模即可。这就证明 (3)。

## 相向移线和单边移线

令 $L_X(U,V)$ 依次表示上述两种已含 $uv$ 或 $4uv$ 的被积函数，$(u,v)=(e^U,e^V)$。由联合带宽稿，
$$
 \begin{aligned}
       |L_X(U,V)|&\le C e^{-c|\Re U-\Re V|},
                && |\Im U|,|\Im V|\le \pi/4+\omega_0 ,
 \end{aligned}                                                       \tag{4}
$$
可取某个 $\omega_0>0$。对 $F$ 用 $K$ 反解，$u=v$ 同号的分母以实轴的二阶消失、联合全纯唯一性及圆周上盖去掉。若实部相差大，直接代入，含常数的一项亦指数衰减。参照式显然有 (4)。$j$ 一致有界用 02 [一次误差 (1)][linear]。

取 $r\ge0$，在 $U,V$ 上的高斯窗分别以 $-r,0$ 为心，记
$$
        I_X(r,\xi)=\iint e^{-(U+r)^2-V^2+i\xi(U-V)}
                                         L_X(U,V)\,dU\,dV.
$$
允许分别另乘 $U+r,V$ 的任意固定多项式。由 (4) 相反移两线，各移 $\pi/4+\omega_0$，有
$$
        |I_X(r,\xi)|\le C e^{-(\pi/2+2\omega_0)|\xi|-cr}.
$$
再给一个有权但较窄的上盖。只移 $V$ 一线，距离 $\pi/2-b$，$b>0$ 固定，方向取使相位衰减。用 (3) 按 $e^{\Re V}$ 换单位，$P$ 的费用至多增加 $C e^{\delta|\Re V|}$，$j$ 的中心变化按实轴的增量式。因 $\Re U-\Re V\le|\Re U+r|+|\Re V|-r$，所以
$$
  |I_X(r,\xi)|\le C_b e^{-(\pi/2-b)|\xi|-r}P(X)^\rho .
$$
这里 $(1+e^{\Re U-\Re V})^N$ 只需用高斯支付，不损 $r$ 的幂。两侧的常数可依赖多项式与 $b$，不依赖 $r,\xi,X$。对负 $r$，将两个窗口中心改为 $0,r$（仍有 $V-U$ 的中心为 $r$），用核的交换对称只移 $U$，代价中的 $r$ 换成 $|r|$。

取后式的 $\theta/\rho$ 次幂和前式剩余幂，固定 $b$ 充分小，使
$2\omega_0(1-\theta/\rho)>b\theta/\rho$。从而 $\int |I_X|dm$ 同时保留严格超过 $\pi/2$ 的指数和 $r$ 的指数衰减。按实轴绝对积分可先作中心平均，此后被积核只依赖 $t=V-U$。不含多项式时积掉共同平移只留下 $\sqrt{\pi/2}\exp(-(t-r)^2/2)$，对 $r$ 积分就得到 Fourier 变换的固定倍。含 $t^j$ 时按中心化变量和 $r$ 展开，余下的 $r$ 多项式可积。因此得到 (1)。

[profile]: ../../20261211-ising-c4-03-even-channel/ray/profile.md
[derivative]: ../../20261211-ising-c4-02-entropy/infinite/derivative.md
[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
[continuity]: ../../20261211-ising-c4-02-entropy/infinite/continuity.md
[linear]: ../../20261211-ising-c4-02-entropy/infinite/linear.md
