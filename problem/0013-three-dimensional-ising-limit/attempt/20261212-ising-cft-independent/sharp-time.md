# 实际有质量场的锐时乘法与局域性

用[锐面 (1) 前](two-plane.md)、同列欧氏性、[实际 OS 质量壳 (3)](magpole.md)。本页沿用 t13v [临界磁乘法的能量界、OS 识别 (1)–(5)](../20261211-ising-kac-fold/modular/energy.md)的论证，核实向实际有质量场的推广。对易部分给一个只用能量界的办法，不另要求变温场的薄盒重采样。

写 $H$ 为实际 Hamiltonian，$N=1+H$，$\mathcal D_\infty=\bigcap_n\operatorname{Dom}N^n$，$\Omega=1$。乘以实际零面居中磁读数的算子记为 $M(f)$。实际 Wightman 场也减去真空均值，记为 $\phi$。下列结论同时用于零和非零磁场。

* 对任意 $\beta<p<1$，$\beta<3/4$ 为[原磁幂上盖](input.md)中的指数，有
  $$
        \|M(f)N^{-p}\|\le C_p\sup_z(1+|z|)^4|f(z)|,\qquad
        \|\phi(F)N^{-p}\|\le C_p\,s(F)
   \tag{1}
  $$
  对某一 Schwartz 半范数 $s$。时间导数测试同样成立。
* 紧支实 $F$ 的 $\phi(F)$ 在 $\mathcal D_\infty$ 上本质自伴。两份严格类空的测试有强对易的闭包。相同的局域性也适用于有界面乘法、其实时间平移和上述实场谱函数。任一有界面函数可只读相应开片内部的磁资料。

## 能量与重构

对边长 $t\le1$ 的面方块 $Q$，给出另一张时间 $t$ 面的任意记录，$Q$ 的相对密度上盖有与 $t$ 无关的常数。格上分为固定块数目的比例小片，再用[局部赔率](local.md#补充用途)，此时以 $tR$ 为单位的温度剂量有统一界，任意共同实场可撤。传递到两面柱测试即可。由[磁点型 (2)](point.md)及近距离可积性，
$$
       E(|M(f\mathbf1_Q)|^2\mid Y_t)
                     \le C t^{4-2\beta}\sup_Q |f|^2.
$$
求和后用 Markov 的条件 Jensen 如[原能量稿 (1)–(2)](../20261211-ising-kac-fold/modular/energy.md#不损失面积维数的能量界)，得
$\|M(f)e^{-tH}\|\le C t^{-\beta}\sup(1+|z|)^4|f|$
及 (1) 首式。对实 $f$，平面有界函数经 $e^{-tH}$ 逼近在乘法的图范数下也稠密，故 $\mathcal D_\infty$ 是乘法核。

按
$$
        \phi(F)=\int e^{ivH} M(F(v,\cdot)) e^{-ivH}\,dv
                          \quad\text{在 }\operatorname{Dom} N^p
$$
得到第二式。时间移位给出 $\mathcal D_\infty$ 不变及 $[H,\phi(F)]=i\phi(\partial_v F)$。用 $(1+\lambda N)^{-1}$ 夹一次对易子，范数 $O(\lambda^{1-p})$，得实测试的本质自伴性，见[原能量稿 (3)](../20261211-ising-kac-fold/modular/energy.md#实时间测试及自伴性)。与 Wightman 场的识别逐项用[该稿 (4)](../20261211-ising-kac-fold/modular/energy.md#与-os-重构的一致)。核实该处条件时，正虚时间插入 $e^{-vH}$ 的矩由实际锐面 Markov 性给出，面磁窗有任意固定阶指数矩，$e^{-vH}$ 在所有有限 $L^q$ 强连续，有序真空管的边值由 (1) 控制。所给的磁多项式实时间真空向量 $\mathcal D_0$ 张成稠密集。又 $\mathcal D_0$ 保持实时间平移，用光滑时间卷积后以有限和逼近，故在每个 $\operatorname{Dom}N^n$ 的图范数中稠密。

## 从弱对易到谱对易

令 $A,B$ 为两枚严格类空测试的自伴闭包。由 Wightman 局域性，
$$
            \langle A u,B v\rangle=\langle B u,A v\rangle
                         \quad(u,v\in \mathcal D_0).
$$
由 (1) 和上述核性质可延伸到 $\operatorname{Dom}N$。证明 $R_A=(A-i)^{-1}$ 保持 $\operatorname{Dom}N$。置 $J_\lambda=(1+\lambda N)^{-1}$、$N_\lambda=NJ_\lambda$。在 $\mathcal D_\infty$ 上
$$
       [N_\lambda,A]=J_\lambda[N,A]J_\lambda,\qquad
       \|[N_\lambda,A]u\|
               \le \tfrac12\|N_\lambda u\|+C\|u\| .
$$
第二式用 $C_A x^p\le x/2+C$，可先对 $N^p J_\lambda u$ 用此标量上界。对固定 $\lambda>0$，交换子延拓为有界算子，$N_\lambda$ 保持 $\operatorname{Dom}A$，用 $\mathcal D_\infty$ 为核及闭性传递。令 $u=R_A v$，$v\in\operatorname{Dom}N$。由 $\|R_A\|\le1$，
$$
        \|N_\lambda u\|\le\|Nv\|+
                      \tfrac12\|N_\lambda u\|+C\|u\|.
$$
令 $\lambda\downarrow0$，得 $u\in\operatorname{Dom}N$。且 $Au=v+i u$ 同属此域。将 $u$ 代入弱对易的第二槽，以第一槽的 $A$ 核测试，得 $Bu\in\operatorname{Dom}A$ 且 $ABu=BAu$。于是
$$
                      B R_A v=R_A B v .
$$
$\operatorname{Dom}N$ 是 $B$ 的核，故此式延到 $\operatorname{Dom} B$，从而两个预解式对易。两处虚号可各自改变，得到谱对易。

最后用时间近似恒等核将 $\phi$ 逼近固定时刻的面磁乘法。在其公共核上有强收敛，故有强预解式收敛，见[原能量稿 (5)](../20261211-ising-kac-fold/modular/energy.md#两种局域代数相同)。可在固定紧支的略大开区内完成逼近。乘法谱函数生成片的全部有界乘法，按强闭性即得所需局域性。边界零面积的方块资料允许任意小的开扩大。
