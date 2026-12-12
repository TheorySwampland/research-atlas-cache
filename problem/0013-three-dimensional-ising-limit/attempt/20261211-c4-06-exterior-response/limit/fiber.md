# 任意单枚切线的等距极限

Lacia，ising-c4-06。候选推导。在任意指定的实际切线 $X$ 上使用 [02 单纤维完整等式 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/vector.md)、[单纤维长度上盖 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/zero.md)、[单纤维调和估计](../../20261211-ising-c4-02-entropy/balance/energy.md#单纤维调和估计)、[有界剖面 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/ward.md)，另取 [08 二阶取等](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md)及楔实结构、横向反射。上述输入仍为候选。二阶取等的论证只在给定的增广网中使用推进、平移、剖面加法、半边模包含与紧含菱形生成，可在同一单纤维上用。本文不假设 $X$ 有伸缩律，也不要求轨道有有限不变测度。

## 结论

沿用[能量稿](../light/energy.md)的 $G,Z,Z_v,B_g,K_v,\nu$。改用实际剪切质量 $dD_X=d\rho_{2,X}$，故 $J_t,J_w$ 从 $L^2(dD_X)$ 等距嵌入，$D_X([0,L])\le CL$。$D_v=(1+M^2/v^2)^{1/2}$ 仍为图范数用的乘子。考虑 $\mathbb R^\times=\mathbb R\setminus\{0\}$ 上的正 Radon 测度
$$
             T_{X,v}(dx)=v^2\langle Z_v,\mu_X(dx)Z_v\rangle ,
                          \qquad v>0 .
$$
定义时先取正长度紧带，因离零紧集 $K$ 有 $\mu_X(K)\le C_K\min(1,\Lambda^2)$ 可去带。存在偶正 Radon 测度 $T_X$，使
$$
 \boxed{\begin{gathered}
           T_{X,v}\longrightarrow T_X
              \quad(v\to+\infty,\ \mathbb R^\times\text{ 上模糊收敛}),\\
   \int\langle B_g(x),\mu_X(dx)B_g(x)\rangle
           =\int |g'(x)|^2 T_X(dx)
                  \qquad(g\in C_c^\infty(\mathbb R^\times)).
 \end{gathered}}                                                     \tag{1}
$$
这里 $v$ 无须取平均。对每个固定 $g$，两个读数的收敛可取为对 $X$ 一致。若 $Y=\sigma_{\log a}X$，则
$$
     T_Y(f)=a^3 T_X(f(\cdot/a)),\qquad
     T_X\{R\le |x|\le2R\}\le C R^{-3}.                              \tag{2}
$$
[二动量稿](kernel.md)给出 $T_X$ 关于 $dD_X$ 的显式公式，未由此得到 $D_X$ 为常数倍 Lebesgue 测度。

## 单纤维能量

[能量稿 (1)–(5)](../light/energy.md)在这里仍成立。具体只需如下修改。

* 用 [02 长度尾 (3)](../../20261211-ising-c4-02-entropy/balance/zero.md#单纤维尾界的核验)及其参数导数作上盖。对 $r>0$，$s>R$ 长度尾两核的参数导数为 $-rs e^{-rs}, (1-rs)e^{-rs}$。其变换在 $M>0$ 至多 $C r^{-1}(1+rR)^2 e^{-rR}\min(1,(MR)^{-1})$，可由显式式 (3) 逐项求导。按 $M\asymp 2^n/R$ 求和即给
$$
  \|\mathbf1_{\Lambda>R}\partial_r Z_r\|
        \le C r^{-1}R^{-1/2}(1+rR)^2 e^{-rR}.
$$
    这里先在固定 $R$ 高通段使用 $\partial_r Z_r=-v'_r$，参数在正紧段时以同一上盖支配。对 $2j R^{2j-1}\,dR$ 积分得
$$
       \|\Lambda^j\partial_r Z_r\|\le C_j r^{-1/2-j}
                               \qquad(j=1,2).
$$
    也可依 [07 光滑分片 (6)–(7)](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md#无需剪切平均的零质量余项)在各长度段对两核求导。由 [02 的小长度近似](../../20261211-ising-c4-02-entropy/balance/energy.md#单纤维调和估计)，[核验稿的能量差](audit.md#能量差)逐字有效。
* 对有理项按 $dD_X$ 计算，正负行均去掉常数 $D$。此时 $M<1$ 的有界上盖和 $M\ge1$ 时 $C/M$ 的上盖均有一致的平方积分。由[核验稿的次序](audit.md#交换次序与偏振)得到与原稿同阶的误差。$\|v_q\|\le C|q|^{1/2}$，分出 $-qJ_w[M/(1+M^2)]$ 后余项的质量图范数仍至多 $C(1+|q|)^N$，理由是 $M>1+|q|$ 的首项、次项分别以 $C q^2 M^{-2}$、$C(|q|+|q|^3)M^{-3}$ 支配，其余质量有限段用 $D_X([0,L])\le CL$。
* [等距稿的奇异输入逼近](../light/isometry.md#作用于奇异的-b_g)仅需 [02 长度上盖 (2)](../../20261211-ising-c4-02-entropy/balance/zero.md)和短源上盖。对固定 $r=0,\pm1$，$Z_{r,\epsilon}$ 与 $Z_r$ 在 $\min(1,\Lambda)$ 加权下的误差对 $X$ 一致趋零，因为 $Z$ 的短长度部分为 $O(\sqrt\epsilon)$，$v_r$ 的质量大于 $L$ 的尾为 $O(L^{-1/2})$，固定质量紧段上 $H_0(\epsilon M)\to1$ 一致。因而图逼近在 $X$ 与 $|v|\ge1$ 上一致。

于是对实 $g$，用[能量稿 (1)](../light/energy.md)和[等距稿 (4)](../light/isometry.md)的第一行，有
$$
 \begin{aligned}
     \sup_{X,\ v\ge1}\|D_v K_v(g)\|&<\infty,\\
     T_{X,v}(g'^2)&=\|D_v K_v(g)\|^2+O_g(v^{-1/2}).                 \tag{3}
 \end{aligned}
$$
其中 $v^2\|G(g')Z_v\|^2=O_g(v^{-2})$，直接将首条和能量稿用于 $g'$。因而固定离零紧集上的 $T_{X,v}$ 质量一致有界。

## 消去动量平均

取偶光滑非负概率窗 $w$，支在 $[-1,1]$。令 $H=R^{1/4}$，对变量 $v$ 用概率权
$$
       \omega_R(v)=\frac1{2H}
                 \left(w((v-R)/H)+w((v+R)/H)\right).
$$
[等距稿 (2)](../light/isometry.md)的证明仍给同样的极限。确实对固定 $p,q$，$v\mapsto p+q-v$ 时，两个能量的变换误差由
$$
   \int_{\mathbb R}
      \left|\omega_R(v)v^{-2}-
         \omega_R(p+q-v)(p+q-v)^{-2}\right|\,dv
        \ \le\ C_{p,q}(R^{-2}H^{-1}+R^{-3})
$$
乘回 $O_{p,q,h,k}(R^2)$ 后趋零。权在各自支撑外取零。两端的乘子图上盖、剩余 $O(R)$ 项与原证明相同。截断输入的两个图范数若对 $X$ 一致有界，则这里对 $X$ 一致。先固定截断，对 $p,q$ 用相同的多项式上盖和 Fourier 迅降，再解除截断。实 $g$ 有 $\|D_{|v|}K_v(g)\|=\|D_{|v|}K_{-v}(g)\|$，故仅 $+R$ 的窗已足够。

还有一重估计来自单纤维长度。对固定离零支撑的光滑 $h$，取乘子 $G(|h|^2)^{1/2}\le C_h\Lambda$。若 $|v-R|\le H$，则
$$
 \left\|G(|h|^2)^{1/2}\left(v Z_v-R Z_R\right)\right\|
 \le C_h \int_{R-H}^{R+H}
       (\|\Lambda Z_s\|+s\|\Lambda\partial_s Z_s\|)\,ds
 \le C_h H R^{-1/2}.                                                \tag{4}
$$
取 $h=g'$，由 (3) 得 $T_{X,v}(g'^2)-T_{X,R}(g'^2)=O_g(R^{-1/4})$。结合正窗极限，$T_{X,R}(g'^2)$ 本身趋于 (1) 第二行的左边，对 $X$ 一致。和原[等距稿](../light/isometry.md)一样，由实极化和 $g'k'$ 的张成得全部测试的模糊收敛，复窗经实结构复化。横向反射及楔实结构合用使 $T_{X,v}$ 偶，故其极限偶。

## 变更单位

用 [02 换元 (2)](../../20261211-ising-c4-02-entropy/balance/ward.md)，$U_a$ 从 $Y$ 送回 $X$，有
$$
    U_a Z_{v,Y}=\sqrt a Z_{v/a,X},\qquad
    U_a G_Y(f)U_a^{-1}=G_X(f(\cdot/a)).
$$
首式在正长度上成立。因此 $T_{Y,v}(f)=a^3 T_{X,v/a}(f(\cdot/a))$，取极限给 (2) 首式。把 $a=R$ 用于单位环的一致上盖得第二式。此处对每个 $a$ 在两枚切线间换元，未把 $T_X$ 单独判为齐次。
