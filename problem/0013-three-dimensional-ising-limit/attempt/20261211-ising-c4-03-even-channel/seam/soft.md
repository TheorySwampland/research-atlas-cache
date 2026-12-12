# 共同抛物线谱紧的有界制备部分若逃逸，须在一根轴上留下低能差

ising-03，Lacia。2026-12-12 UTC。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线。在同一增广网上取自由超滤子 $\mathcal U$ 和代表列下标 $k$。采用 07 [支撑 (1)、(3)、(5)–(6)][support]、[去缝 (1)–(2)][gap]、[整列删除 (1)–(4)][erase]、[分组 (1) 及末段][group]、t16x [变宽角缝 (1)][rank]、08 [相反角锥 (7)–(8) 的移线方法][pair]及相应候选上游。不使用 08 对特殊调制源的软槽界。本页的制备列可随 $k$ 移到任意远处。

## 结论

用 07 的 $\mathcal T_1$，即能量紧、全轴抛物线谱紧的公共空间中，每个固定截锥的有界制备列作用于真空所得向量闭张成的那部分。原空间 $\mathcal H$ 作常值嵌入。固定一根空间轴，取 $u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$，$W=\{u<0<v\}$，$W'$ 为对楔，$D$ 是物理时间能量。令 $U_s$ 为使 $v$ 乘 $e^s$ 的推进，$J$ 为楔模共轭，$\alpha_s=\operatorname{Ad} U_s$。任取固定 $c>0$ 和 07 的未来截锥
$$
 C_c=\{-1/(2c)<u<0,\ v>cy^2/(1+2cu)\}.
$$
选 $A_k\in M(C_c)$，$\sup_k\|A_k\|<\infty$。对固定实 Gaussian 概率密度 $h$（中心零，宽度任意正数）作弱积分
$$
 \begin{aligned}
 V_{+,k}&=\int h(s)\alpha_s(A_k)\,ds,\\
 V_{-,k}&=\int h(s+i\pi)\alpha_s(J A_k^*J)\,ds,\\
 w_k&=V_{+,k}\Omega=V_{-,k}\Omega,\qquad X_k=V_{-,k}-V_{+,k}.
 \end{aligned}                                                       \tag{1}
$$
两算子分别在 $M(W),M(W')$，有共同有限上盖。$p>1$ 为去缝稿容许的严格壁臂幂。固定
$$
             \max(1/2,(2p-1)^{-1})<a<q<1,\qquad b>1/(2p),
 \qquad L_j=2^j j^{-a-b-2},\qquad c_j=2^{-j}j^{-a-3b-6},
 \qquad d_j^\pm=2^{-j}\exp(\pm 12 j^q).
$$
只读下面的一份数。$W^\pm_L$ 是 $W,W'$ 沿各自内侧空间方向外移 $L$ 所得的远楔，$F,B$ 分别取 $M(W^-_{L_j}),M(W^+_{L_j})$ 中的自伴收缩，另限 $B\in M(C_{c_j})$。置
$$
 t_{kj}=\sup_{F,B,\ |s|\le\sqrt j}
   \left|\left\langle Fw_k,\ X_k\mathbf1_{d_j^-\le D\le d_j^+}
                              U_{s+i\pi/2}B\Omega\right\rangle\right| .
                                                                    \tag{2}
$$
若 $\mathcal T_1\ominus\mathcal H$ 有非零部分，则其中存在单位向量 $z$，可取空间转动的一个整数角频，及 $\epsilon_0>0$，使以下两件事同时成立。

* 对每一 $\epsilon>0$，有 (1) 使 $\|[w_k]-z\|<\epsilon$。
* 对任意 (1)，只要 $\|[w_k]-z\|<\epsilon_0$，就有
$$
             \boxed{\quad
             \lim_{\mathcal U}\sup_{j\ge m}e^{j^q}t_{kj}=+\infty
                           \qquad\text{对每个整数 }m\ge2 .
                    \quad}                                         \tag{3}
$$

尤其若每个这样的 $z$ 都能在一根轴上任意逼近，并使 (3) 左边对某个 $m$ 有限，即可排除这个额外部分。轴、$c$ 和 $q$ 事先选定即可。更强的充分条件是相应逼近列上 $\|X_k\mathbf1_{D\le d}\|\le C d^\eta$ 一致于小 $d>0$，$\eta>0$。只在真空上为零不够。(3) 把上确界放在超极限内，允许各行的见证尺度跑到无穷大。这里不涉及 07 的 $\mathcal T_0$。

## 两边有界制备和远楔

空间转动保持 $\mathcal T_1$ 及常值副本，在公共空间强连续，故有非零正交余部时可选上述纯角频 $z$，包括可能的角频零。由 07 支撑 (1)，在给定 $C_c$ 取一致有界的制备列，先逼近 $z$。对该列的真空向量作推进 Gaussian 平均，误差至多原误差加同一平均对 $z$ 的改变量。后者随宽度趋零，因为 $z$ 有原列的推进一致连续模。半圈 $U_{s+i\pi} A_k\Omega=U_s J A_k^*\Omega$ 及 Gaussian 移线给 (1)。无须有界制备列本身有群连续模。

以下省去 $k$。写 $\Phi(Y)=\langle w,Y w\rangle-\|w\|^2\omega(Y)$。则对 $L\ge2$，
$$
        \sup_{Y\in M(W_L^\pm),\ \|Y\|\le1}
                        |\Phi(Y)|\le C L^{-1/8} .                    \tag{4}
$$
对负侧用 $V_+$ 截 $|s|\le(\log L)/2$，所失算子范数为任意逆幂小量。所有剩余项都在 $M(C_{c/\sqrt L})$，因推进把参数改成 $ce^s$。对截后算子 $V$ 用 $V^*V$ 与 $Y$ 的真空协方差，07 支撑 (6) 给 $C(1+c\sqrt L)^{-1/4}$。一般 $Y$ 取自伴两部即可。对正侧用 $V_-$ 作同一截断，取 $J$ 反射回负侧。常数可依赖于该组逼近的算子界和宽度。

## 只读半圈中线

若 (3) 在某个 $m$ 失败，则在一份超滤大集上，对所有 $j\ge m$ 都有 $t_{kj}\le C e^{-j^q}$。以下在此大集工作。对 (2) 的测试置
$$
 f(\zeta)=\langle Fw,V_- U_\zeta B\Omega\rangle
                   -\|w\|^2\langle F\Omega,U_\zeta B\Omega\rangle ,
 \qquad g(\zeta)=\langle Fw,X U_\zeta B\Omega\rangle .
$$
两者在 $0\le\Im\zeta\le\pi$ 有共同上盖，内部全纯，边界连续。实边因 $V_-$ 与 $B_s=\alpha_s B$ 对易而有 $f(s)=\Phi(FB_s)$ 实。顶边取 $B_s^\sharp=J B_s^*J$，由 $V_+$ 与 $B_s^\sharp$ 对易，
$$
             f(s+i\pi)=\Phi(F B_s^\sharp)+g(s+i\pi).
$$
在 $|s|\le\sqrt j$，第一项由 (4) 至多 $C(L_j e^{-\sqrt j})^{-1/8}$。第二项只需在中线读。事实上将 $B$ 的空间位移提出，虚推进四分之一圈将之变为热时 $L_j$，再作实推进，能量变成 $D_s\ge e^{-|s|}D$，与 $D$ 强对易。低端还可用 $B\Omega=e^{ic_j Q}\xi$，$\xi$ 为右楔自伴收缩的真空列，$Q$ 是该轴抛物线荷。由 07 支撑 (6) 的四分之一圈，有 $U_{i\pi/2} B\Omega=e^{-c_j Q}U_{i\pi/2}\xi$。据 07 [低能投影 (5)](../../20261211-ising-c4-07-radial-comparison/lattice/parabola.md#低能投影)，逐层积分得 $\|\mathbf1_{0<D<d}e^{-c_j Q}\|\le C(d/c_j)^{1/4}$。实推进只将这里的 $d$ 至多增大 $e^{|s|}$ 倍。用 $X\Omega=0$ 去掉真空，故
$$
             |g(s+i\pi/2)|\le t_{kj}
             +C\exp(-d_j^+ L_j e^{-\sqrt j})
             +C(d_j^- e^{\sqrt j}/c_j)^{1/4}
             \le C' e^{-j^q}.
$$
将 $f$ 依实边共轭反射，在 $|\Re\zeta|\le\sqrt j,\ |\Im\zeta|\le\pi$ 用 $e^{-\zeta^2}/\zeta$ 取留数。顶边的 $g$ 积分移到中线，下边相应取共轭。新增竖边和原竖边均为 $O(e^{-j})$，横边的核有共同一次范数。由此
$$
        \sup_{F,B}|\Phi(FB)|\le C e^{-j^q}.                         \tag{5}
$$
取自伴两部，(5) 也适用于普通收缩。此步保留 $X$，没有用两制备在真空上相同来交换它们在一般输入上的作用。

## 两张轴图只付一次误差

在半径 $2^j$ 取 07 整列删除稿的环，$k_j=\lceil b\log_2 j\rceil$，内外径 $2^{j\mp k_j}$。只删一条直线两侧的缝，在第 $l$ 层宽度为 $l^{-a}2^l$。两半环各稍微增厚后仍在 (2) 的远楔内，因为最小距至少 $c_0 2^j j^{-a-b}$。正侧还在 $C_{c_j}$ 内。事实上零面有 $|x|+|y|\le C 2^j j^b$，故 $c_j|u|=o(1)$ 且 $c_j y^2=o(L_j)$，并留严格余量给片内小菱形。由 (4)、(5) 和 t16x 变宽角缝 (1)，并生代数的单位球态误差至多 $C e^{-c_1 j^q}$。具体取秩 $\lceil e^{j^q/3}\rceil$ 和固定的尾幂二，核的损失为 $\exp(O(j^a(1+\log j)))$。归一化时可限在 $\|w_k\|\ge1/2$ 的超滤大集。于是对同图内远离缝的主片 $U_{ij}=2^jU_i$，
$$
       \Delta_{w_k}(Q_{U_{ij},E_j})\le C e^{-c_1 j^q} ,
$$
其中 $E_j$ 为剩余半环之并，$Q_{U,E}$ 为只按 $E\setminus U$ 选参考律的重抽。该投影在并生代数中的实现见去缝稿 (1) 后。旋转 $\pi/2$，并消去 $z$ 的转动相位，得另一份主波，所有同图估计不变，且仍以同一误差逼近 $z$。有限个固定小方片覆盖单位环时，各片总能在两张图之一避开缝，留有固定正角余量。

设 $z=[z_k]$，$w_{i,k}$ 用所选主波。按整列删除稿，对 $m'\le j\le N$ 共同删去从 $\lfloor m'/2\rfloor$ 到 $2N$ 的缝 $G^*$。$P_{G^*}$ 为给定缝外面迹的条件投影。缝内小固定比例方片可用**另一张图**的 (4) 作真空近似。因而由该稿 (3)–(4)，另图主波的缝损失在 $m'\to\infty$ 时一致于 $N$ 趋零。若 $\|[w_k]-z\|<\epsilon<1/4$，三角不等式给
$$
 \limsup_{m'\to\infty}\lim_{\mathcal U}
         \sup_{N\ge m'}\|z_k-P_{G^*}w_{i,k}\|\le 2\epsilon .
$$
这里先估 $(1-P_{G^*})z_k$，再加 $P_{G^*}(z_k-w_{i,k})$。不要求两份主波直接相等。

最后对 $D_U=1-P_U$，由整列删除稿 (1) 及其 (7) 前后的估计，
$$
 \sum_{j=m'}^N\|D_{U_{ij}}P_{G^*}w_{i,k}\|^2
 \le C\sum_{j\ge m'}\left(
      j^{-2bp}+(1+\log j)j^{-a(2p-1)}+e^{-c_1j^q}\right).
$$
右边趋零。将这些波代入 07 分组 (1) 的有限截断版，先逐 $k$ 送 $N\to\infty$，所用误差均由上述上确界控制。再取超极限和 $m'\to\infty$。以 $I_{m'}$ 表只读中心 $2^{m'}$ 框的预测，得到
$$
 \limsup_{m'\to\infty}\lim_{\mathcal U}
                      \|(1-I_{m'})z_k\|\le C_*\epsilon .
$$
$C_*$ 只依赖覆盖和分组常数，制备列的常数只乘已消失的尾。对每个固定 $m'$，$I_{m'}e^{-tD}$ 在 $t>0$ 时紧，见分组稿末段。$z$ 能量紧且弱零，先作用该紧算子再撤热时即得 $[I_{m'}z_k]=0$。所以左边是一。取 $C_*\epsilon_0<1$ 得矛盾，证明 (3)。

## 讨论边界

与 07 一致，单侧同槽真空化不能把不同制备之间的交叉态强行换成真空倍数。这里用同一真空向量的两个真实算子，在中线上检验它们的差。下一步可专查 (2) 对$2^{-j+o(j)}$ 能带内向量的压缩。一般有界楔算子列未给出该压缩的统一速率。即使排除 $\mathcal T_1$ 中全部逃逸，也仍需处理与所有有界楔制备列正交的部分及其与完整 C 的接口。

[support]: ../../20261211-ising-c4-07-radial-comparison/lattice/support.md
[gap]: ../../20261211-ising-c4-07-radial-comparison/pole/gap.md
[erase]: ../../20261211-ising-c4-07-radial-comparison/pole/erase.md
[group]: ../../20261211-ising-c4-07-radial-comparison/pole/group.md
[rank]: ../../20261211-ising-kac-fold/modular/rank.md
[pair]: ../../20261211-ising-c4-08-even-spectrum/screen/pair.md
