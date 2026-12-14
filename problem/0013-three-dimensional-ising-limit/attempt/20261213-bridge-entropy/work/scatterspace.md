# 原格积分熵的空间曲率与连续非局域二次型

## 1　允许任意非均匀报告率

取题定原格全部自旋。沿用[后验核](scatterkernel.md)的各候选，特别是[真实报告屏蔽][path]允许逐站变精度的条件。$a=(a_i)$ 是任意确定的格点函数，$0<c_0\le a_i\le C_0$。用独立标准正态报告 $Y_i=\sqrt{t a_i}\sigma_i+N_i$，记 $C_{ij}(t,a)$ 为给定全部报告后两站的条件协方差。以 $q_n=g_n^2$ 记轴向临界二点，$V_n=n^3 q_n$，$d=|i-j|\vee1$，非整数取邻近格距。以下为纸面候选。
$$
 \boxed{\quad
       w_{ij}(a)=\int_0^\infty E C_{ij}(t,a)^2dt
         \ \asymp\ \frac{q_d}{d^3},
          \qquad \sum_j a_j w_{ij}(a)=1 .
       \quad}                                                       \tag{1}
$$
常数对报告率场一致，可以有跳跃、振荡，不要求平稳。

取另一份同样有界的报告率 $b$，只在有限集合上异于 $a$。以 $\mathcal E_D$ 表[分频曲率 (1)](scatterentropy.md)的有限积分熵，信号坐标为有限盒 $D$ 中的各站真自旋，仍从无限体积取边际，报告仅开在盒内。任意 $0<u<1$ 有
$$
 \boxed{\begin{aligned}
  &\lim_{D\uparrow\mathbb Z^3}
  \left[\mathcal E_D((1-u)a+ub)-(1-u)\mathcal E_D(a)-u\mathcal E_D(b)\right]\\
  &\hspace{12mm}\asymp u(1-u)\sum_{i,j}
         \frac{q_d}{d^3}\left(\frac{b_i}{a_i}-\frac{b_j}{a_j}\right)^2 .
 \end{aligned}}                                                     \tag{2}
$$
这是非线性凹性余量的双侧估计，无需扰动振幅趋零。

## 2　两个时间端

对 $t\le1$ 选 $r\ge1$ 使 $tV_r\asymp1$，按滑动幂总可选择，常数统一。上游[局部收缩][block]用 $c/V_r\le t a_i\le C/V_r$；真信号的分离盒联合上盖对这些参数也成立。具体可在各点以最大容许精度报告，再把小精度用逐站独立白噪声降级，局部二阶密度只降。多盒乘积比较仍对原信号先在互离盒上用原格固定缓冲比，再独立施加各自通道。

由[核稿 (3)–(4)](scatterkernel.md)的两壁论证，
$$
       0\le C_{ij}\le C q_d,\qquad
       E C_{ij}^2\le C q_r^2 e^{-c d/r}\quad(d\ge C_1 r).          \tag{3}
$$
第二式只需 $i$ 周围半径 $c_1 d$ 的报告完整。第一式在格距一用常数。第二式两端取半径 $c r$ 的壁，给定外部后两内域独立，各端减常数后的预测至多 $C g_r$；一端壁对另一端的相对概率受指数屏蔽。若 $r$ 有界可直接用单站。在 $t\ge1$，单站符号判别给 $E C_{ii}\le C e^{-ct}$，并有 $E C_{ij}^2\le C e^{-cd}$。后一式将强度一后的新增报告依次条件化。任意一站的新高斯报告使两个端点的条件均值都对该实数单调，因给定已有资料的实场 FKG。由全协方差 $E C_{ij}$ 只降，耗尽成立，再用 $0\le C_{ij}\le1$ 与强度一的 (3)。两种上盖取几何平均。对 $t\le1$ 以 $1/V_{2^k}$ 作分割，$r\gtrsim d$ 时总长至多 $C/V_d$，$r\ll d$ 各档上盖 $C q_r^2 e^{-c d/r}/V_r$，指数压过所有幂，得到 (1) 上盖。

反向，$m_i$ 为后验均值。先只开 $i$ 周围半径 $l$ 的盒。由有限创新等距及实场协方差上盖，
$$
             E m_i^2\le C t\sum_{n\le Cl} n^2 q_n^2
                      \le C t l^3 q_l^2 .
$$
最后一步使用 $4\beta<3$。再开外部，点预测改变量至多 $C g_l$，因实场外壁比较。此论证对任意有限报告子集及全空间同时成立。故
$$
           E m_i^2\le C q_l\quad(t\le 1/V_l).                      \tag{4}
$$
取 $l$ 为 $d$ 的充分大固定倍数，使两点的预测乘积期望不超过真空二点下盖的一半。于是 $E C_{ij}\ge c q_d$，在 $[0,1/V_l]$ 上用 Jensen 即得下盖。

逐点有限报告耗尽由条件期望鞅成立，两时间端有上面上盖。还要防止有限盒行和逃到边界。固定 $i$，有限盒中 $0<t<\delta$ 的整行积分按[分频曲率第 1 节](scatterentropy.md)为 $E m_i(\delta)^2$，由 (4) 一致小。$t>T$ 的整行为 $E C_{ii}(T)$，同样小。中段在边长 $L$ 的中心盒耗尽中由 (3) 对远点一致可和，因 $i$ 内深与 $L$ 可比。故得 (1) 的行和。其他穷竭序列则由逐项收敛、非负及行和相同自动给逐行一次收敛。

## 3　沿直线积分

令 $a(u)=(1-u)a+ub$，$v=b-a$。[分频曲率 (1)](scatterentropy.md)给出的负二阶导在极限中为
$$
              \frac14\sum_{i,j} w_{ij}(a(u))
               \frac{(b_i a_j-b_j a_i)^2}{a_i(u)a_j(u)} .           \tag{5}
$$
因只涉及有限多行，上节给出了传递和一致上盖。将 (5) 中 $u$ 换为 $s$，乘 $(u\wedge s)(1-u\vee s)$ 在 $[0,1]$ 积分，得到 (2) 左侧的真极限。用 (1) 并将分子中 $a_i a_j$ 提出，得 (2)。

## 4　连续的空间作用

在 $a=1$ 的背景取任意实际实现列 $R\to\infty$ 和 $v_i=f(i/R)$，$f$ 实光滑紧支。先按 (5) 取无限体积曲率，再按 $R^3q_R$ 除，有
$$
 \boxed{\begin{aligned}
     \lim\frac{\sum_{i,j}w_{ij}(\mathbf1)(v_i-v_j)^2}{4R^3 q_R}
         &= \frac14\int dx\,dy\ J_X(x-y)(f(x)-f(y))^2,\\
    J_X(z)&=\int_0^\infty E C_t(0,z)^2dt
                 \asymp \frac{G_X(z)}{|z|^3}\qquad(z\ne0).
 \end{aligned}}                                                     \tag{6}
$$
右端 $C_t$ 用[核稿](scatterkernel.md)的密度单位。确实把原精度取 $t/V_R$，单站协方差除以 $q_R$，用核稿第 2–3 节在固定正 $t$ 和互离两点的二次收敛，故格曲率核乘 $R^3/q_R$ 后趋于 $J_X$。零端用 $C q_d^2$，无穷端由 (3) 的指数档和及 $t/V_R>1$ 的上盖，在 $d/R$ 属正紧段时一致消失。用 (1) 传递双边比较。近对角的径向上盖为 $C l^{-1-2\beta}l^2\,dl$，远处为 $C l^{-1-2\alpha}\,dl$，格上同样成立，故两点求和极限合法。

此二次型在 Fourier 空间的乘子为
$$
       \tfrac12\int (1-\cos(pz))J_X(z)dz
                             \asymp g_X(1/|p|)^2\qquad(p\ne0).
$$
下盖取 $|p|^{-1}$ 同阶环上相位不近零的固定比例部分，上盖按内外二幂档求和。固定磁维 $d_\sigma$ 的齐次场给阶数 $2d_\sigma$ 的分数 Laplace 作用，非固定场保留滑动权重。这里的真空和[分频稿 (2)](scatterentropy.md)相同，前者改变位置报告率，后者改变频率报告率。两种估计都不能直接作用于改变真空的迹方向。

[path]: ../../20261211-ising-c4-07-radial-comparison/channel/path.md
[block]: ../../20261211-ising-c4-07-radial-comparison/channel/block.md
