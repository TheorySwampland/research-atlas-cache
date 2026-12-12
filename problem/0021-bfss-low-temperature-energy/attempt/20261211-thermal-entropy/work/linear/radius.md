# 物理热压的算符范数截断与均方尾

本节在给定正标量质量 $m$ 下，不预设秩极限。$\beta$ 属任一正紧区间 $I$。以 $H_{p,m}$ 表示题面物理 Hamiltonian，$p_p$ 为压力。$p_p^{D,R}$ 表示在
$$
 \Omega_R=\{X:\max_i\|X_i\|_{\rm op}<R\}
$$
中取 Dirichlet 形式，保持相同 singlet 条件和全部费米模块所得的压力。结论为
$$
 \boxed{\ \lim_{R\to\infty}\limsup_{p\to\infty}
     \sup_{\beta\in I}(p_p-p_p^{D,R})=0.\ }
\tag{1}
$$
顺序是先固定算符范数半径，取所有秩的上极限，最后移走半径。没有假设在某个固定半径内具有趋一的 Gibbs 概率。

另外对任意物理态 $\rho_p$，若在 $\beta_p\in I$ 下
$$
 S(\rho_p)-\beta_p\langle H_{p,m}\rangle_{\rho_p}
                        \ge p^2 p_p(\beta_p)-o(p^2),
\tag{2}
$$
则九个位置和九个按题面缩放的动量 $\Pi_i=P_i/p$ 都有二阶谱矩尾的一致可积性。即对 $A=X,\Pi$，
$$
 \boxed{\ \lim_{R\to\infty}\limsup_p
       p^{-1}\left\langle\sum_i
              \operatorname{Tr} A_i^2\mathbf1_{\{|A_i|>R\}}\right\rangle_{\rho_p}
         =0 .\ }
\tag{3}
$$
设 $V(X)=\frac p2\sum_{i<j}\|[X_i,X_j]\|_2^2$。同样有
$$
 \lim_{R\to\infty}\limsup_p p^{-2}
       \langle V(X)-V(f_R(X))\rangle_{\rho_p}=0 .
\tag{4}
$$
$f_R$ 是[位置截断](clip.md)的标量函数。尖峰仍可能具有正概率，(3) 控制它们的均方贡献。

## 变分与位置尾

(2) 蕴含 $\langle H\rangle\le C_{m,I}p^2$，把 $\beta_p/2$ 的热迹上界与 (2) 比较即可。加上九个中心基态，先在完整 Hermitian 空间运算。由[一次电荷热迹比较 (4)](result.md)，任何完整环境态 $\omega$ 在同一秩上有
$$
 \frac{S(\omega)-\beta\langle H^{\rm amb}\rangle_\omega}{p^2}
   \le p_p +\beta l z+C_{m,I} l^{-1/32000}\log(el)+o_p(1),
 \quad z=p^{-2}\langle\mathsf j_p\rangle_\omega ,
\tag{5}
$$
$l$ 固定且充分大。中心热迹的对数仅为 $O_{m,I}(1)$。

对 (2) 的输入应用[位置截断的选择规则](clip.md#一个选择规则)，先取固定 $J$，$R_0=J^2$，$\delta=1/J$。可保留四次能的非负下降
$\langle V(X)-V(f_R(X))\rangle$，因该文只在加入高斯噪声之前将这一下降估为零。代入 (5) 并用 (2)，得
$$
 \limsup_p \left[\tfrac{m^2}2 V_{R}
          +p^{-2}\langle V(X)-V(f_R(X))\rangle\right]
 \le C_{m,I}\big(J^{-1}+l J^{-1/2}+l^{-1/32000}\log(el)\big).
\tag{6}
$$
这里左边 $R$ 可依赖 $p$ 与输入，统一有 $R\le R_*=2^J J^2$。两个下降量均非负且随 $R$ 增大非增，后者因为 $f_R\circ f_{R'}=f_R$（$R'\ge R$）及差商收缩。故可在左侧使用 $R_*$。先增大 $J$ 再增大 $l$，并用 $x^2\mathbf1_{|x|>2R}\le\frac43(x^2-f_R(x)^2)$，得位置版 (3) 和 (4)。

从完整矩阵回到相对矩阵时，中心只减去标量 $c_i$，基态的 $\mathbb E c_i^2=O_m(p^{-2})$。均方尾按 $|x-c|^2\mathbf1_{|x-c|>2R}\le C(x^2\mathbf1_{|x|>R}+c^2)$ 传递。对易子本身不变。固定 $R$ 的截断对易子所涉矩阵范数至多 $R$，每个被减掉的标量使该矩阵改变的 HS 均方至多 $p\mathbb E c_i^2$，故 (4) 仍然成立。

## 全部位置的严格支撑

先说明[一次电荷嵌入](result.md)对有界位置输入的一个加强。若进入[不变相位](../relative/phase.md)之前九个 $C_i$ 都支撑于算符范数 $\le R'$，则在整个构造中可保留一个只依赖 $R',\theta$ 的固定上界，最终只需再付 $o_p(p^2)$ 的能量和熵误差。需要处理的是相位在最后六个位置的非局部作用。

固定 $X,Z_2$ 且 $\|Z_2\|\le C_1$，此条件只排掉指数小的质量。按[相位式 (1)](../relative/phase.md)，对某个 $Y_i$ 中的任意实 HS 单位方向 $H$，在其动量中允许复位移 $\mathrm i u H$，$|u|\le c p$。相位前的位置波函数若在该标量方向有支撑 $|\langle H,Y_i\rangle|\le R'$，则相位后有
$$
 \mathbb E_\xi\|e^{u\langle H,Y_i\rangle}f\|^2
   \le \exp(2 |u| R'+C_\theta t^2 u^2/p)\,\|f_0\|^2.
\tag{7}
$$
此式只在需要的秩一 $H=\pm vv^*$ 上使用。范数包括后六个位置，固定的条件质量用右端 $\|f_0\|^2$ 表示。

给出复化细节。实动量上的矩形 $V$ 线性依赖动量，$\sqrt{V^*V+\varepsilon^2}-\varepsilon$ 是自伴膨胀
$D=\begin{pmatrix}0&V\\V^*&0\end{pmatrix}$ 的偶谱函数 $\sqrt{D^2+\varepsilon^2}-\varepsilon$ 的右下块。复化时对整个 $D$ 作 $D\mapsto D+\mathrm i u E$，$E$ 自伴，$\|E\|_2\le\sqrt2$，不对复动量再次取共轭。$\varepsilon=p/t$。当 $|u|\|E\|\le\varepsilon/2$ 时，该解析谱函数的 HS 变化至多 $C|u|\|E\|_2$，对实起点 $D$ 一致。一次项由实谱函数的差商界给出。余项用
$$
 \sqrt{D^2+\varepsilon^2}=\frac2\pi\int_0^\infty
  \left(I-\frac{r^2}{D^2+\varepsilon^2+r^2}\right)dr .
$$
写 $a_r=\sqrt{\varepsilon^2+r^2}$，把逆矩阵分成 $\pm\mathrm i a_r$ 处的一阶预解式之差除以 $2\mathrm i a_r$。每个预解式的二阶余项含三个预解式，其中复位移后的范数仍至多 $2/a_r$。故余项上界为 $C u^2\|E\|\|E\|_2\int r^2/a_r^4\,dr\le C u^2\|E\|\|E\|_2/\varepsilon$。由 $\|J_{Z_2}\|\le C_\theta$，实线性高斯内积按实坐标复化后（实轴上的整块输出自伴，故只需取高斯的 Hermitian 部再作迹乘积），其相位虚部的方差至多 $C_\theta t^2 u^2/p$。取指数矩即为 (7) 的附加因子。

具体的 Fourier 步骤可先对平滑紧支输入作一维移线，其他动量和内部指标作参数。固定有限秩和样本时，位移后乘子在整个实动量线上由 $\exp(C_\theta |u|t\|\xi\|/\sqrt p)$ 控制，故移线合法。再用 Plancherel、非负积分及加权 $L^2$ 逼近即得 (7)。

取 $u=c p$，对每个位置矩阵用复单位球 $1/4$ 网，点数至多 $9^{2p}$。按 (7) 对 $\langle v,Y_i v\rangle$ 用指数 Markov，可选 $R''=R''(R',\theta)$，使
$$
 \Pr\{\max_i\|Y_i\|>R''\}\le C_\theta e^{-c p}.
$$
移除 $\|Z_2\|\le C_1$ 限制只需用相位保持的 $Z_2$ 边缘。此处 $Y$ 为相位文中的后六矩阵。与谱隙选择一起加一对实的共轭不变截断，至 $2R''$ 全部截去。失概率指数小，导数平方增量 $O_{R',\theta}(1)$，按原好支证明处理熵和电荷。其后没有会扩散位置的操作。辅助块范数至多 $Cs^{10}$，管内幅度至多一，取中心偏迹后仍有固定上界。所有截断均可在最终 Dirichlet 半径内留下正余量。

为证 (1)，对任意目标秩 $n$ 取 $p=n-\lfloor\theta n\rfloor$。在该 $p$ 的**真实物理 Gibbs 态**上加中心基态，作[位置截断](clip.md)，$J$ 固定得足够大，使 $z\le\theta^4$ 且能量及熵损失密度均 $\le\theta$。所得环境态全位置支撑 $\le2^J J^2+C/J$。用上段加强的[一次电荷恢复](result.md)至恰好 $n$，由 Gibbs 原理，
$$
 \limsup_n\sup_{\beta\in I}(p_p-p_n^{D,R(\theta)})
         \le C_{m,I}\theta^{1/8000}\log(e/\theta).
$$
再由[相对秩主定理](../relative/result.md)以 $8\theta$ 将 $p_p$ 换成 $p_n$。令 $\theta\downarrow0$，利用 Dirichlet 压力对半径单调，即得 (1)。

## 动量记录

给 $\Pi=P/p$ 使用[记录构造](clip.md)的另一版本。在完整矩阵的动量表示中，$\Pi$ 为乘法，$X=\mathrm i\nabla_\Pi/p$。把该文的 $X$ 换成 $\Pi$，$R$ 仍为截断半径，$\epsilon=\delta/\sqrt p$。记录高斯截断现在按九个方向分别取乘积，保持各自偶性和独立性。用 $\Pi'$ 表示输出动量。$\Pi'=f_R(\Pi)-Z$，故动能下降除以 $p^2$ 为
$$
 \frac{1}{2p}\sum_i\langle\operatorname{Tr}(\Pi_i^2-f_R(\Pi_i)^2)\rangle
       - O(\delta^2).
\tag{8}
$$
记录占据数、标签和熵完全按该文，仅交换 $X,\Pi$ 的角色。因为 $\langle|X|^2+|\Pi|^2\rangle\le C_m p$，未交换前后强制性所用的二阶界相同。系统 Casimir 也有 (5) 型的 $C_m R^2p^3$ 上界。因此电荷和熵代价仍适用。

为估计势能，先固定记录 $M$，对旧坐标 $\Pi$ 的平移与所有 $X_i$ 对易。再对 $M$ 作 Plancherel。仅测量位置的算符时，相当于在原状态上平均各酉乘子
$$
 e^{-\mathrm i\sum_i\langle \xi_i,B_i(\Pi_i)\rangle},
 \qquad d\Pr(\xi)=|\widehat\varphi(\xi)|^2 d\xi,
 \qquad B_i(\Pi_i)=\Pi_i-f_R(\Pi_i).
\tag{9}
$$
于是 $X_i$ 变为 $X_i+D_i$，$D_i=(dB_i)^*\xi_i/p$。每个 $D_i$ 条件中心化，颜色协方差在该谱基下由[记录微分式 (3)](clip.md)的差商控制。具体地令 $P_i=\mathbf1_{\{|\Pi_i|>R\}}$，$k_i=\operatorname{Tr}P_i$，则
$$
 \mathbb E_\xi D_i^2\le
       C\delta^{-2}(P_i+(k_i/p)I),\quad
 \mathbb E_\xi\|D_i\|_2^2\le C\delta^{-2}k_i .
\tag{10}
$$
因为 $\xi_i$ 的实协方差由 $\|\partial_U\varphi\|^2\le C\epsilon^{-2}|U|^2$ 控制。将其扩大为各向同性协方差，矩阵平方的期望只增不减。每个非零差商至少有一端在高谱，按输入色行求和即得 (10)。

Yukawa 均值不变，质量项归一化增量 $O_m(\delta^{-2}R^{-2})$。在四次项中每次只出现两个不同方向，不需微分同一个 $D_i$。对 $[D_i,D_j]$ 用独立性和 (10)，有
$$
 p^{-1}\mathbb E_\xi\langle\|[D_i,D_j]\|_2^2\rangle
 \le C_m\delta^{-4}R^{-2}.
$$
对 $[D_i,X_j]$，$X_j$ 与 $\Pi_i$ 可联合测量。记
$$
 B(L)=p^{-1}\sum_j\left\langle\operatorname{Tr}
                      X_j^2\mathbf1_{\{|X_j|>L\}}\right\rangle.
$$
用 $X_j^2\le L^2 I+X_j^2\mathbf1_{\{|X_j|>L\}}$ 和 (10)，得到
$$
 p^{-1}\mathbb E_\xi\langle\|[D_i,X_j]\|_2^2\rangle
 \le C_m\delta^{-2}\big(L^2 R^{-2}+B(L)\big).
\tag{11}
$$
这一步未假设 $\Pi_i$ 的高谱方向与 $X_j$ 独立。原四次能归一化有界，对所有交叉项用 Cauchy–Schwarz 即可。微分身份只需不同方向的混合导数，按乘积核作 Sobolev 逼近或从紧支光滑核和非负二次型闭包得到。

在 (2) 下已证位置版 (3)，故给定很小的 $\delta$ 可选 $L$ 使 $\limsup_p B(L)\le\delta^6$。再取足够大的固定 $R_0$ 使 $\delta^{-4}R_0^{-2}+\delta^{-2} L^2R_0^{-2}\le\delta^4$。在 $R=2^j R_0$ 中按 $\Pi$ 的二阶矩作[选择 (13)](clip.md#一个选择规则)，取 $1\le j\le J$，$J\ge\delta^{-4}$。归一化电荷至多 $C_m\delta^2+o_p(1)$，熵损失密度在先取秩上极限后令 $\delta\downarrow0$ 时趋于零，势能的归一化上升在秩上极限后至多 $C_m\delta^2$。结合 (5)、(8)，先令秩趋无穷，再让 $\delta\downarrow0$，最后让 $l\to\infty$，如位置证明一样把下降量放在最大半径处。去掉中心的标量仍无影响，证得动量版 (3)。

## 基态及边界

上述证明也适用于基态能量密度的逼近。对近基态序列，用[一次电荷计数结论](result.md#计数)给带罚项基态与物理基态的差趋零（先秩后 $l$），把 (5) 换成变分下界即可。或用在固定正质量下按秩一致的 $\beta\to\infty$ 估计，由固定逆温的热迹上界和高斯基态上界，
$$
 0\le p_p(\beta)/\beta+\inf\sigma(H_{p,m})/p^2\le C_m/\beta
 \qquad(\beta\ge1).
$$
对足够大的 Dirichlet 半径也有同一量级的估计，因可取支撑在一个固定球内的截断不变高斯。于是 (1) 也给带算符范数墙的基态密度逼近。

这里 $m$ 固定，(6) 的位置项前有 $m^2$。没有在 $m\downarrow0$ 时使用统一尾界。若只需要固定精度，可以先选正的内块质量与固定截断，再在更低的外部质量下采用该块的试探态。
