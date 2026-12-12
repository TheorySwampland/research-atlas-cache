# 固定小比例下的阻尼和随机压缩

以下系列用小而固定的颜色比例代替[第六批](../near-linear-rank.md)中随秩消失的尺度。极限次序始终为先固定小参数，再令内部秩 $p\to\infty$，最后使小参数趋零。目标是控制所有 $o(n)$ 的秩差。

## 约定

$q$ 为新增块大小，$n=p+q$。选 $0<\theta\ll1$，限于 $\theta/2\le q/p\le 2\theta$。记
$$
 b=q/p,\quad s=\log^4(e/\theta),\quad
 K=\lceil p/s\rceil,\quad h=s^{-16},\quad \tau=s^{-72},\quad t=s^{-170}.
\tag{1}
$$
本系列除专门注明外也可把 $s$ 取为 $\theta^{-1/800}$。只需要 $\log(e/\theta)\le s^{1/4}$、$\theta s^{696}\to0$ 及 $\theta$ 足够小。与其他章节的电荷符号区分，以下用 $j_\lambda=\frac12\|\lambda\|_1$ 表示电荷大小。$t$ 只作相位幅度。$O(\cdot)$ 常数与 $\theta,p$ 无关，可依赖固定的正质量、正紧逆温区间和统一输入常数。$o_p(1)$ 表示固定 $\theta$ 后趋零的量，速率可依赖 $\theta$。无需任何数值优化。

使用九个完整 Hermitian 矩阵，依次为 $X_1,X_2,X_3$ 和 $Y_1,\ldots,Y_6$，记整个组为 $C$。相对费米模块不变。完整迹方向都是独立中心振子，最终从物理配分函数中分离。设输入的总二阶位置矩 $\le C_0 p$，总动量平方 $\le C_0 p^3$。所有位置概率允许任意额外系数空间。定义 $\Phi$ 为[检测矩阵式 (1)](../defect-detector.md)中前三矩阵的共轭平均，$\mathcal L=1-\Phi$。

## 固定尺度的光滑检测

存在只依赖 $X$ 的共轭协变光滑正矩阵 $D$ 及正收缩 $B$，满足

* $\|D\|_{\rm op}\le C$，$\operatorname{rank}B\le C K$。在 $B$ 或其导数不为零时 $\operatorname{Tr}D\le C K$。
* 在无迹 Hermitian 空间上有二次型界 $\mathcal L/\tau+\mathcal J_D\ge0.93 I$，$\mathcal J_D(H)=(DH+HD)/2$，理解为取无迹压缩。
* 存在失概率 $O(s^{-1/10})+o_p(1)$ 的例外集。在其外有 $\|D\|_{\rm op}\le2$、$\operatorname{Tr}D\le C K$、$B=f(D)$，其中 $f$ 在 $(-\infty,1/10]$ 为零、在 $[1/5,\infty)$ 为一，且切口 (2) 成立，即
  $$
  \langle P,\mathcal L P\rangle\ge h\,\operatorname{rank}P
  \quad(K\le\operatorname{rank}P\le p/2).
  \tag{2}
  $$
* 对 $M=D,B$ 有
  $$
  \left\|\sum_\ell(\partial_\ell M)^*(\partial_\ell M)\right\|_{\rm op}
  +\left\|\sum_\ell(\partial_\ell M)(\partial_\ell M)^*\right\|_{\rm op}
  \le C p\,s^{290}.
  \tag{3}
  $$
  $\ell$ 遍历前三个位置的正交实坐标。

**证明。** 用[检测矩阵的偏 Fourier 及切口估计](../defect-detector.md)，在该证明的前半部把 $n^a$ 改为 $s$，只需 (2) 的两倍。截断位置为 $\sqrt p\,s^{1/20}$，截断动量为 $p^{3/2}s^{1/20}$。网点的对数系数 $9.1$ 小于小球节约的 $10.35$，乘子为 $pk\log s$，$k$ 为切口秩。低秩修补的每自由度对数代价仍只为 $O(\log s)$，因为 HS 半径与容差之比至多 $C s^{4+1/2+1/20}$。修补秩至多 $C p s^{-1.9}$。令 $s$ 足够大后并集概率随 $p$ 指数小。此处前三个迹坐标不影响跨块估计。

先取[原指数驻点](../defect-detector.md)的 $D_{\rm raw}$，目标系数和指数分别仍为 $0.95$ 及 $1000\log(ep)$。该证明的 (4)–(7) 只需 $K/p$ 小、$\sqrt\tau/h$ 及 $\tau^{1/4}/h$ 小，不用 $s$ 随 $p$ 变化。在切口下界为 $h$ 时给 $\operatorname{Tr}D_{\rm raw}\le C K$，$\|D_{\rm raw}\|\le1.98$，最后一界用原式 (6) 和充分大的 $s$。全局仍有 $\|D_{\rm raw}\|\le C$，无迹压缩至少 $0.94 I$。

现在对前三个实 Hermitian 坐标加方差 $\rho^2/p$ 的独立实高斯并平均 $D_{\rm raw}$，其中 $\rho=\tau^2$，定义 $D$。这个卷积是计算函数的一部分，无需对物理态加噪。高斯在伴随作用下不变。$\Phi$ 关于输入最大算符范数的变化在 HS 到 HS 算符范数中至多线性于该变化。确实竖排有界化是自伴膨胀上 $x(1+x^2)^{-1/2}$ 的非对角块，该函数算符 Lipschitz 可用
$$
 x(1+x^2)^{-1/2}=\frac{2}{\pi}\int_0^\infty
       \frac{x}{1+x^2+u^2}\,du .
$$
差的预解式上界可积，为 $C/(1+u^2)$，再用指数的 Duhamel 公式。故无迹压缩的平均损失为 $O(\rho/\tau)=O(\tau)$。在原切口界为 $2h$ 的位置，若高斯算符范数至多 $C'\rho$，每个跨块 HS 变化至多 $C''\rho\sqrt k$，因此切口仍有 $h$。补集概率指数小，由固定精度球面网和高斯尾得到。于是 $\operatorname{Tr}D$ 和算符范数有上述界。

避免原始导数中的 $\log p$ 是此处卷积的目的。若 $G_\ell$ 为独立标准实高斯，对单位向量 $v$，
$$
 \sum_\ell\|(\partial_\ell D)v\|^2
 =\frac{p}{\rho^2}\sum_\ell
 \|\mathbb E\,G_\ell D_{\rm raw}(X+\rho G/\sqrt p)v\|^2
 \le C p/\rho^2 .
$$
这是 Hilbert 值 Bessel 不等式。对 $f(D)$ 同样有此量级的界，在 $D$ 的统一谱区间外将 $f$ 光滑紧支延拓，用 Fourier 反演和指数微分，每次固定右侧单位向量应用上式，再积分，代价因子为常数倍 $\int |u\widehat f(u)|du$。取 $B=f(D)$ 再乘 $\operatorname{Tr}D/K$ 的光滑截断，使其在所需好集上一致为一、在两倍允许值以上为零。对标量 $\operatorname{Tr}D$ 也用 Bessel 不等式，导数范数至多 $C p^{3/2}/\rho$，除以 $K$ 至多 $C\sqrt p\,s^{145}$。这证明 (3)。截断常数选定后，活动区的定义取到包含好集和所有非零导数的位置。

## 衰减乘积

置 $D_1=e^{-\tau D/4}$，每步取 $W=D_1 U D_1$，其中 $U$ 取自 $\Phi$ 的原有限概率表。记
$$
 \Theta(H)=\mathbb E W^* H W,\qquad
 \ell=\lceil10^4\tau^{-1}\log(e/\theta)\rceil=O(s^{73}).
$$
$\Theta$ 为 HS 自伴正半定收缩。若 $\mathcal D(H)=D_1 H D_1$，则
$$
 I-\Theta=(I-\mathcal D^2)+\mathcal D\mathcal L\mathcal D
 \ \ge\ \tau\mathcal J_D+\tfrac12\mathcal L-C\tau^2 I.
$$
第二项用 $\|(I-\mathcal D)H\|_2\le C\tau\|H\|_2$。因此在无迹空间上的下界为 $0.4\tau$。在活动区，以单位矩阵检验 $I-\Theta$ 得 $C\tau K/p$，故有归一化首本征矩阵 $R\ge0$，$\|R\|_2=\sqrt p$，且
$$
 1-\lambda_1(\Theta)\le C\tau K/p,\qquad
 \operatorname{Tr}R/p\ge1-C K/p,\qquad
 \|\Theta^\ell-\lambda_1^\ell |R\rangle\langle R|/p\|_{2\to2}
 \le(e/\theta)^{-4000}.
\tag{4}
$$
正性由迭代施于 $I$ 并除以首模系数得出。这里不从 HS 误差推出 $R$ 的算符范数界。需要的是秩一测试矩阵的衰减。对任意单位向量 $u$，
$$
 \|\Theta^\ell(uu^*)\|_{\rm op}\le C\theta^{100}.
\tag{5}
$$
为避免用维数相关的 HS 误差来推此式，先对 $T=\Theta^j(uu^*)$ 用 $\operatorname{Tr}T\le1$。由无迹压缩下界和 $I-\Theta\ge0$，按 $T=T_0+(\operatorname{Tr}T)I/p$ 分解，
$$
 \langle T,(I-\Theta)T\rangle\ge0.2\tau\|T\|_2^2-C/p .
$$
又 $\|\Theta T\|_2^2\le\langle T,\Theta T\rangle$。故迭代给 $\|\Theta^\ell(uu^*)\|_2^2\le e^{-0.2\tau\ell}+C/(p\tau)$，对每个固定 $\theta$ 和所有充分大 $p$ 得 (5)。

令 $S_j=(I+X_j^2/s^2)^{-1/2}$，$j=2,3$。有
$\|S_j\|\le1,\ \|X_jS_j\|\le s$，且其导数平方和至多 $Cp$，由一阶差商的 HS 界得到。以
$$
 T_2=\Theta^\ell(S_2^2),\qquad A=f_0(T_2)
$$
定义第二个收缩，其中 $f_0$ 在 $[0,1/2]$ 为零、在 $[3/4,1]$ 为一。$\Theta$ 为正且 $\Theta(I)\le I$，$0\le T_2\le I$。在活动区且 $|X|\le \sqrt p\,s^{1/20}$，
$$
 \operatorname{Tr}(I-T_2)
 \le \ell \operatorname{Tr}(I-\Theta(I))+\operatorname{Tr}(I-S_2^2)
 \le C p\,\big(s^{-3/4}+s^{-1.9}\big).
\tag{6}
$$
故 $A=I$ 的空间余维为 $O(p s^{-3/4})$。$A$ 的导数平方和至多 $Cp\,s^{294}$。为看出这一点，每个 $W$ 沿正交微分方向的左右平方和至多 $Cp(1+\tau^2 s^{290})$，由 (3) 和积分公式得到。长度 $\ell$ 的字每项都是收缩，求导求和最多再付 $\ell^2$。乘 $S_2$、取平均和施用 $f_0$ 都保持所述粗界，最后一步用与 $f(D)$ 相同的 Fourier 论证。这里及下文，未标下标的矩阵范数是算符范数。

## 用一个真实跨块矩阵作压缩

令 $Z$ 是 $p\times q$ 矩阵，独立圆复高斯，元素方差 $1/p$。在后续应用中这正是一个独立波函数的平方密度，$Z$ 本身属于目标坐标。置
$$
 (J_Z v)_w=\sqrt{\pi_w/b}\,Z^* S_2 W_w v,\qquad
 G_Z=J_Z^*J_Z=\Theta^\ell(S_2 ZZ^*S_2/b),
\tag{7}
$$
$w$ 为全部长度 $\ell$ 的字，$\pi_w$ 为概率。对活动区任意固定 $X$ 有
$$
 \Pr_Z\{\|G_Z-T_2\|>\theta^4\}\le e^{-c_\theta p}.
\tag{8}
$$
对固定单位 $v$，二次型为 $b^{-1}\operatorname{Tr} Z^* M Z$，$M=S_2\Theta^\ell(vv^*)S_2$ 的迹至多一，算符范数至多 $C\theta^{100}$。对 $M$ 对角化，二次型是独立均值一指数变量的加权和，权为 $M$ 的本征值除以 $q$、各重复 $q$ 次。最大权和权的平方和均至多 $C\theta^{100}/q$。由 $-\log(1-x)-x\le 2x^2$（$|x|\le1/2$）和指数 Markov，偏差 $\theta^4/2$ 的概率至多 $2\exp(-c q\theta^{-92})$。用复单位球面的 $1/4$ 网即得 (8)，因为 $q/p\ge\theta/2$。$p$ 足够大时 $\|Z\|$ 超出固定大常数的概率也指数小，任一固定阶矩一致有界。

因此映射 $H\mapsto J_Z H J_Z^*$ 在 (8) 的好集上 HS 范数至多常数，且对以 $P_A=\operatorname{supp}A$ 为左右支撑的 $H$ 有
$$
 \|J_Z H J_Z^*\|_2\ge (1/2-\theta^4)\|H\|_2.
\tag{9}
$$
这里使用 $P_A G_Z P_A\ge (1/2-\theta^4)P_A$。在所有位置，粗界 $\|J_Z\|\le\|Z\|/\sqrt b$ 可以控制指数小尾。总字数可以依赖 $\theta$，固定 $\theta$ 后与 $p$ 无关。

再记录两个导数估计。对任意与 $Z$ 无关的 $v$，
$$
 \mathbb E_Z\sum_\alpha\|(\partial_{X^\alpha}J_Z)v\|^2
 \le C p\,s^{294}\|v\|^2,\qquad
 \sum_\alpha\|(\partial_{Z^\alpha}J_Z)v\|^2
 \le Cp\|v\|^2 .
\tag{10}
$$
第一式用 $\mathbb E ZZ^*=b I$ 后回到字和 $S_2$ 的导数平方和。若额外乘 $\|Z\|$ 的固定次幂，右侧只改常数，可由酉不变性或高斯四阶矩。第二式用 $\sum_\alpha\|(\partial_\alpha Z)^*u\|^2=2q\|u\|^2$（实、虚各一组坐标）。若在 $Z$ 的微分中插入左乘 $X_2$，即将每一方向 $\dot Z$ 换成 $X_2\dot Z$，则 $\|S_2 X_2\|\le s$ 只使右侧多因子 $s^2$。在 (10) 第一式中即使把自变量 $X$ 方向平方和限制为好集的积分，也可先上界成不限制的正和。所有导数平方和的指数都不依赖 $p$。
