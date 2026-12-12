# 能量压缩与多枚分离观测的高矩

本端 Lacia，条件证明。这里在每枚实际磁切线上工作，采用 07 [空间不变态 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/massless/ground.md#更新一枚内片)、[纤维算子](../../20261211-ising-c4-07-radial-comparison/massless/transfer.md#纤维算子和真空分离)、[两面核](../../20261211-ising-c4-07-radial-comparison/massless/kernel.md)、[实时间应力](../operator.md)、03 [Gevrey 能带估计 (9)–(11)](../../20261211-ising-c4-03-even-channel/segment/gevrey.md#高矩中共享能带损失)及所列候选上游。与[横移平均稿](mean.md)分开，这里的高矩要求各份算子在原物理坐标中局域，或由下述尾控制。它可用于同一酉作用后的整份平均。

## 双槽低能压缩

记 $D$ 为通常时间能量，$E_\delta=\mathbf1_{\{D\le\delta\}}$。设 $\alpha_0>0$ 为两面核所用远端条件密度比较的幂。对半径 $R$ 的物理菱形内有界元 $C$，
$$
 \begin{aligned}
   \|E_\delta(C-\langle\Omega,C\Omega\rangle)E_\delta\|
      &\le C_1(\delta R)^{\alpha_0/(2+\alpha_0)}\|C\|,\\
   \|C E_\delta\|&\le C_1\big(\|C\Omega\|
                               +(\delta R)^{\alpha_0}\|C\|\big).
 \end{aligned}                                                       \tag{1}
$$
常数对中心平移一致。可用单位换元取 $R=1$，以下保留 $R$。平凡范围由调大常数处理。

给定能带内单位向量 $w$，写 $w=e^{-sD}v$，$\|v\|\le e^{s\delta}$。设 $X_0,X_s$ 为欧氏两张整面。由 Markov 转移，
$$
    |w(X_0)|^2\le E[|v(X_s)|^2\mid X_0],
       \qquad \int\big(E[|v(X_s)|^2\mid X_0]-|w(X_0)|^2\big)
                           \le e^{2s\delta}-1 .
$$
对支在半宽 $T$ 零时方片的有界乘法 $F$，$s\ge4T$，两面条件密度比在 $1+O((T/s)^{\alpha_0})$ 内，给
$$
 \begin{aligned}
  |\langle w,Fw\rangle-\langle\Omega,F\Omega\rangle|
      &\le C\big(s\delta+(T/s)^{\alpha_0}\big)\|F\|,\\
  \langle w,Fw\rangle &\le C\langle\Omega,F\Omega\rangle
                               \qquad(F\ge0).
 \end{aligned}                                                       \tag{2}
$$
只要求 $s\delta$ 有固定上盖，常数可依赖该上盖。第一行先代入条件平方，再把 $\|v\|^2$ 换成一。第二行直接使用条件平方的单侧。

取内方片 $u$ 半宽 $2R$，外方片半宽 $T\ge8R$，$m$ 为中间方环。按 07 的记号，$P_T$ 为以 $u\cup m$ 为参考的内片重抽投影。对一片用[空间不变态稿 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/massless/ground.md#更新一枚内片)的同一计算，
$$
               \|(1-P_T) E_\delta\|
                       \le C e^{T\delta}(R/T)^{\alpha_0}.           \tag{3}
$$
这里在 $w=e^{-TD}v$ 的乘积表示中，给定 $m$、外部和高面，核 $r_*/\sqrt r$ 距一至多 $C(R/T)^{\alpha_0}$。单片时没有多片的远隔误差。对该核投去常数后用条件 Cauchy 即得 (3)。这一步保留了付出的 $e^{T\delta}$。

由纤维算子表示 $P_TC P_T=F_T(m)P_T$，$\|F_T\|\le\|C\|$。用 (2)、(3) 在 $w,\Omega$ 两态上，第一式的对角差至多
$$
       C\big((R/T)^{\alpha_0}+(T/s)^{\alpha_0}
                                +s\delta\big)\|C\|.
$$
取 $T=R(\delta R)^{-1/(2+\alpha_0)}$、$s=R(\delta R)^{-2/(2+\alpha_0)}$，极化即得 (1) 第一行。对 $C^\dagger C$ 的压缩得到非负乘法 $F_T$，此时 $P_T$ 与 $F_T$ 对易，
$\|C P_T w\|\le\|\sqrt{F_T}w\|$ 且
$\|\sqrt{F_T}\Omega\|\le\|C P_T\Omega\|+\|C\|\|(1-P_T)\Omega\|$。
取 $T=\delta^{-1}$、$s=4T$，由 (2) 第二行和 (3) 得 (1) 第二行。

## 测试族和平均

以下 $B$ 为固定有限长度的应力词或其有限和，先在平移光滑域上取值。用单位时空坐标。每份涂抹的横窗支在 $[-2,2]$，一次范数至多一，允许固定有限阶横导数。两光向坐标的窗 $F$ 满足
$$
   \int(1+|u|+|v|)^m|\partial_t^j F(u,v)|\,du\,dv
                     \le C^{1+m+j} m!^\sigma j!^\rho,
             \qquad \sigma,\rho>1.                                \tag{4}
$$
$C$ 为共同常数，$t$ 是通常物理时间，允许固定有限个坐标幂及固定阶导数后仍有 (4)。例如[正频两侧窗](window.md#改在正频率分割)满足此条件，可取 $\rho=d$、$\sigma=1+d$。令 $\dagger$ 为形式伴随，$Y=B^\dagger B$，$Y_c$ 为横移 $c$。以下的 $C$ 只依赖测试族的共同上盖和固定参数。

对每个固定 $b_0>0$，存在有限 $q>0$，使对整数 $n\ge2$、$N\ge n^q$ 和任意横向中心满足 $|c_i-c_j|\ge n^q$（$i\ne j$），有
$$
    \boxed{\quad
       \left\|\left(\frac1N\sum_{i=1}^N Y_{c_i}\right)^n\Omega\right\|
                     \le \big[C(\|B\Omega\|^2+n^{-b_0})\big]^n .
          \quad}                                                     \tag{5}
$$
若不采用 (1)，右端仍可取 $C^n$。这里允许 $B$ 随 $n$ 变动，只需有共同的 (4)。各中心也可用不同的词，右端取真空平方范数的最大值。

在 (5) 中，若 $z=A'\Omega$，$A'$ 为与各份 $B_{c_i}$ 强对易的有界元，其伴随也与各份及其伴随强对易，则
$$
   \boxed{\quad
      \frac1N\sum_i\|B_{c_i}z\|^2
          \le C(\|B\Omega\|^2+n^{-b_0})
                       \left(\|z\|^2+e^{-n}\|A'\|^2\right).
         \quad}                                                      \tag{6}
$$
亦可改成在长度至少 $4n^{2q}$ 的任一区间连续平均，此时同一 $A'$ 必须有该区间全部对易。确实写 $\overline Y=N^{-1}\sum_iY_{c_i}$，在 $A'$ 作用于真空上的有限积中可逐项移序。因此 $\|\overline Y^n z\|\le\|A'\|\|\overline Y^n\Omega\|$。用正对称算子的矩插值（也可取 Friedrichs 扩张，所用有限积向量已经在域内），
$$
   \langle z,\overline Y z\rangle
      \le\|z\|^{2-1/n}\|\overline Y^n z\|^{1/n}.
$$
分 $\|z\|\ge e^{-n}\|A'\|$ 和补集即得 (6)。连续版将区间平分成 $N=\lceil n^q\rceil$ 段，对共同的段内偏移积分。

## 低能测试的图

对任一固定长度的 $B$，有某个 $\eta>0$ 使
$$
           \| B E_\delta\|\le
                 C\big(\|B\Omega\|+\delta^\eta\big)
                           \qquad(0<\delta\le1).                   \tag{7}
$$
确实把窗截到半径 $R=\delta^{-1/2}$，各固定图的误差任意逆幂小。截后 $B_R$ 的闭包从属于相应大菱形，有限和与乘积用共同平移光滑域上的形式伴随给可闭性，再按[分片闭图论证](../../20261211-ising-c4-03-even-channel/seam/pair.md#不微分横向振幅的图界)在稍大的盒内作。每个 $\|B_R^\dagger B_R E_1\|$ 有共同上盖，因各固定图阶在 (4) 中受控。将 $B_R$ 在 $\delta^{-\alpha_0/4}$ 作右谱截断，在 $E_1$ 上所去尾至多 $C\delta^{\alpha_0/4}$。用 (1) 第二行估计截后算子，得 (7)，可取 $\eta=\alpha_0/4$。

下述粗界只依赖 (4)。设 $P_i$ 为通常能量单位带。每枚基本涂抹 $T$（含固定阶横导数）满足
$$
      \|P_i T P_j\|\le C(1+i+j)^p
                         \exp(-c|i-j|^{1/\rho})                     \tag{8}
$$
对某个固定 $p$ 成立。由实时间点型、带内分部和 (4) 即得，横导数由动量与能量的比较支付。任取 $k$ 份基本因子，允许各自任意时空平移，按 (8) 及[热宽稿 (4)](window.md#单格的谱截断)的带增量求和，
$$
       \| T_1\cdots T_k E_1\|\le (C k)^{C k}.
$$
若只求和到所有能带增量绝对值之和 $\ge H$ 的路径，则上盖还多一个 $\exp(-c' H^{1/\rho})$。具体用四分之一份指数支付全部多项式，四分之一份支付该大增量，余下逐槽求和。将时空窗在两个光向坐标上截到半宽 $M$（固定 Gevrey 截断阶数 $\le\rho$），(4) 中的时间导数界对尾多一个 $\exp(-c M^{1/\sigma})$，由优化空间权 $m$ 给出。(8) 及乘积上盖在至少一槽为此尾时也有同一额外因子。

## 按整份重格切时间转移

展开 (5) 左端范数的平方。一项为 $m=2n$ 槽的真空期望。对同一横移中心的重复槽先合在一起。不同中心的槽可以任意换序至误差 $O(e^{-n^2})$，只须 $q$ 充分大。事实上令 $M=n^q/100$，将每槽光向支撑都截在 $M$ 内，互异中心逐点类空。截尾总费用至多
$(C n)^{C n}\exp(-c M^{1/\sigma})$。紧窗的乘积在共同图域上精确交换，由[四格稿](soft.md#四份应力的统一上盖)的从属性论证。重排后再撤截断。故只需估计
$$
                \langle\Omega,\prod_{i=1}^k Y_{c_i}^{m_i}\Omega\rangle ,
        \qquad m_i\ge1,\quad\sum_i m_i=m ,
$$
这里 $k$ 枚中心互异。

取 $\tau=n^{-a}$、$H=n^b$，$a,b$ 充分大。以 $w\in C_c^\infty((-2,2))$ 为实偶 Gevrey 二阶，$[-1,1]$ 为一。每个整块 $Y_{c_i}^{m_i}$ 按通常时间转移 $\omega$ 分成三份，
$$
 w(\omega/\tau),\qquad
   \mathbf1_{\{\omega>0\}}\big(w(\omega/H)-w(\omega/\tau)\big),
 \qquad
   \mathbf1_{\{\omega<0\}}\big(w(\omega/H)-w(\omega/\tau)\big).
$$
具体把相应乘子的逆 Fourier 核作用于整块的共同时间平移。每个核一次范数至多 $C(1+\log(H/\tau))$，在 $|t|>M$ 上的尾至多
$$
            C(1+\log(H/\tau))\exp(-c(\tau M)^{1/2}) .
$$
确实两枚正负片可在 $\tau$ 与 $H$ 间沿倍率积分 $z w'(z)$ 的单侧片，后者为离零紧 Gevrey 窗。最低片的一次范数为固定常数。总和未包含的转移是 $1-w(\omega/H)$，逆核为点质量减去一次范数有界的核。只要一块有此余项，路径增量和就至少为 $H-2$，因为该块两端单位带的距离若更小，则 Fourier 支撑直接给零。此带支撑可在各块的两个端点用紧能量截止并按时间差的谱表示检验，再用 (8) 的绝对求和撤去。故所有大转移余项一起至多
$(C n)^{C n}\exp(-c H^{1/\rho})$。

若有任一正转移片，将它整块移到最左，真空配对为零。负转移片移到最右同理。每次换序，在各块内部先截窗到 $M$，再将共同时间位移截到 $M$，不同中心仍严格类空。撤去两端的截断后才用转移的支撑消项。按 (8) 和逆核尾，包含所有分配的总误差至多
$$
       (C n)^{C n}\left[
               \exp(-c M^{1/\sigma})+
               \exp(-c(\tau M)^{1/2})\right].
$$
先取 $b>3\rho$，在 $a$ 固定后取 $q>3\sigma+a+8$，这些误差都为 $O(e^{-n^2})$。以上无须在同一槽同时假设时间和频率有紧支撑。

剩下整组低转移。每份只改变能量至多 $2\tau$，故所有中间能量在 $E_{2m\tau}$ 内。每一块采用
$$
  \left\|E_{2m\tau}
       (Y_{c_i}^{m_i})_{\rm low} E_{2m\tau}\right\|
       \le C \left\|E_{2m\tau}Y_{c_i}^{m_i}E_{2m\tau}\right\| .
$$
这一步使用低片核的固定一次范数。若 $m_i=1$，右端由 (7) 至多为 $C(\|B\Omega\|^2+n^{-b_0})$，取 $a$ 足够大使 $2\eta(a-1)>b_0$。若 $m_i>1$，直接用 $(C m_i)^{C m_i}$。因此写 $d_*=\|B\Omega\|^2+n^{-b_0}$，任一有 $k$ 枚互异中心的项上盖为
$$
               (C d_*)^m n^{C'(m-k)}+O(e^{-n^2}).
$$
因为 $\sum_{m_i>1} m_i\le2(m-k)$，且 $d_*\ge n^{-b_0}$。$C'$ 只取决于测试族和 $b_0$。

## 计数

恰有 $k$ 枚互异中心的有序组至多 $N^k m^{2(m-k)}$。确实先标出 $m-k$ 枚重复槽，每枚选一份更早的同号中心作指针，首次出现的槽至多各有 $N$ 种选择。除以 $N^m$ 并再增大 $q>C'+4$，对 $m-k$ 的几何级数求和即得 (5)，有限小 $n$ 由调大 $C$ 处理。不采用 (1) 时，单枚低片也用固定能量图常数即可。

## 与粗格滤子的接口

例如在[横移平均稿 (4)](mean.md#粗格内的应力尾)未乘 $V$ 的项，$T=B-B_Q$ 是上述测试族，对侧代表与整批横移都交换。把原来的 $M=h/\sigma$ 取成大于 $4n^{2q}$ 的任一数，(6) 给
$$
   \overline{\|Tz_j\|^2}^{\,j}\le
     C_b\big(\|T\Omega\|^2+n^{-b}\big)
                               \big(\|z_j\|^2+C_x e^{-n}\big)
$$
对任一固定 $b$ 成立，$q$ 可依赖 $b$。作用在 $z_j$ 上的各固定阶谱尾一样可用 (6)。若使用一枚覆盖所有横格的共同位移 $V$，且这些局域词与 $V A_j V^*$ 全部交换，(6) 直接用于 $V z_j$，真空权重取原局域词的真空权重。

若位移 $V$ 随横格而变，不能把 $V A_j V^*$ 当成共同的有界元。把位移移到另一槽也会出现 $V_i^* Y_{c_i} V_i$，本页没有给这些变形后算子的分离换序。因此 (5) 本身没有把[平方根对数稿](block.md)中的粗格比降到多项式。
