# 每一动量下严格低于双粒子阈值的秩

在[柱谱传播](spectral.md)的参数域与记号下，横周期 $W$，块边 $a$，块数 $M=W^2/a^2$。令 $P$ 为层转移，$m_W$ 为其第一正能量。对 $0<\delta<1$，存在与格距、横宽及动量无关的 $N_\delta<\infty$，使每个允许动量 $p$ 上有
$$
   \boxed{\quad
      \operatorname{rank}\left(\Pi_p\,
       \mathbf1_{(0,(2-\delta)m_W]}(-\log P)\right)\le N_\delta .
                \quad}
 \tag{1}
$$
$\Pi_p$ 投到横向**逐站**平移的特征空间。这里不需每个向量都为单磁所见，更不先假设下一质量壳单重。

## 放宽振荡估计的能量范围

取确定动量的本征函数 $F$，能量在 (1) 的段内，以 $\|F\|_v^2=\operatorname{Var}_\pi F/M=1$ 归一。则在依赖 $\delta$ 的指数 $\eta>0$ 下，
$$
                     c_\delta\le A(F)\le C_\delta,\qquad
                           B(F)\le C_\delta .
 \tag{2}
$$
$A,B$ 沿用[逐块一二次振荡](oscillation.md)。事实上[传播 (3)–(4)](spectral.md)中 $3/4$ 可换为任意小于一的数。先将短段比例 $\epsilon$ 取小，再把粗指数所取幂及权指数 $\eta$ 取小。故[混合差 (6)](spectral.md)右侧的 $3m_W/2$ 可换为 $(2-\delta/2)m_W$。取 $n$ 为固定充分大倍的 $a$，乘 $e^{En}$ 使末项系数小于 $1/2$，由 $a m_W\asymp1$ 可行。于是 $B(F)\le C_\delta A(F)$，再以[单位方差控制一次振荡 (3)](oscillation.md)取回 (2)。方差下的 $A$ 下盖只用逐块揭示的鞅差。参数紧段可共同选择常数。

## 一块固定面积的整份记录有足够投影

有固定边长 $K=K_\delta$ 的块方形 $J$，令 $\mathcal E_J$ 为给出其中全部自旋的条件期望，使
$$
                           \|\mathcal E_J F\|_2\ge c_\delta'>0 .
 \tag{3}
$$
这里左侧为普通平稳二次均方，未除以 $M$。$J$ 对所有候选本征向量取同一个位置。证明要同时控制低频局域化与横截面体积因子。

将一次振荡取到的块平移至原点块，$F$ 只多单位相位。取 $q_0$ 固定充分大，$n_0=q_0 a$。令 $I$ 为原点周围边长 $l$ 的块方形，
$$
                       W_I=F-E_\pi[F\mid I^c].
$$
由于 $P^{n_0} F=e^{-n_0 E}F$，其在原点块的振荡有固定正下界。由[同层条件混合](planes.md)及[传播 (3)](spectral.md)第一行，$P^{n_0} E(F\mid I^c)$ 在该块的振荡至多 $C e^{-c l}A(F)$。确实给定 $I^c$ 时，改变其一块对 $I$ 的传递核逐块可和，故 $E(F\mid I^c)$ 的各外块振荡至多 $C A(F)$，原点至这些外块有可和尾。固定大 $l$，得 $P^{n_0} W_I$ 在原点块的振荡仍大于某个 $c_1>0$。

由[局部振荡稿 (4) 前](oscillation.md#由单位体积方差控制一次振荡)，
$$
       \|W_I\|_\infty\le C_l,\qquad
       \operatorname{osc}_i W_I\le C_l e^{-c\,d(i,I)}
                                           \quad(i\notin I).
$$
对任一固定扩大 $I_K$，以 $W_{I,K}=\mathcal E_{I_K}W_I$ 替代 $W_I$ 的上确界误差至多 $C_l e^{-cK}$，其中 $K$ 计距 $I$ 的扩大宽度，且 $\|W_{I,K}\|_2\le\|W_I\|_2$。先使误差小于 $c_1/4$，再对固定的 $I_K$ 用给定初始层后输出 $I_K$ 的密度上盖。此上盖由[局部赔率](local.md#补充用途)沿无人钉扎的固定时间间隙逐小片使用，可依赖 $l,K$。因此 $c_1/2\le C_{l,K}\|W_I\|_2$，即 $\|W_I\|_2\ge c_2>0$。

还不能直接用上确界误差估计 $\langle F,W_I-W_{I,K}\rangle$，因为 $\|F\|_2=\sqrt M$。将 $W_I$ 写为 $W_{I,K}$ 及所有 $j\ge K$ 的 $W_{I,j+1}-W_{I,j}$ 之和。这些差是均值零、支撑于 $I_{j+1}$、上确界 $C_l e^{-cj}$ 的局部函数。对任何均值零函数 $Z$ 支在边长 $d$ 的块方形，取全部 $M$ 个块平移 $\tau_i Z$，配上适当相位使与 $F$ 的配对相同。由平方展开，
$$
     \left\|\sum_i e^{i\alpha_i}\tau_i Z\right\|_2
                         \le C\sqrt M(1+d)^C\|Z\|_\infty .
$$
近 $O(d)$ 块距各项用上确界，远处由[层带 (2)](planes.md)按方形内逐块揭示，联合对数比至多 $C(1+d)^2 e^{-c\,\text{间距}}$，取与平凡总变差的较小者即可求和。与 $F$ 配对得 $|\langle F,Z\rangle|\le C(1+d)^C\|Z\|_\infty$。于是对上述差求和有误差 $C_l e^{-c'K}$。再放大一次 $K$ 使误差小于 $c_2^2/2$，由
$$
      \langle F,W_I\rangle=\|W_I\|_2^2,\qquad
                  \|W_{I,K}\|_2\le C_l
$$
得到 (3)，取 $J=I_K$。若某次扩大已覆盖整层，余项为零，固定方形的密度上盖成本仍只依赖所取常数。

## 在固定磁块上取迹

令 $\mathcal Q=\mathcal E_J-\Pi_\Omega$，$\Pi_\Omega$ 为常数投影。设 $F_\nu$ 构成 (1) 中互相正交的归一化本征组。$F_\nu/\sqrt M$ 在层空间正交归一。用 Bessel 及 (3)，
$$
 \begin{aligned}
         c_\delta''\,\#\{\nu\}
             &\le \sum_\nu\|\mathcal Q P^{n_0}F_\nu\|_2^2\\
             &\le M\,\operatorname{Tr}
                   (\mathcal Q P^{2n_0}\Pi_p\mathcal Q).
 \end{aligned}                                                     \tag{4}
$$
右边应用横向逐站平移平均。对平移 $z$，$J$ 图样在两时刻 $0,2n_0$、相对横移 $z$ 的联合表，记其相对于两边边际乘积的密度为 $r_z(u,v)$，共同边际为 $\pi_J$。则
$$
      \operatorname{Tr}(\mathcal Q P^{2n_0}\tau_z\mathcal Q)
                      =\sum_u \pi_J(u)[r_z(u,u)-1] .
$$
这是有限状态层上的恒等式，将各图样指标除以其概率平方根作正交基即可。由固定间隙密度上盖和[层带 (2)](planes.md)，该量绝对值至多 $C_K e^{-c |z|_{\rm per}/a}$，近距时允许常数依赖固定 $K$。故
$$
          \operatorname{Tr}(\mathcal Q P^{2n_0}\Pi_p\mathcal Q)
               \le W^{-2}\sum_z C_K e^{-c |z|_{\rm per}/a}
               \le C'_K/M .
$$
这正好消去 (4) 中的 $M$，得 (1)。单独的整层迹界一般会随横宽增长，不能在此处取代固定区域的迹。
