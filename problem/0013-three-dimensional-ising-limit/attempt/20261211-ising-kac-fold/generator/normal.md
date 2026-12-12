# 外部平移的可和判据与真空中心支撑

Lacia，t16x。沿用[近核稿](cone.md)的空间、记号和全部候选输入，另用 07 [有界区的局部正规表示][local]、[两盘外部][exterior]、[平面割缝][seam]、[空间直线][ground]、[单环去缝 (1)–(3)][gap]、[分组 (1)–(2)][group]与本端[分裂 (3)](../modular/split.md)。始终对题定实际磁切线。给出一个只需先在每个固定尺度取超极限的接口。

## 一个外部的正规部分

设 $\pi$ 为 07 [局部正规表示 (1)][local]，$\mathfrak B=\pi(\mathfrak A_X)''$。令 $\mathfrak E_R$ 为零时闭盘 $|x|\le R$ 的开补内小盘代数生成的范数闭代数。记 $Z_R$ 为原始真空副本 $\mathcal H_X$ 在 $\pi(\mathfrak E_R)''$ 中的中心支撑，$Z_{\rm vac}$ 为它在 $\mathfrak B$ 中的中心支撑。则
$$
 \boxed{\quad Z_R=Z_{\rm vac}\quad(R>0),\qquad
  2\|(1-Z_{\rm vac})\xi\|^2
     \le\|\omega_\xi-\|\xi\|^2\omega_\Omega\|_{\mathfrak E_R^*}.
            \quad}                                                \tag{1}
$$
$\omega_\xi(C)=\langle\xi,\pi(C)\xi\rangle$。特别是相距任意小即可排除全局奇异部分，不需另证一份关于外部的表示延拓。

记 $p$ 为投到 $\mathcal H_X$ 的投影。$p\in\mathfrak B'$，故 $Z_R$ 是 $\pi(\mathfrak E_R)'p\mathcal L$ 的闭张成投影，属 $\pi(\mathfrak E_R)''$ 的中心，且 $Z_{\rm vac}\le Z_R$。它与内盘对易。由 07 平面割缝，每枚有界盘可在其与半径 $R$ 圆周的交线上割开，只保留两侧的小盘代数来生成。用局部正规性，得 $Z_R\in\mathfrak B\cap\mathfrak B'$。

正能平移逐点固定这一中心。取未来类时方向，在任一中心元的平移轨道上作转移频率紧含 $(-\infty,0)$ 的 Schwartz 卷积。所得 $T$ 仍为中心元，特别是正规算子，且在每个有界能带上有某个幂为零，因为每次作用至少降固定正能量。由 $\ker T^m=\ker T$ 得 $T=0$。取伴随给另一开半轴。所有矩阵元是有界函数且频谱只在零，故恒定。这样的方向张成全部平移。

现在 $\pi(\mathfrak E_R)''$ 在 $Z_R\mathcal L$ 上与其在 $p\mathcal L$ 上的像正规同构，因后一份限制在 $Z_R$ 上忠实。故这个子表示在盘外是真空正规表示。由上段，平移任意远的另一盘也给此性质。07 两盘外部的命题给出全局真空放大，于是 $Z_R\le Z_{\rm vac}$。最后在该外部弱闭包中以 $1-2Z_R$ 测两态之差，再作单位球强逼近，得 (1)。

## 有限环投影已经足够

写 $\xi=[\xi_i]$，范数至多一，代表列可取同界。各实际面上令 $\Pi_{r,T}$ 为只保留 $|x|\le r$ 与 $|x|\ge T$ 两组记录的联合条件期望。半径可取方框范数。若
$$
       \lim_{r\to\infty}\sup_{T>2r}\lim_\omega
                    \|(1-\Pi_{r,T})\xi_i\|=0,                      \tag{2}
$$
则 $Z_{\rm vac}\xi=\xi$。在 (2) 中取二幂半径即足。这里没有把超极限与 $T\to\infty$ 交换。

证明用单面的相对赔率。若 $A$ 是局域在 $L<|x|<L'$ 的任意收缩，$r\ll L<L'\ll T$，$w=\Pi_{r,T}w$，$\|w\|\le1$，则
$$
       |\langle w,Aw\rangle-\|w\|^2\omega_\Omega(A)|
                 \le C[(r/L)^{\alpha/2}+(L'/T)^{\alpha/2}].        \tag{3}
$$
这里 $\alpha>1/2$ 取 07 去缝稿的体磁幂。令 $u$ 为整份中环 $L<|x|<L'$ 的记录，$e$ 为其两边至半径 $L/2,2L'$ 的近环，$c$ 为其余记录，$b$ 为 $c$ 中 $|x|\le r$ 或 $|x|\ge T$ 的部分。令
$$
         \nu_e(du)=\mathbb P(du\mid e),\qquad
             r_0=\frac{d\mathbb P(du\mid e,c)}{d\nu_e}.
$$
在乘 $\sqrt{r_0}$ 的表示中，$A$ 只在 $L^2(\nu_e)$ 上作 $J_e$，范数至多一。这由分裂稿 (3) 后逐生成元消密度的公式得到，适用于中环。按 07 去缝稿的单端比较，在任意共同条件下改变 $c$ 内端与外端分两次，$\log r_0$ 有统一常数界。若先将缓冲放宽到 $L/K,KL'$，$K$ 是充分大的固定常数，则比较可直接在小比值处应用，以下也可一直用此宽度。

不能只由 $r_0$ 有界就推出 (3)。将缓冲**只用于代数表示**，另取 $c''$ 为半径 $\sqrt{rL}$ 至 $\sqrt{TL'}$ 中的 $c$ 资料。若将 $r_0$ 换成 $r_2=d\mathbb P(du\mid e,c'')/d\nu_e$，则由内外端比较，$\log(r_0/r_2)$ 至多
$C[(r/L)^{\alpha/2}+(L'/T)^{\alpha/2}]$。而 $(e,c'')$ 与 $b$ 的联合密度相对边际积的对数也有这份上盖。应用于
$$
          \langle w,Aw\rangle
             =\int |w(b)|^2
                    \langle\sqrt{r_0},J_e\sqrt{r_0}\rangle_{\nu_e}
                         \,d\mathbb P(e,c)
$$
即可得到 (3)。在将 $\sqrt{r_0}$ 换成 $\sqrt{r_2}$ 时，对给定 $e,c$ 的内积用 Cauchy，两向量均为单位向量。换过后被积函数除 $|w|^2$ 外只依赖 $e,c''$，模至多一，最后以 $w=1$ 作相同的比较。一般对 $\|\xi_i\|\le 1$，$w_i=\Pi_{r,T}\xi_i$，得到
$$
   |\omega_{\xi_i}(A)-\|\xi_i\|^2\omega_{\Omega_i}(A)|
     \le 4\|\xi_i-w_i\|+C[(r/L)^{\alpha/2}+(L'/T)^{\alpha/2}].     \tag{4}
$$

给定 $\varepsilon>0$，按 (2) 固定 $r$ 使误差小于 $\varepsilon$，再令 $L/r$ 足够大。对任一只涉及有限个外部小盘的收缩，取固定 $L'$ 包住支撑，最后取 $T\gg L'$。用 07 局部正规稿的同支撑提升，原列上以 $w_i=\Pi_{r,T}\xi_i$ 代入 (4)，得超极限态在此外部单位球上的误差至多 $C\varepsilon$，常数与 $L'$ 和盘的个数无关。最后按范数稠密性及 (1) 即得结论。方框外和圆盘外可用固定倍包含。

## 通过缝隙移动整份观测

以下只假设 $\xi$ 在一个共同有界能带上。令 $L(R)$ 是近核稿 (5) 前外代数上的**空间**平移模，即只取两个空间生成元。若存在
$$
          (2p-1)^{-1}<a<1,\qquad
              \sum_{k\ge3} k^{1+a}\,2^k L(2^k)<\infty ,             \tag{5}
$$
则 (2) 成立。这里 $p>1$ 是 07 去缝稿的壁臂幂。特别，近核稿 (6) 任意 $s>0$ 结合其 (4)–(5) 即给 $\xi\in\mathcal H_X$。

令 $C$ 是收缩，支在零时的 $|x_1|\ge d$、$|x_2|\le T_0$ 内，任意多块可同时用。设 $\tau_s$ 沿第二坐标平移。向量在能带内，故
$$
 \left|\frac{d}{ds}\omega_\xi(\tau_s C)\right|
           \le C_0 L(\max(d,s-T_0)/2),\qquad s\ge0 .
$$
同理可取任一转过的坐标图。由 (5) 可积分到无穷。对任一固定局域元，在无穷端的极限态存在且沿此直线不变。确实对不一定有缝的支撑，当 $s$ 充分大时也有上述末段导数估计。为把 07 [空间直线 (1)][ground] 用到极限态，可取再一层超极限，使用能带内的平移向量 $U(-s)\xi$。具体在指标 $(s,i)$ 上取迭代超滤，先按 $i$ 后按正整数 $s$，实际切线仍趋 $X$，每个固定局域元的同支撑提升仍可直接使用。能带不变，故这仍是该稿的能量紧向量态，限制到各固定元就是上述极限。由直线不变性，它等于真空态乘 $\|\xi\|^2$。在只对单列写出的结论中也可按该稿证明逐步作两层极限，所有上盖与指标无关。

因此对所有这类 $C$ **一致**有
$$
  |\omega_\xi(C)-\|\xi\|^2\omega_\Omega(C)|
     \le C_0\left[(T_0+d)L(d/2)+\int_d^\infty L(t/2)\,dt\right].
                                                                    \tag{6}
$$
无穷端只需逐元识别。右侧来自积分全过程，与该识别的速度和测试元的复杂度无关。

## 从有限层到 (2)

设 $e_k=2^k L(2^k)$，$R_j=2^j$，$\gamma_j=j^{-a}$，$S_j\asymp j^b$ 取二幂，$1/(2p)<b<1/2$。使用 07 [去缝 (1)–(2)][gap] 的角片和缝内方片。对角片整体取 $d=cR_j j^{-a-b}$、$T_0=C R_j j^b$，沿一条接缝搬运。$Q_{U,E}$ 只读其余角片乘法并在一片作局域更新，故按该稿可用 (6)。对缝内任一小比例方片，转轴后可取 $d\asymp T_0$，且 $d\gtrsim R_j j^{-b}$。略扩支撑只改固定常数。令 $l_j=\lfloor j-(a+b)\log_2 j\rfloor-C_1$，$C_1$ 固定足够大，则在每个固定 $j$ 的超极限上有
$$
       \epsilon_{4,j}\le C j^{a+2b}e_{l_j}
                          +C\sum_{k\ge l_j} e_k ,
       \qquad
       \epsilon_{1,j}\le C\sum_{k\ge l_j} e_k .                     \tag{7}
$$
这里须先用去缝稿 (5) 所列**有限个**更新投影，再取超极限，不把任意随 $i$ 变化的代数测试直接代入 (6)。这些固定几何的更新在各切线上是真空强收敛的同支撑提升，由 07 去缝稿末节的片迹和重采样极限及 07 局部正规 (2) 得到。固定旋转亦如此。

去缝 (1) 中 $\epsilon_1$ 的系数是 $O(j^a\log j)$。为不多付对数，在缝内按 07 [整缝 (3)][erase] 同时处理第 $\lfloor m/2\rfloor$ 至 $2N$ 层，每层只付一次。令 $G^*$ 为该整缝，$P_{G^*}$ 为删去缝内记录的投影。对每枚固定方向的主片 $U_j$，$m\le j\le N$，该稿 (1)、(3) 分别给
$$
 \begin{split}
  \lim_\omega\| (1-P_{G^*})\xi_i\|^2
       &\le C\sum_{j=\lfloor m/2\rfloor}^{2N}
                 [j^{-a(2p-1)}+j^a\epsilon_{1,j}],\\
  \lim_\omega\|(1-P_{U_j})P_{G^*}\xi_i\|^2
       &\le C [j^{-2bp}+(1+\log j)j^{-a(2p-1)}+\epsilon_{4,j}].
 \end{split}                                                        \tag{8}
$$
缝内小片可直接用当层半径，此时 (7) 的共同上盖仍适用。序列 $l_j$ 在大端每个值只出现有界多次，$a+2b<1+a$，又 $\sum_{j:l_j\le k} j^a\lesssim k^{1+a}$，故由 (5) 得 (8) 第一行和第二行的 $j$ 和都在 $m\to\infty$ 时一致趋零。

按 07 [分组 (1) 的有限证明][group]，取固定有限套角图覆盖每环。各图用自己的 $P_{G^*}\xi_i$，波的替换只支付一次，剩余各层用 (8) 第二式。这控制了在 $2^m\le |x|\le 2^{N+1}$ 之外联合预测的损失，常数与 $N$ 无关。先取固定 $m,N$ 的超极限，再取 $N$ 的上确界，即为 (2)。本稿未使用 $N\to\infty$ 时联合预测在原列上的一致收敛。

[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[exterior]: ../../20261211-ising-c4-07-radial-comparison/massless/exterior.md
[seam]: ../../20261211-ising-c4-07-radial-comparison/cone/slice.md
[ground]: ../../20261211-ising-c4-07-radial-comparison/massless/ground.md
[gap]: ../../20261211-ising-c4-07-radial-comparison/pole/gap.md
[group]: ../../20261211-ising-c4-07-radial-comparison/pole/group.md
[erase]: ../../20261211-ising-c4-07-radial-comparison/pole/erase.md
