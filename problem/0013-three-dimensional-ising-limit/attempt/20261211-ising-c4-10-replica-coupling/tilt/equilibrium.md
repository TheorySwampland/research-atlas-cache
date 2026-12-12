# 饱和立方根的逐点三次势

ising-10 内部 tilt，Lacia。采用[换表代表 (1)–(8)](representative.md)、09 端[无缝窗口 (1)](../../20261211-ising-c4-09/cosine/ledger.md)、[条件混合损失 (2)](../../20261211-ising-c4-09/cosine/conditional.md)、[真实磁荷分配 (1)–(2)](../../20261211-ising-c4-09/cosine/packet.md)、[三标幂模 (1)](../../20261211-ising-c4-09/packet/kernel.md)、[无空环分离 (1)](../../20261211-ising-c4-09/entropy/factor.md)及相应传递输入。本页只用一张表上的真实梯度与三标核，结论同时适用于原控制的每一张二点可比表。未独立复核全部上游。

## 结论

固定[换表代表](representative.md#结论)的任一张 $W$，下文省略下标 $W$。球取最大范数，$B_j(i)$ **只表外梯度**，$U_j(i)=B_{r_j}(i)$ 表半径 $r_j=2^{-j}$ 的球，$x(U)=Q_W(\infty\mu|_U)$，$\lambda=\lambda_W$。本页用 $g_j=\sqrt{K_W(r_j)}$。$P_W$ 表磁荷三次项，写
$$
       R_i(\nu)=DP_W(\nu;i)
              =\tfrac12\iint \rho_W(i,y,z)\,d\nu(y)d\nu(z).
$$
$\rho_W=-D^3Q_W(0)$ 是正三标核，按[三标及两标碰撞](../../20261211-ising-c4-09/cosine/stretch.md)给出的点值取。因[代表 (7)](representative.md#局部三点能量与反向吸收)，$R_i(\lambda)$ 在每一点有限。若 $B_\infty(i)=\lim_j B_j(i)$，则
$$
 \boxed{\quad
     R_i(\lambda|_{U_j(i)})
       =\frac32\big[B_j(i)^{2/3}-B_\infty(i)^{2/3}\big]
                                    +o_j(1) B_j(i)^{2/3}.
 \quad}                                                            \tag{1}
$$
误差在含支撑的固定紧邻域中一致。特别在 $E_0$ 的每一点，主项就是 $\tfrac32 B_j(i)^{2/3}$，不用平均层号或格平移。对原表 $X$，由 $\lambda_X=Z\mu$ 还得
$$
 \boxed{\quad
     DP_X(\mu|_{U_j(i)};i)
           =(1+o_i(1))\,\frac{3(B_j^X(i))^{2/3}}{2 Z(i)^2}
                           \qquad(\mu\text{ 几乎处处},\ j\to\infty).
 \quad}                                                            \tag{2}
$$
(2) 的相对误差不声称关于 $i$ 一致。

## 一份很小的球内，两种测度的分配相同到首阶

固定 $i$，下文省中心。记 $q_m=g_m x(U_m)$，$e_j=\sup_{i,m\ge j}q_m(i)\to0$。固定整数 $K\ge3$，取 $A_m=U_m\setminus U_{m+K}$。令 $\xi_m$ 是仅在 $A_m$ 内饱和的磁荷分配，即
$$
       \xi_m(dy)=\int_0^\infty b_W(t\mu|_{A_m};y)\,dt\,d\mu|_{A_m}(y).
$$
有限剂量积分由[点标传递 (2)](../../20261211-ising-c4-09/entropy/trace.md#有限剂量的代表)定义，送上限到无穷得到有限正测度。总量为 $x(A_m)$，且对任意可测 $D$ 有 $\xi_m(D)\le x(A_m\cap D)$，由 GHS。

设 $\psi$ 是缩放坐标 $(y-i)/r_m$ 的一族一致有界、等度连续函数，其支撑在 $2^{-K}<|\cdot|_\infty<1$ 的一个固定紧子集内。则一致有
$$
      \left|\int\psi\,d(\xi_m-B_m^{-1/3}\lambda)\right|
                                      \le o_{K,m}(1)x(U_{m-2}).    \tag{3}
$$
这里 $\psi$ 的族先固定。为证此式，取一套独立均匀平移格，胞 $C$ 的宽度为 $d r_m$，$d$ 固定充分小的二幂分数，所有碰支撑的胞均在 $A_m$ 内。先看 $\lambda$。用[代表 (5)–(6) 的证明](representative.md#立方根测度的局部大小)，对这批胞有
$$
    \mathbb E\sum_C \left|B_m^{-1/3}\lambda(C)-x(C)\right|
                              =o_{d,K,m}(1)x(U_{m-2}).              \tag{4}
$$
具体地，对 $\lambda_s=s b_W(s\mu)^{1/3}\mu$ 先用[分胞 (7)](../../20261211-ising-c4-09/entropy/trace.md#分胞公式)，保留其两面绝对差。将胞内的立方根积分换成 $Q_W(s\mu|_C)$，由代表 (5) 仅多 $o_m(1)x(U_{m-2})$ 乘对应外梯度立方根，每次至多 $C_d$ 枚胞。含壁距离的误差对平移积分后由 $C\omega_M(m-\log_2d)\lambda_s(U_m)$ 支付，其中 $M$ 为外球宽度倍数。所用 $\lambda_s$ 质量可限在 $U_m$ 的固定内缩闭球，故送 $s\to\infty$ 后由 $\lambda(U_m)$ 上盖。固定 $M,d$ 时，按代表 (4)，胞心外梯度与 $B_m$ 的比一致趋一。送 $s$ 时对几乎每个平移无胞壁质量，费用的非负部分可用 Fatou。除去 $B_m^{1/3}$，由代表 (6) 控制 $\lambda(U_m)/B_m^{1/3}$，所余主要误差至多 $C M^{-\gamma}x(U_{m-2})$。最后送 $M$ 即得 (4)。

对 $\xi_m$ 只须说明
$$
      0\le\mathbb E\left[\sum_C x(A_m\cap C)-x(A_m)\right]
                                    \le o_{d,m}(1)x(A_m),          \tag{5}
$$
此处对所有胞求和。给出一个只需固定层数的证明。对 $A_m$ 内任意两组相距至少 $\eta r_m$ 的子源，$\eta>0$ 固定，连同 $A_m$ 内其余任意子组作背景，混合损失至多
$$
                    C_\eta g_m x(A_m)^2=o_{\eta,m}(1)x(A_m).
$$
确实按[条件混合损失 (2)](../../20261211-ising-c4-09/cosine/conditional.md#两个小盒)的证明，将两组分别切成固定有限枚小盒。混合损失双重望远镜后，每对盒选尺度使盒宽为两盒距离的一个充分小的固定比例。上盖中两份独算荷均至多 $x(A_m)$，相邻和外层的 $\sum_l g_l^2Q_l$ 由容量及滑动幂至多 $C_\eta g_m$。固定剂量和固定分离的传递可按[单层切口](../../20261211-ising-c4-09/exchange/cut.md#单层)进行，再饱和。于是固定有限份相隔 $\eta r_m$ 的子组，独算荷和与合并荷的差为 $o_{\eta,m}(1)x(A_m)$，常数可依组数。

在一条坐标轴上，取距随机胞壁至多 $\kappa d r_m$ 的带，记在 $A_m$ 中的部分为 $N$。对一个固定相位再取相隔一个周期的 $1/L$ 的 $L=\lfloor1/(4\kappa)\rfloor$ 种相位，所得各带之间相距至少 $\kappa d r_m$。由上一段，总独算荷至多 $(1+o_{\kappa,d,m}(1))x(A_m)$。再平均最初相位，得 $\mathbb E x(N)\le C\kappa(1+o_{\kappa,d,m}(1))x(A_m)$。三轴取并仍然成立。撤下这些带后，各胞间有固定比例的正距，其余各胞的独算荷和至多 $(1+o_{\kappa,d,m}(1))x(A_m)$。恢复带时至多再付 $C_d x(N)$，这里 $N$ 已取三轴的并。先送 $m$ 再送 $\kappa\downarrow0$ 即得 (5)。由 $\xi_m(C)\le x(A_m\cap C)$，(5) 同时控制全部胞的绝对差。结合 (4)，将 $\psi$ 逐胞用常数逼近，误差由一致连续模乘 $C x(U_{m-2})$ 控制。最后令 $d\downarrow0$ 即得 (3)。

## 固定宽度窗口的主项

记
$$
      I_m=R_i(\lambda|_{A_m}),\qquad J_m=R_i(\xi_m).
$$
对固定 $K$ 和 $j\le l$，
$$
 \left|\sum_{m=j}^{l-K}\big(B_m^{-2/3} I_m-J_m\big)\right|
   \le \big(C+o_{K,j}(1)\big)\sum_{m=j}^{l-1}q_m^2+o_{K,j}(1),       \tag{6}
$$
$C$ 不依 $K$，空和取零。证明时以连续函数在 $A_m$ 的两个端环内作截断，首槽和次槽分别乘取值在 $[0,1]$ 的同一函数，使在 $U_{m+1}\setminus U_{m+K-1}$ 上取一，并使缩放后支撑符合 (3)。截后 $\rho_W(i,y,z)/g_m^2$ 在缩放坐标下一致有界和等度连续，常数可依 $K$，由[三标幂模 (1)](../../20261211-ising-c4-09/packet/kernel.md)及其碰撞延拓。两槽逐次用 (3)，代价为 $o_{K,m}(1) q_{m-2}^2$。

去截断时，一标在第 $u$ 个环 $U_u\setminus U_{u+1}$，另一标在第 $v$ 个环。两份积分中的绝对费用均至多
$$
                C2^{-\alpha|u-v|}q_{u-2}q_{v-2}.                   \tag{7}
$$
确实 $\xi_m$ 的每环质量至多 $x(U_u)$，而 $B_m^{-1/3}\lambda$ 的每环质量至多 $C x(U_{u-2})$，由[代表 (6)](representative.md#立方根测度的局部大小)及 $B_u\le B_m$。三标核用 $C g_{\min(u,v)}^2$。每个 $u$ 至多当两次端环，对 $v$ 按几何和，所得总费用至多 $C\sum_{u=j}^{l-1} q_u^2+C e_{j-2}^2$。得 (6)。

## 累积对数和三次势的变化

写 $R_m=R_i(\lambda|_{U_m})$，$d_m=\log(B_m/B_{m+1})\ge0$，$a_m=B_m^{-2/3}(R_m-R_{m+1})\ge0$。有一致式
$$
       \left|\sum_{m=j}^{l-1}(a_m-d_m)\right|
                    \le\varepsilon_j
                          \left(1+\sum_{m=j}^{l-1}d_m\right),
                   \qquad\varepsilon_j\to0 .                       \tag{8}
$$
下文先固定 $K$。对 $s\mu|_{U_j\setminus U_l}$ 读中心外梯度。以半径 $r_j$ 对 $s\mu|_{U_l^c}$ 用[无空环分离 (1)](../../20261211-ising-c4-09/entropy/factor.md#结论)，再送 $s\to\infty$，得该读数的负对数为 $\sum_{m=j}^{l-1}d_m+o_j(1)$，误差与 $l$ 无关。按[窗口公式 (1)](../../20261211-ising-c4-09/cosine/ledger.md#窗口公式)，它与
$$
                            \frac1K\sum_{m=j}^{l-K} J_m
$$
之差至多 $(C/K+o_{K,j}(1))\sum_{m=j}^{l-1}q_m^2+o_{K,j}(1)$。在两端截短的窗口至多 $2K$ 枚，仅付 $C_K e_j^2$。说明窗口传递。先在有限剂量及有限环段上使用[磁荷分配及三标的传递 (2)–(3)](../../20261211-ising-c4-09/tail/cut.md#固定窗的稀疏格逼近)，此刻中心与各环有正距，核碰撞可按连续延拓，分配由 $b$ 的正向积分给出。对带球壁质量的环，可以先把每环的限制场单独逼近为在该环内部的光滑场，有限多个环相加。具体可先略去紧靠外沿的一段，再将含内沿的限制场向外伸缩一个趋于一的因子，最后作更细的磨光。三点尾在各环传递，有限和用同层立方和控制。送剂量至无穷时，每一固定环段自己的分配单调趋于上文 $\xi$，所有环荷均由 $q_m/g_m$ 上盖。故所用的窗口误差对任意有限的 $l$ 保持。由 (6)，可在同一误差量级中把 $J_m$ 换成 $B_m^{-2/3} I_m$。

对 $\sum a_m$ 也作同一窗口计算。每对环 $u,v$ 的主项本应乘 $B_{\min(u,v)}^{-2/3}$，只在 $j\le\min(u,v)<l$ 时出现。若 $u,v\in[j,l)$ 且距端部均至少 $K$，长度 $K$ 的窗口平均计入比例为 $(1-|u-v|/K)_+$。在出现的窗口中，$B_m/B_{\min(u,v)}=1+o_{K,j}(1)$，由[代表 (3)](representative.md#外梯度与累积荷)。故少计或改权按 (7) 的上盖相加至多
$(C/K+o_{K,j}(1))\sum_{m=j}^{l-1}q_m^2+o_{K,j}(1)$。式 (7) 对真正的主项也成立，仍用 $B_{\max(u,v)}\le B_{\min(u,v)}$。端部固定 $K$ 层有一枚标的费用至多 $C_K e_{j-2}^2$，一标越过 $l$ 时两环的几何和至多 $C e_{j-2}^2$。由此得 $\sum a_m$ 和 $\sum d_m$ 的比较。最后按[代表 (3)](representative.md#外梯度与累积荷)，$\sum_{m=j}^{l-1}q_m^2\le C(1+\sum d_m)$。先送 $j\to\infty$ 再送 $K\to\infty$ 得 (8)。

## 求和与原控制

用 $w_m=B_m^{2/3}$ 乘 (8) 中的被加项，再分部求和，得
$$
   \left|\sum_{m\ge j} w_m(a_m-d_m)\right|
          \le \varepsilon_j\left(w_j+\sum_{m\ge j}w_m d_m\right).
$$
先在有限段使用，端项按同一前缀上盖支付。由[代表 (4)](representative.md#外梯度与累积荷)，$d_m=o_j(1)$ 一致于 $m\ge j$。故 $w_m d_m=(\tfrac32+o_j(1))(w_m-w_{m+1})$，右边级数至多 $C w_j$。左边的 $\sum w_m a_m=R_j$，因为 $R_m\to0$ 由三点势可积。得到 (1)。

对于 $X$，由[饱和等式 (1)](equal.md#选择的变分问题)有 $0<Z\le C$ 几乎处处。取 $\mu$ 的微分好点 $i\in E_0$。则
$$
       \sup_{m\ge j}\frac{\int_{U_m}|Z(y)-Z(i)|\,d\mu(y)}{\mu(U_m)}
                             \longrightarrow0 .
$$
按两标到 $i$ 的最大距离分层，$DP_X(\lambda_X|_{U_j};i)$ 与 $Z(i)^2DP_X(\mu|_{U_j};i)$ 的差绝对值，至多为上式小量乘 $C\sum_{m\ge j} g_m^2\mu(U_m)^2$。后一和由真三标核的正下盖及滑动幂至多 $C DP_X(\mu|_{U_j};i)$。结合 (1) 得 (2)。

(1) 只以外球梯度及真实核读当前表自己的立方根测度。将 $W$ 换成 $Y$ 时，不能预先将 $\lambda_Y$ 直接写为 $Z_Y\mu$。
