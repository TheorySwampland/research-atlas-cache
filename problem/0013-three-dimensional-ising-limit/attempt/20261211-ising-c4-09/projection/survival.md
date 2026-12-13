# 大幅退步后仍存在的方向谱，由原方向零计数的费率上盖

Lacia，ising-max-09。候选。用[条件计数 (1)–(5)](conditional.md)（557ec4c8）、[原格逼近 (1)](relative.md)及[补根 (1)–(2)](repay.md)（0dd8b4a1）、[再分配 (1)–(6)](spread.md)（d00a7dd5）、[精确长度 (1)](essential.md)（7647bac4）和 04 [截顶后续排名 (1)–(4)](../../20261211-scale-information/contact/strictband.md)（c550171f）。本页以大侧的剩余方向顶为对象，先给单场的适用版本。

## 量词

采用上述真格大损失设置，$v$ 为内表，$a=t v|_B$，$b=o(v)$ 表 $0\le b\le o(1)v$。$\nu$ 为 $H\,da$ 极限，$H_i=D_iJ(v)$，$H\,db$ 极限为 $\nu|_K$。$X,Y$ 在 $\Lambda$ 下为相应条件计数，$\Phi_i$ 用条件计数 (1)，写
$$
       C_i=\Phi_i(\infty)=\int\lambda^{-1}\,d\xi_i(\lambda),
         \qquad \bar\lambda_i=\int\lambda\,d\xi_i(\lambda).
$$
用 $1/0=\infty$。$C_i\ge1/\bar\lambda_i$，特别有统一正下盖。位置下标 $i$ 不是排名。

取 $q\to0$，$q/t\to\infty$。在 04 截顶测试处取 $q=T$。$0\le c_n\le B_0 b$ 可任意逐行选择。在有量条件下 $R_v(c_n)^{-1}$ 有统一正下盖。取
$$
       r_q(c_n)=R_{e^{-q}v}(e^{-q}c_n)^{-1},\qquad
       r_0(c_n)=R_v(c_n)^{-1}.
$$
若 $c_n=u_n b$，$u_n$ 按原格逼近 (1) 对应非负有界宏观权 $u$，$\int_K u\,d\nu>0$，则
$$
 \boxed{\quad
   \liminf_n\left(\frac1{r_q(c_n)}-\frac1{r_0(c_n)}\right)
           \ge\operatorname*{ess\,inf}_{i\in K:\ u(i)>0}
                         \frac{C_i}{u(i)}=:D_u .
       \quad}                                                       \tag{1}
$$
本质下确界对 $\nu|_K$ 取。$D_u=\infty$ 时 $r_q(c_n)\to0$。$u$ 的 Borel 实现要求只为读 $\Lambda$ 上同一个投影，不限制每行在原格以外的读法。对 $C_i=\infty$ 几乎处处的集合 $E$，取 $u=\mathbf1_E$，由该结论和逐方向单调性，$u_n b$ 的任意一致有界倍所支配的方向均有退步顶趋零。

## 任一下表的真实谱顶

对任意 $w_n\le v$，$0\le c\le B_0 b$，有一致的
$$
 \lim_{\eta\downarrow0}\limsup_n
      \sup_{D_cJ(w_n)\le\eta}R_{w_n}(c)^{-1}=0 .                    \tag{2}
$$
这里上确界同时包括所列全部底表和子方向。确实在再分配 (6) 的证明中，小档由 $b$ 在 $v$ 上的势控制，使用局部权包含和 04 [增量 (1)](../../20261211-scale-information/contact/load.md)（f2c24132）；大档用当前真实质量乘 $g_s$。因此精确长度可以用于**任意**下表的方向谱极限，删去趋零质量再按 04 [分块 (2)](../../20261211-scale-information/contact/cutdown.md)（9f7e8036）补回，真实顶正好是极限磁谱正顶，极限无正谱时取零。这一步不假定 $H_i(w_n)$ 仍与 $H_i(v)$ 比较。

## 退步留下的联合律

在真实各项的 $\Lambda_n$ 上再记一项的总次数 $j$，取联合弱极限 $(X,Y,L)$，其中 $L=\lim qj$ 按紧化 $[0,\infty]$ 读取。记新测度为 $\Lambda'$，$(X,Y)$ 边际仍为 $\Lambda$。因 $Y_n(1)\le tj$，$L<\infty$ 必有 $Y=0$。特别在 $X$ 上投影有测度序
$$
 \boxed{\quad
   (X)_\#(e^{-L}\Lambda')
         \le (X)_\#\!\left(\mathbf1_{\{Y|_K=0\}}\Lambda\right)
         =\exp[-X(C)]\,(X)_\#\Lambda .
       \quad}                                                       \tag{3}
$$
最右式是条件计数 (5) 的积分，$X(C)$ 取非负可测积分，允许无穷。没有断言 $Y=0$ 足以给 $L<\infty$。

沿该子列，在 $X(u)$ 上使用原表及 $e^{-q}$ 退步表的两份有限测度，投影的指数积分收敛边界分别是
$$
        \lim_n 1/r_0(c_n),\qquad \lim_n 1/r_q(c_n),
$$
其中边界定义为正参数中积分有限的上确界。为核对，从每一子列可进一步取方向磁谱弱极限，支在共同紧区间，负谱模趋零。对小正 $z$，
$$
   J(e^{-q}(v+z c_n))-J(e^{-q}v)
      \longrightarrow
        \int e^{-L}(e^{z X(u)}-1)\,d\Lambda'
         =\int\frac{z}{1-z\lambda}\,d\zeta_q(\lambda).
$$
$\zeta_q$ 是所得极限磁谱；角的每一枚插槽同时乘 $e^{-q}$，故剩余计数权仍为 $c_n/v$。逐项乘积到指数的传递使用[负倾斜稿的指数矩](tilted.md)和 (1) 所引的原格逼近，固定更小正段时有一致可积性。零退步同理。由非负幂级数，积分边界为方向极限磁谱正顶的倒数，无正顶时取无穷。用 (2) 去掉隐藏根即得。因两个表达式只读同一份联合极限，所得倒长度极限与所取的进一步子列无关。

由 $X(C)\ge D_u X(u)$，(3) 给出边界至少增加 $D_u$，对 $D_u=\infty$ 先取任意有限下盖。这就证明 (1)。更精确地可用任何满足
$$
              \int \exp(z X(u)-X(C))\,d\Lambda<\infty
$$
的 $z$ 作为 $\liminf 1/r_q$ 的下盖。该式中 $C$ 和谱顶都用同一场。又由补根 (2)，$C_{i,Z}\ge C_{i,W}$，两场的几乎处处同属一测度类。

## 接截顶后的排名

取大侧及 $q=T$，令 $\lambda_{j,W}$ 是 $v_W$ 上 $c_n$ 的第 $j$ 枚实际正倒根。设 $\nu_W|_K$ 无原子。若
$$
        \liminf_n\lambda_{j,W}>
                           \frac{1}{\lim_n (1/r_0(c_n))+D_u},
                                                                    \tag{4}
$$
则按 04 截顶后续排名 (2)，$\lambda_{j,W}-\lambda_{j,Z}$ 有固定正下盖，小侧读 $v_Z$ 上 $c_n/\rho$。零退步边界的极限由上节的原表投影唯一确定。若 $u$ 支在 $C_{i,W}=\infty$ 上，(4) 对每个固定 $j$ 成立，用 04 [无原子 (1)](../../20261211-scale-information/contact/nonatomic.md)（c550171f）的正性。若有原子，照该端 (2) 的原条件另加两侧小球谱顶门槛。若本来就有固定截顶平台，可直接另取固定宽度退步，$F(b)=o(1)$ 已足以使该退步顶消失。

这把实际退步顶部的阻碍限在 $C_i$ 有限处。仅有 $\bar\lambda_i>0$ 不能反推 $C_i$ 有限，反向则要求旧方向在该位置还留有正的条件方差。
