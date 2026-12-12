# 两窗转移的样本内统一上界

**结论**　对 [#63](../../problem.md) 的原四次系综，给定任意 $A>0$，以至少 $1-O_A(N^{-A})$ 的概率，以下估计对所有实区间 $I,J'$ 同时成立。取 $\ell_N=(\log N)N^{-5/2}$，

$$
 \boxed{\quad
 \frac1D\sum_{\lambda_i\in I,\lambda_j\in J'}T_{ij}
 \le C_A\sqrt N (|I|+\ell_N)(|J'|+\ell_N).
 \quad}
\tag{1}
$$

这里 $D=2^{N/2-1}$，$\tau=D^{-1}\operatorname{Tr}$，$M=\binom N4$，$H=H(J)=\sum_\alpha J_\alpha V_\alpha$，$V_\alpha=\Gamma_\alpha/\sqrt M$，$T_{ij}=\sum_\alpha|(V_\alpha)_{ij}|^2$，$P_I=\mathbf1_I(H)$，$\mathcal P(X)=\sum_\alpha V_\alpha X V_\alpha$。左边等于 $\tau P_I\mathcal P(P_{J'})$。该上界在观察样本后选择两个窗口也可用。它保留了起态在窗内的平均和四次方向的平均。

## 梯度的两种范数

固定确定的 $E\in\mathbb R$，整数 $q\ge2$ 及宽度 $qN^{-5/2}\le h\le N^{-1/2}$。取 [density.md](density.md) 的实双分量整函数

$$
 k(x)=\tfrac12(\operatorname{sinc}^2x+\operatorname{sinc}^2(x+\pi/2)),\quad
 F(x)=k(x)(\cos x,\sin x),\quad
 f=\mathcal F(J)=F((H-EI_D)/h).
$$

以两个 Hermitian 矩阵组成实 Hilbert 空间，使用 $\tau$ 的 Hilbert–Schmidt 范数。梯度、二阶导数用各高斯坐标的平方和范数。记

$$
 p=\|f\|^2,\quad z_0=\sqrt N\,h^2,\quad
 Z=z_0+h^2\|\nabla f\|^2,\quad u=h^2\|Df\|_{\rm op}^2 .
$$

$Df$ 的算符范数从高斯坐标欧氏空间映到上述 Hilbert 空间。先列出同时用到的三项估计，

$$
 \begin{aligned}
 &\|p\|_{L^q(J)}\le C h,\qquad
 u\le C p/N^2,\\
 &Z\ge z_0+c\sqrt N\, p^2-C N^{-2}p
    \qquad\text{在 }\Pr(\mathcal G^c)\le Ce^{-cN}\text{ 的事件 }\mathcal G\text{ 上}.
 \end{aligned}
\tag{2}
$$

第一式用于 $q\le C_1\log N$，$C_1$ 任意固定，取 $N$ 充分大。直接用 [density.md (1)](density.md) 对宽 $h$ 的各分箱求和，权重为 $O((1+l^2)^{-2})$。第三式即该文 (5)。为证第二式，注意 $F$ 的一阶分差满足
$\|F[x,y]\|\le C(k(x)+k(y))$。当 $|x-y|\ge1$ 这由函数值直接给出，近处用 $|k'(v)|\le C/(1+v^2)$。对任意单位系数方向 $b$，在能量基按分差展开，得
$h^2\|Df[b]\|^2\le C p\|H(b)\|_{\rm op}^2\le C p/N^2$，末步用 [time.md (5)](time.md)。

将 (2) 的二次不等式解成 $p\le C(N^{-5/2}+N^{-1/4}\sqrt Z)$。由 $Z\ge z_0$ 和 $h\ge qN^{-5/2}$，在 $\mathcal G$ 上有

$$
 \frac uZ\le\frac{C}{N^{5/2}h}\le C/q .
\tag{3}
$$

这是控制高次矩中交叉项的关键。

## 复 Wick 与带权二阶导数

置 $\alpha=\mathbb E Z^q$，$\Lambda=\sqrt N/h$。考虑实 Hilbert 向量 $Y=(h\nabla f,\sqrt{z_0})$ 的 $q$ 次张量幂，$\|Y\|^2=Z$。在实输入上梯度平方和的期望恰为

$$
 q A_1+\frac{q(q-1)}4 A_2,\qquad
 A_1=\mathbb E\,h^2 Z^{q-1}\|\nabla^2 f\|^2,\qquad
 A_2=\mathbb E Z^{q-2}\|\nabla Z\|_2^2 .
$$

交叉项用 $2\langle Y,\partial_iY\rangle=\partial_i Z$ 得到。给定 $2\le q\le C_1\log N$，有

$$
 A_1+(q-1)A_2/4\le C\Lambda\alpha .
\tag{4}
$$

确实，在 $Z_{\rm c}=\sqrt2J+i g$ 上，$g$ 为独立标准高斯向量，$F$ 的紧支撑傅里叶表示和 Duhamel 公式给出
$\|Y(Z_{\rm c})\|\le C\exp(C\|H(g)\|_{\rm op}/h)$。
对单个导数方向，乘 $h$ 后多出的系数至多 $C\|V_i\|_{\rm op}$，其平方和有界。用 [time.md (3)、(6)](time.md) 的复高斯恒等式与指数矩，按 Hermite 质量除以 $\alpha$ 后作 Jensen，得到

$$
 q A_1+\tfrac14 q(q-1) A_2
 \le\frac{\alpha}{\log3}\left[
       C(q+q\sqrt N/h+q^2/(N^2h^2))+\log(1/\alpha)\right].
$$

由 $\alpha\ge z_0^q$、$h\ge qN^{-5/2}$ 即得 (4)。实输入上还处处有 $Z\le C$ 和 $\|\nabla Z\|_2\le C/h$，这是同一 Duhamel 界分别用到一阶与二阶导数的结果。

记 $A_3=\mathbb E u Z^{q-3}\|\nabla Z\|_2^2$。由 (3)、(4)，

$$
 A_3\le C\Lambda\alpha/q^2 .
\tag{5}
$$

这里在 $\mathcal G^c$ 上用 $u\le Z$ 及实输入的粗界，代价至多 $C^q h^{-2}e^{-cN}$。因 $q=O(\log N)$ 且 $\alpha\ge z_0^q\ge\exp(-C(\log N)^2)$，该项可吸收。

## Gaussian 分部积分

令 $\mathscr L=\Delta-J\cdot\nabla$，记
$B_1=\mathbb E h^2 Z^{q-1}\|\mathscr L f\|^2$。
从 $\nabla\mathscr L f=(\mathscr L-1)\nabla f$ 出发，作两次高斯分部积分，

$$
 \begin{aligned}
 B_1={}& \mathbb E Z^{q-1}(Z-z_0)+ A_1+(q-1)A_2/2\\
 &-(q-1)h^2\mathbb E Z^{q-2}
                 \langle\mathscr L f,Df[\nabla Z]\rangle .
 \end{aligned}
$$

例如 $A_2$ 项来自 $h^2\langle\nabla f,\partial_i\nabla f\rangle=\partial_i Z/2$。固定 $N$ 时相关导数均有高斯可积界。最后项的绝对值至多 $(q-1)\sqrt{B_1 A_3}$，所以 (4)、(5) 给 $B_1\le C\Lambda\alpha$。

再对 $\alpha-z_0\mathbb E Z^{q-1}=h^2\mathbb E Z^{q-1}\|\nabla f\|^2$ 作一次分部积分，得到

$$
 \begin{aligned}
 \alpha-z_0\mathbb E Z^{q-1}
 &=-h^2\mathbb E Z^{q-1}\langle f,\mathscr L f\rangle
    -(q-1)h^2\mathbb E Z^{q-2}\langle f,Df[\nabla Z]\rangle\\
 &\le h\left(\sqrt{B_1}+(q-1)\sqrt{A_3}\right)
            \left(\mathbb E Z^{q-1}p\right)^{1/2}\\
 &\le C h\sqrt{\Lambda\alpha}\left(\mathbb E Z^{q-1}p\right)^{1/2}.
 \end{aligned}
$$

由 Hölder，$x=\|Z\|_{L^q}$ 满足 $x\le z_0+C h\sqrt{\Lambda x\|p\|_{L^q}}$。代入 (2) 后，

$$
 \|Z\|_{L^q}\le C\sqrt N\, h^2 .
\tag{6}
$$

## 回到两窗

对 $I=[E-h/2,E+h/2]$，$F$ 的分差在该箱上一致远离零，故
$\tau P_I\mathcal P(P_I)\le C Z$。
由 [density.md (4)](density.md) 的半正定算符
$\mathcal P_+=\mathcal P+C_0N^{-2}\mathrm{Id}$，
还有 $\tau P_I\mathcal P_+(P_I)\le CZ+C N^{-2}p$。所以

$$
 \|\tau P_I\mathcal P_+(P_I)\|_{L^q(J)}
 \le C\sqrt N\,h^2.
$$

取 $q$ 为充分大的固定常数倍 $\log N$，$h=qN^{-5/2}$。将 $[-N,N]$ 分成长 $h$ 的确定箱，末箱可放宽。由 Markov 不等式和并集界，以至少 $1-O_A(N^{-A})$ 的概率，同时对所有箱都有上述自配对的 $C_A\sqrt N h^2$ 上界，且谱落在 $[-N,N]$。任意两箱之间的配对由半正定 Cauchy–Schwarz 控制，利用 $T_{ij}\ge0$ 将任意两区间放宽到覆盖箱的并，即得 (1)。

特别地，当两个能窗的宽度均至少为 $\ell_N$，经四次方向平均的联合转移质量上界至多为常数乘 $\sqrt N$ 和两窗长度的乘积。当窗口宽度远小于 $\ell_N$，(1) 的误差仍然存在，不能用于孤立一般单个能级。

## 固定方向的两窗界

令 $d\ge2$ 为固定偶数，$a=\min(1,d/4)$，并取
$A(v)=\sum_{|S|=d}v_S\Gamma_S$，$v$ 为任意确定的复欧氏单位向量。可同时处理预选的至多 $N^B$ 个方向，$B$ 为任意固定常数。以至少 $1-O_{A,B,d}(N^{-A})$ 的概率，
$$
 \boxed{\quad
  \tau P_I A(v)P_{J'} A(v)^\ast
  \le C_{A,B,d}(\log N)^d N^{a/2}
       \big[(|I|+\ell_N)(|J'|+\ell_N)\big]^{(1+a)/2}.
 \quad}
\tag{7}
$$
$A$ 在概率和下标中仍指任意指定的尾指数。特别地，$d\ge4$ 时与 (1) 的右边只差对数幂。方向无需能写成单个正交标架的外积。

先取每个端点在间隔 $h=qN^{-5/2}$ 的网格上、位于 $[-N-1,N+1]$ 中的区间。对同一批样本，(1) 的证明给出 $\tau P_I\mathcal P_+(P_I)\le C\sqrt N(|I|+\ell_N)^2$，而 [density.md (2)](density.md) 给 $\tau P_I\le C(|I|+\ell_N)$。记 $\mathcal P_d$ 为第 $d$ 阶的 Clifford 共轭平均，[time.md (10)](time.md) 前的逐谱值估计给
$|\mathcal P_d|\preceq C_d\mathcal P_+^a$，这里的绝对值和序在矩阵 Hilbert 空间上。因此

$$
 \tau P_I|\mathcal P_d|(P_I)
 \le C_d(\tau P_I)^{1-a}\big(\tau P_I\mathcal P_+(P_I)\big)^a
 \le C_d N^{a/2}(|I|+\ell_N)^{1+a}.
$$

空投影可直接略过。对两个区间用 Cauchy–Schwarz，得到 (7) 去掉对数幂后的方向平均上界。上述事件可取旋转不变，因为计数和通道自配对都不随旋转改变。

下面把平均移到指定方向。对 $R$ 服从 Haar $SO(N)$，任意复向量 $w\in\Lambda^d\mathbb C^N$ 和整数 $l\ge1$，有

$$
 \|\langle w,(\Lambda^d R)v\rangle\|_{L^{2l}(R)}
 \le C_d(l/N)^{d/2}\|w\|_2.
\tag{8}
$$

先在 $O(N)$ 上证明，限制到行列式为正只损失至多因子二。令 $X$ 是 $N\times N$ 独立实标准高斯矩阵，极分解 $X=R_0 S$ 中 $R_0$ 为独立 Haar 正交矩阵，$S=(X^{\mathsf T} X)^{1/2}$。$S$ 的正交共轭不变性与符号、置换对称给 $\mathbb E\Lambda^d S=c_{N,d}I$。有 $c_{N,d}\ge c_d N^{d/2}$。事实上，$\operatorname{Tr}S^2\ge N^2/2$ 及 $\|S\|\le C\sqrt N$ 的共同概率趋一，前者由卡方集中，后者由两个单位球面上的 $1/4$ 网与标量高斯尾界。于是至少常数倍 $N$ 个奇异值超过常数倍 $\sqrt N$。对 $\Lambda^d S$ 的归一化迹取期望得下界。

$\langle w,(\Lambda^d X)v\rangle$ 是纯 $d$ 阶高斯量，因每个子式的每项都是不同变量的乘积。不同子式正交，平方均值为 $d!\|w\|_2^2$。用 [frequency.md (3)](frequency.md) 中的 Wick 配对矩界，再对极分解中的 $S$ 作条件 Jensen，即得 (8)。

给定样本，把每个能量矩阵元写成与 $(\Lambda^d R)v$ 的内积。对模平方和使用 $L^l$ 三角不等式及 (8)，得到旋转后的左边的 $L^l$ 范数至多为 $C_d l^d$ 乘 $\tau P_I\mathcal P_d(P_{J'})$。取 $l$ 为充分大的常数倍 $\log N$，对全部网格区间对与预选方向作并集界。由原系综旋转不变性回到预定方向。最后将任意两区间放宽到网格区间，利用左边是非负矩阵元平方和，完成 (7)。
