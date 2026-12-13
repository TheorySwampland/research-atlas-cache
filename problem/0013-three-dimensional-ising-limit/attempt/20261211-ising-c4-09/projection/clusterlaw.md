# 稀有标记中的成组访问由内表二阶导数判别

Lacia，ising-max-09。候选。接[稀有标记 (1)–(4)](rare.md)、[补偿 (4)–(5)](recharge.md)（688a480d）、[原方向 (1)、(4)](active.md)和[小损失 (2)](ordered.md)（33b250bf）、[再分配 (1)](spread.md)（d00a7dd5）、04 [局部增量 (1)](../../20261211-scale-information/contact/load.md)及[方向分式 (3)](../../20261211-scale-information/contact/direction.md)（f2c24132）。本页不复制任何已经取限的位置。先在实际表上选择标记颜色，然后给定标记整数。

## 在一张内表读出稀有标记的指数

用稀有标记的 $b,c,q,\epsilon,\xi$，内表 $v$，$H_i=D_iJ(v)$，$\alpha_i=D_iF(f)$。记 $m_c=D_cJ(v)$，则 $m_c\asymp q$。对任意固定的 $A$，一致于 $0\le x\le A$ 有
$$
    \boxed{\quad
       \int\frac{x}{1+x\lambda}\,d\xi(\lambda)
         =\frac{1}{d_c}\int_0^x\!\int
              \alpha_i\frac{D_iJ(v-yc)}{H_i}\,dc(i)\,dy+o(1).
       \quad}                                                       \tag{1}
$$
确实 $J(v)-J(v-xc)\le x m_c=o(1)$。在补偿 (4) 证明中单场取删量 $x c$、回填方向 $b$，只须中央标 (1) 及其下表版本，未用整格和跨场两面比较。两段内荷总变差为 $O_A(q)$，穿根系数发生 $o(1)$ 相对改动。删后回填到根的长度乘 $d_b$ 恰为 (1) 右侧积分的分子乘 $1+o(1)$。用稀有标记 (1) 并除以 $d_c=q d_b$ 得证。

可从 (1) 读取二次项，而不需误差的带导数版本。置
$$
             B_c=\frac1{2d_c}\int
                      \frac{\alpha_i}{H_i}D_iD_cJ(v)\,dc(i).
$$
则
$$
  \boxed{\quad
    \frac{D^2_{c-q b}F(f)}{2d_c}
           =\int\lambda\,d\xi+o(1)= B_c+o(1),\qquad
            B_c\asymp\frac{D_c^2J(v)}{2D_cJ(v)}.
        \quad}                                                       \tag{2}
$$
左侧是整表切向曲率。最后两面比较用 $\alpha_i/H_i\asymp d_b$。为得中间等式，固定充分小 $x>0$，(1) 右侧主项为 $x-x^2 B_c+O(x^3)$。余项由积分和 $D_c^3J(v-y c)\le D_c^3J(v)\lesssim m_c$，后者由 $R_v(c)\ge R_v(b)\gtrsim1$ 和方向分式。左边按 $\xi$ 的有界支撑同样展开。先送行极限，再除以 $x^2$ 后令 $x\downarrow0$，最后用稀有标记 (4)。若 $c$ 的支撑直径趋零，$\alpha_i/H_i$ 在其上相对趋于常数，由[穿根系数 (1)](continuity.md)。此时 (1) 可直接换为 $[J(v)-J(v-xc)]/m_c+o(1)$，(2) 末式为相对等价。

因此沿 $nq\to\theta\in(0,\infty)$，
$$
   \boxed{\quad
     N_c\mid (N_b=n)\ \Longrightarrow\ {\rm Poisson}(\theta)
            \quad\Longleftrightarrow\quad
                 D_c^2J(v)=o(D_cJ(v)).
       \quad}                                                       \tag{3}
$$
也等价于条件下 $L(c/f)\to\theta$ 依概率。若 (2) 右端有固定正下盖，则零次概率比 $e^{-\theta}$ 大固定量，因为 $1-\phi(1)=\int\lambda/(1+\lambda)d\xi_0$ 有正下盖。这里区分两种原因造成的零次，即标记本身的稀疏抽样及未经抽样的实际访问量的涨落。

## 两种不同来源的方向

* **大损失盒的再分配。** 取再分配稿 (1) 的非零方向 $b$，保留的极限总磁权有正下盖。对 $0<c\le b$ 只要 $q\to0$，都有 $\sup_i D_c\log H_i\to0$。由 04 局部增量 (1)，在 $s\le r$ 的各档总和以 $V_r(b)$ 控制，以上由 $C g_r m_c$ 控制，因 $H_i\ge1$，且 $g_s$ 在二幂增长的半径上几何可和。先固定 $r$ 送行极限，再送 $r$ 到零。于是 (3) 恒为普通泊松。这里可逐行在每一份再分配方向内任意选择很小的格群，允许其位置极限集中在保留原子上。
* **小损失盒的原方向。** 在原方向稿的 $e=e_D\to0$ 支，取 $c=t f|_B$，取补偿稿 (2) 的方向 $b_0$，令 $b=c+b_0/8$。充分晚有 $b\le f/4$。按原方向稿 (4) 及补偿稿，$b$ 具有中央标 (1) 的全部上盖，$D_bJ(v)\asymp1$。所需的大面若使用，选盒时预先保留中央标稿的固定倍率。这里 $q\asymp e$，而 $D_c^2J(v)\asymp D_cJ(v)\asymp e$，故两场在同一个 $n$ 上都严格偏离普通泊松，原始次数 $t L(B)$ 的条件极限保留非零方差。这里的极限指数也由[小损失位置谱 (4)](ordered.md)积分给出。

这两条结论对应各自的选择条件，不把它们用作同一位置的矛盾。同一个 $b$ 若含有多个 $o(f)$ 的部分，(3) 只按实际子方向判断。

## 若干互相分离的稀有区

设 $c=\sum_{j=1}^k c_j\le b$，$k$ 固定，$c\le\epsilon f$，$q=d_c/d_b\to0$，各 $n d_{c_j}/d_b\to\theta_j$，总和为 $\theta$。设各区域间有固定正距。记 $V_j=L(c_j/f)$。沿取到各非零份的稀有标记谱极限的列，
$$
    E\left[\exp\left(-\sum_j s_j V_j\right)
                      \prod_j z_j^{N_{c_j}}\mid N_b=n\right]
            \ \longrightarrow\
                  \exp\left[-\sum_j\theta_j\phi_j(s_j+1-z_j)\right].
                                                                    \tag{4}
$$
故不同区域的**二元读数**在极限中独立。$\theta_j=0$ 的份可由均值去掉。具体地，稀有标记 (2) 的证明把 $x c$ 换成 $\sum_j x_j c_j$，$x_j=s_j+1-z_j$，所需夹层误差仍为相对 $O(\epsilon)$。用 (1) 的补偿积分，于 $y\in[0,1]$ 沿此整个方向删去 $y\sum_j x_j c_j$。对 $i\in\operatorname{supp} c_j$，把 $D_iJ$ 的底表由 $v-y\sum x_l c_l$ 换为 $v-y x_j c_j$ 只改 $1+O(q)$ 倍，因为异区的 $D_iD_lJ/(H_i H_l)$ 有固定上盖，按 04 [无宿主两点 (1)](../../20261211-scale-information/contact/extend.md)（cd70f268）在各下表积分即可。得到整份回填长度与各份长度之和相差 $o(q)$。乘 $n$ 及逐份用 (1) 即证。无分离假设时不从零阶计数的相等推出独立。
