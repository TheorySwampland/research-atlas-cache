# 双份 Fourier 演化与带标记局部谱律

**结论**　在 [#63](../../problem.md) 的无偏置四次模型，设 $t$ 为物理时间，即指数中的 Hamiltonian 是 $\sqrt N H$。对任意固定 $t_0>0$ 和 $\epsilon>0$，在 $t_0\le |t|\le N^{2-\epsilon}$ 上，任一确定有界标记 $A$ 的归一化迹 $\tau(Ae^{it\sqrt N H})$ 的平方均值小于任意固定逆幂。由此，[window.md](window.md) 的局部谱测度首项和误差都可推至能量宽度 $N^{-5/2+\epsilon}$。这提供真实四次系综的纸面证明，平均窗仍远宽于典型能级间距。

## 陈述

令 $D_0=2^{N/2}$，$\mathcal S$ 为全自旋空间，$\tau_0=D_0^{-1}\operatorname{Tr}$，$\tau_+$ 为正宇称块归一化迹。记

$$
 M=\binom N4,\qquad H(x)=\sum_{\alpha=1}^M x_\alpha V_\alpha,\qquad
 V_\alpha=\Gamma_\alpha/\sqrt M,\qquad U_t(x)=e^{it\sqrt N H(x)} .
$$

这里 $\alpha$ 遍历四元组，$J$ 为 $M$ 维标准实高斯向量。单项式相位同[原题记录](source.md)。以下 $O(N^{-\infty})$ 表示对每个固定 $B>0$ 都有 $O_B(N^{-B})$ 界。对全空间矩阵先证明

$$
 \boxed{\quad
 \sup_{\substack{t_0\le |t|\le N^{2-\epsilon}\\ \|A\|_{\rm op}\le1}}
 \mathbb E_J\left|\tau_0(AU_t(J))\right|^2=O(N^{-\infty}) .
 \quad}
\tag{1}
$$

上确界在期望之外，标记允许随维数变化。把正宇称块的标记在另一块补零并乘二即得 $\tau_+$ 版本。只需证明 $0<\epsilon<1$、$t>0$，负时间由 $J$ 对称性处理。

证明中 Fourier 变换作用于**无序变量** $x$。双份演化保证末尾取到的是随机迹的模平方期望。左侧第一份 Hamiltonian 的谱投影用来区分传播区域。右侧两个因子给出符号相反的两项，必须分别估计。

## Fourier 方程与速度界

记 $\mathcal D=\mathcal S\otimes\overline{\mathcal S}$，
$\mathcal H=\operatorname{End}(\mathcal D)$，内积为
$\langle X,Y\rangle=D_0^{-2}\operatorname{Tr}(X^\ast Y)$，范数简记为 $|X|_{\mathcal H}$。在 $\mathcal H$ 上写 $L_C X=CX$，$R_C X=XC$。设

$$
 g(x)=(2\pi)^{-M/4}e^{-|x|^2/4},\qquad
 \Psi_t=\mathscr F_x\{g(x)(U_t(x)\otimes\overline{U_t(x)})\},
 \qquad
 W_\alpha=V_\alpha\otimes I-I\otimes\overline{V_\alpha}.
$$

$\mathscr F_x$ 是核 $(2\pi)^{-M/2}e^{-ip\cdot x}$ 的酉 Fourier 变换，$p$ 是实对偶变量。$|\widehat g|^2\,dp$ 为协方差 $I_M/4$ 的中心高斯律。第二份是共轭空间上的共轭矩阵，故联合指数为 $it\sqrt N\sum x_\alpha W_\alpha$。可用左乘或右乘写演化，下文用右乘，

$$
 \partial_t\Psi_t=-\sqrt N\sum_\alpha R_{W_\alpha}\partial_{p_\alpha}\Psi_t,
 \qquad \Psi_0(p)=\widehat g(p)I_{\mathcal D}.
\tag{2}
$$

固定维数和时间时这些波函数为 Schwartz 函数，由酉指数的 Duhamel 导数公式即可验证。置
$\varrho_t=|\Psi_t|_{\mathcal H}^2$、
$j_\alpha=\sqrt N\langle\Psi_t,R_{W_\alpha}\Psi_t\rangle$。
则 $\int\varrho_t=1$ 且有连续性方程和逐点速度界

$$
 \partial_t\varrho_t+\operatorname{div}j=0,\qquad
 |j|\le C N^{-1/2}\varrho_t .
\tag{3}
$$

确实，对任意欧氏单位向量 $v$，[time.md (5)](time.md) 给 $\|\sum v_\alpha W_\alpha\|\le2\|H(v)\|\le C/N$。因此若闭集 $\mathcal G$ 在初始高斯下补集概率为 $u$，则任何 $0\le t\le T$ 都有

$$
 \int_{\operatorname{dist}(p,\mathcal G)>CT/\sqrt N}\varrho_t(p)\,dp\le u.
\tag{4}
$$

对 $\operatorname{dist}(p,\mathcal G)-Ct/\sqrt N$ 取有界光滑非减阶跃逼近，与 (3) 配对后积分非增，再取极限。距离函数为 Lipschitz，分部积分可先用空间截断与卷积。

## 传播区域上的交换子

记 $Y_0(p)=H(p)/\sqrt N$，$Y=L_{Y_0(p)\otimes I}$。取 $T=N^{2-\epsilon}$。给定任意固定正整数 $k_*$，存在一族集合 $\mathcal G_T$，其外部对 (2) 全部 $0\le t\le T$ 的质量至多 $Ce^{-cN}$，且在其中

$$
 \|Y_0\|\le C,\qquad
 \max_\alpha\|\operatorname{ad}_{Y_0}^k\Gamma_\alpha\|
 \le C_{k,\epsilon}N^{-\gamma k},\quad
 1\le k\le k_*,\qquad \gamma=\epsilon/3 .
\tag{5}
$$

矩阵与算符未另注明时用算符范数。

**初始高斯。** 对 $p$ 服从 $|\widehat g|^2dp$，先有
$\mathbb E\tau_0 |Y_0|^{2q}\le(2q-1)!!/(4N)^q$。对每个固定 $k$，

$$
 \mathbb E\tau_0|\operatorname{ad}_{Y_0}^k\Gamma_\alpha|^{2q}
 \le(C_k q/N^2)^{kq}.
\tag{6}
$$

展开 $2q$ 条对易子链并作 Wick 配对。即使两端在不同链内，每个配对的首次出现也必须与所在链当时的活跃支撑相交。支撑大小至多 $4+2k$，因此至多有 $C_k M/N$ 种四元组可选。每对的系数是 $1/(4NM)$，每个对易子至多付因子二，共 $(2kq-1)!!$ 个配对，末尾迹绝对值至多一。这证明 (6)。取 $q=N$，用维数 $D_0$ 将规范化迹矩转到算符范数，再作并集界，得到初始高斯概率至少 $1-Ce^{-cN}$ 的闭集 $\mathcal G$，在其上 $\|Y_0\|\le C$ 且 (5) 可取 $\gamma=1/2$。

**随时间放宽。** 令 $\mathcal G_T$ 是 (4) 的闭邻域。写 $p=p_0+u$，其中 $p_0\in\mathcal G$，$\|u\|_2\le C N^{3/2-\epsilon}$。置 $A_0=Y_0(p_0)$、$B_0=Y_0(u)$，由 [time.md (5)](time.md) 有 $\|B_0\|\le C N^{-\epsilon}$。于是

$$
 \|\operatorname{ad}_{A_0}^l B_0\|
 \le C_l\min(N^{-\epsilon},N^{1-\epsilon-l/2})
 \le C_l N^{-\gamma(l+1)} .
$$

第二个上界来自按 $\Gamma_\alpha$ 展开 $B_0$，其系数绝对值和至多 $\|u\|_2/\sqrt N$。以 Leibniz 法则展开 $\operatorname{ad}_{A_0+B_0}^k\Gamma_\alpha$，每项是一个 $\operatorname{ad}_{A_0}^{l_0}\Gamma_\alpha$ 与若干 $\operatorname{ad}_{A_0}^{l_j} B_0$ 的乘积，且 $l_0+\sum_{j\ge1}(l_j+1)=k$。由此得 (5)。

## 两个对合和

在 $\mathcal H$ 上置

$$
 Z_1=N^{-1}\sum_{a=1}^N L_{\gamma_a\otimes I}R_{\gamma_a\otimes I},
 \qquad
 Z_2=N^{-1}\sum_{a=1}^N L_{\gamma_a\otimes I}R_{I\otimes\overline{\gamma_a}} .
$$

各自的求和项是对易 Hermitian 对合，无需 $Z_1$ 和 $Z_2$ 彼此对易。定义

$$
 \mathcal T=\sum_\alpha L_{V_\alpha\otimes I}R_{W_\alpha}
 =P_N(Z_1)-P_N(Z_2),
 \quad
 P_N(z)=\frac{N^4z^4-(6N-8)N^2 z^2+3N(N-2)}
 {N(N-1)(N-2)(N-3)} .
\tag{7}
$$

多项式是四个不同对合的乘积平均，见 [compression.md](compression.md)。右乘的复合会反转顺序，四个不同因子反转的符号为正，两个四次单项式的负号也相消。下文的谱投影均作用在矩阵 Hilbert 空间上。

**第一份的两侧。** 对 $Z_1$，在第一份 Clifford 偶次 $s$ 上本征值为 $1-2s/N$。存在绝对小常数 $t_*>0$，可要求 $t_*\le t_0$，使

$$
 \int |\mathbf1_{\{Z_1<3/4\}}\Psi_t|_{\mathcal H}^2\,dp
 \le C e^{-cN},\qquad 0\le t\le t_* .
\tag{8}
$$

在实 $x$ 上，第一份 $U_t$ 的指数级数中，次数 $s>N/8$ 需要至少 $N/32$ 个四次因子。用 $\mathbb E\tau_0 H^{2r}\le(2r-1)!!$ 和平方均值的三角不等式，此尾的范数至多 $\sum_{r\ge N/32}(C |t|\sqrt{N/r})^r$。第二份在每个实 $x$ 上酉，故不改变范数。Fourier 变换作用在系数上，保留此估计。

**交叉两侧。** 对 $Z_2$ 和任意 $\theta>0$，在所有实时间有

$$
 \int |\mathbf1_{\{|Z_2|>N^{-1/2+\theta}\}}\Psi_t|_{\mathcal H}^2\,dp
 \le2\exp(-N^{2\theta}/2).
\tag{9}
$$

回到实 $x$，把矩阵 $U_t\otimes\overline{U_t}$ 看成单位 Hilbert–Schmidt 向量。$Z_2$ 中任一非空子集的对合乘积期望都为零，因为左第一份和右第二份的归一化迹配对因子分离，酉性使其各等于一个非空 Clifford 乘积的归一化迹，至多差相位。这里使用全空间迹，包括满支撑的乘积也无迹。因此这些对合在该向量上的联合谱律为独立均匀符号。取符号和的尾界并用 Plancherel 即得。若在开始时就只取一个宇称块，满支撑迹的论证须改写。

**窄带作用。** 对 $a=1,2$，$Z_a$ 的本征值为 $z_r=1-2r/N$。$Y$ 在其谱分解中只连接 $|r-r'|\le4$ 的块，因为左乘第一份的一个四次单项式至多翻动四个对合符号。在 $\mathcal G_T$ 上有 $\|Y\|\le C$，故每个固定 $l\ge1$ 和对应谱投影 $E_{a,r}$ 满足

$$
 \|\operatorname{ad}_Y^l P_N(Z_a) E_{a,r}\|
 \le C_l\left(\frac{|z_r|^3}{N}+\frac1{N^2}\right).
\tag{10}
$$

在交换子内减去常数 $P_N(z_r)$ 后展开，出现的谱值至多相隔 $4l$ 个指标。由 (7) 在这些谱值上的差估计得到 (10)。输出仍在距 $r$ 至多 $4l$ 的块中。因此对任意 $v\in\mathcal H$，

$$
 |\langle v,\operatorname{ad}_Y^l P_N(Z_a)v\rangle|
 \le C_l\langle v,(N^{-1}|Z_a|^3+N^{-2}I)v\rangle .
\tag{11}
$$

将相邻分块的范数乘积用两平方之和的一半控制，并用 $|z_r-z_{r'}|\le8l/N$ 即可。

## 移动的平滑截断

置 $\beta=(\log N)^2$，取

$$
 F(x)=\frac{1-\tanh(\beta x)}2,\qquad
 \chi(x)=\sqrt{\beta/2}\,\operatorname{sech}(\beta x).
$$

于是 $F'=-\chi^2$，$\chi^2\le2\beta F$。设 $u(t)$ 为有界的分段线性实函数，写 $X=Y-u(t)I$，并定义

$$
 L(t)=\int\langle\Psi_t,F(X)\Psi_t\rangle\,dp,\qquad
 v_t(p)=\chi(X)\Psi_t(p).
$$

对 (2) 使用分部积分。$R_{W_\alpha}$ 自伴且与 $F(X)$ 对易，$\partial_{p_\alpha} X=L_{V_\alpha\otimes I}/\sqrt N$，因此在 $u$ 的线性区间内

$$
 L'(t)=u'(t)\int |v_t|_{\mathcal H}^2\,dp
       +\int\langle\Psi_t,DF_X(\mathcal T)\Psi_t\rangle\,dp .
\tag{12}
$$

这里 $DF_X$ 为矩阵函数的一阶导数。因为 $R_{W_\alpha}$ 与 $X$ 的谱投影对易，在分差公式中可把右乘因子放进导数的输入，所以 (7) 的 $\mathcal T$ 正是 (12) 中的算符。

### 精确分差与余项

对任意 Hermitian $X$ 及矩阵 $C$ 有

$$
 -DF_X(C)
 =\chi(X)\left[\frac12\int_{-1}^1 e^{s\beta X} C e^{-s\beta X}\,ds\right]\chi(X).
\tag{13}
$$

在 $X$ 的本征基上，方括号的乘子为
$\sinh(\beta(x-y))/(\beta(x-y))$，和两端的 $\chi$ 相乘，正好是 $-F$ 的一阶分差，重合处也成立。因 $\|\chi(X)e^{s\beta X}\|\le\sqrt{2\beta}$ 对 $|s|\le1$ 成立，全空间上有 $\|DF_X(C)\|\le2\beta\|C\|$。

固定 $m\ge1$。在 (13) 中对中间的共轭作用作 $2m-1$ 次 Taylor 截断，奇数项积分为零。置

$$
 B_a=\sum_{j=0}^{m-1}
   \frac{\beta^{2j}}{(2j+1)!}\operatorname{ad}_Y^{2j} P_N(Z_a).
$$

由带积分余项的 Taylor 公式，

$$
 -DF_X(\mathcal T)=\chi(X)(B_1-B_2)\chi(X)+E_m,\qquad
 \|E_m\|\le \frac{2\beta^{2m+1}}{(2m)!}
                \|\operatorname{ad}_Y^{2m}\mathcal T\|.
\tag{14}
$$

这里余项内共轭的参数在 $[-1,1]$，同样可用两侧 $\chi$ 控制。取 (5) 的 $k_*=2m$。因为 $Y$ 与右乘对易，$\|\operatorname{ad}_Y^{2m}\mathcal T\|\le2\max_\alpha\|\operatorname{ad}_{Y_0}^{2m}\Gamma_\alpha\|$。在 $\mathcal G_T$ 上，选足够大的固定 $m$ 可使 (14) 的误差小于任意指定的 $N^{-B}$。对 $\mathcal G_T$ 之外，直接用 (13) 的全空间界和 (4)，不在坏集展开。

### 主要部分的符号

在 $\mathcal G_T$ 上，对任意固定 $\sigma>0$ 有

$$
 \tfrac12 Z_a^4-C_{m,\sigma}N^{-2+\sigma}I
 \ \le B_a \le\
 C Z_a^4+C_{m,\sigma}N^{-2+\sigma}I .
\tag{15}
$$

这是二次型序。由 (11)，$B_a-P_N(Z_a)$ 的二次型绝对值受
$C_m(1+\beta^{2m})(N^{-1}|Z_a|^3+N^{-2}I)$
控制。对 $P_N$ 中的二次项和此处的三次项，分别用任意小常数乘 $Z_a^4$ 吸收，余项为 $O_{m,\sigma}(N^{-2+\sigma})$，即得 (15)。这里保留了三次幂因子，若只估整个算符差为 $O(N^{-1+\sigma})$，同一论证只能直接传播到 $N^{1-\epsilon}$。

还需把 (8)、(9) 的谱集中从 $\Psi_t$ 传到 $v_t$。对 $\mathcal G_T$ 中的 $p$，$\|X\|$ 在固定有界区间内。$\chi(X)$ 在此区间可被次数至多 $\lfloor N^{1/4}\rfloor$ 的多项式以 $O(N^{-\infty})$ 的误差逼近。为验证，先把 $\chi$ 的 Fourier 反演截到 $|\xi|\le c N^{1/4}$。因未缩放的 $\operatorname{sech}$ 为 Schwartz 函数且 $\beta=(\log N)^2$，尾积分小于任意固定逆幂。再把 $e^{i\xi X}$ 截至该次数，余项至多为 $(|\xi|\|X\|)^{n+1}/(n+1)!$，$n=\lfloor N^{1/4}\rfloor$，选固定的 $c>0$ 足够小即可。多项式范数为 $O(\sqrt\beta)$。由窄带作用，它对 $Z_a$ 的谱值移动至多 $8N^{-3/4}$。从而

$$
 \begin{aligned}
 \int_{\mathcal G_T}|\mathbf1_{\{Z_1<1/2\}}v_t|_{\mathcal H}^2\,dp
   &=O(N^{-\infty})\quad(0\le t\le t_*),\\
 \int_{\mathcal G_T}|\mathbf1_{\{|Z_2|>2N^{-1/2+\theta}\}}v_t|_{\mathcal H}^2\,dp
   &=O(N^{-\infty})\quad(0\le t\le T).
 \end{aligned}
\tag{16}
$$

两个谱投影分别估计，没有作联合谱假设。取 $\sigma=\epsilon/4$，$\theta=\epsilon/16$，则 (15)、(16) 给出

$$
 \int_{\mathcal G_T}\langle v_t,(B_1-B_2)v_t\rangle\,dp
 \ge\left(\frac{\mathbf1_{[0,t_*]}(t)}{32}
      -C_{m,\epsilon}N^{-2+\epsilon/4}\right)
       \int |v_t|_{\mathcal H}^2\,dp-O(N^{-\infty}).
\tag{17}
$$

用 (4) 和 $\|\chi\|_\infty\le\sqrt{\beta/2}$ 即可把右边的平方积分写到全空间。

### 传播至多项式时间

取 $a=t_*/128$，
$u(t)=-a+\min(t,t_*)/64$，则 $u(t)=a$ 对 $t\ge t_*$ 成立。把 (14)、(17) 代入 (12)，利用 $\int |v_t|_{\mathcal H}^2\le2\beta L(t)$，得到对任意给定 $B>0$，

$$
 L'(t)\le C_{B,\epsilon} \beta N^{-2+\epsilon/4}L(t)
                +O_{B,\epsilon}(N^{-B}) .
\tag{18}
$$

在为此误差选择 $m$ 后，所有常数都允许依赖于 $m$，$L$ 本身不依赖于它。起始时 $u(0)=-a$。在 $Y\ge-a/2$ 上 $F(Y+aI)\le e^{-\beta a}I$，而 $Y<-a/2$ 的初始质量由 (5) 证明中的任意固定阶 $Y_0$ 迹矩给出 $O(N^{-\infty})$。所以 $L(0)=O(N^{-\infty})$。因为 $\beta N^{-2+\epsilon/4}T=o(1)$，积分 (18) 得 $\sup_{0\le t\le T}L(t)=O(N^{-\infty})$。特别地，

$$
 \sup_{t_*\le t\le T}
 \int|\mathbf1_{\{Y\le a\}}\Psi_t|_{\mathcal H}^2\,dp=O(N^{-\infty}).
\tag{19}
$$

这里用到 $F(Y-aI)\ge I/2$ 于该谱区。$Y$ 始终是对偶变量 $p$ 给出的左乘算符，与 $H(J)$ 的能量投影是不同的对象。

## 回到带标记迹

给定确定的 $\|A\|\le1$，置 $B_A=A^\ast\otimes\overline{A^\ast}$。按归一化的矩阵内积和 Plancherel，

$$
 \mathbb E_J|\tau_0(AU_t(J))|^2
  =\int\langle\widehat g(p) B_A,\Psi_t(p)\rangle\,dp.
\tag{20}
$$

确实，回到实变量后，第一因子取迹为 $\tau_0(AU_t)$，第二因子取迹为其复共轭。将右边按 $Y\le a$ 和 $Y>a$ 分开。前一项由 (19) 和 Cauchy–Schwarz 控制。后一项的测试向量质量满足

$$
 \int |\mathbf1_{\{Y>a\}}\widehat g B_A|_{\mathcal H}^2\,dp
 \le\int |\widehat g(p)|^2\,\tau_0(\mathbf1_{\{Y_0(p)>a\}})\,dp
 =O(N^{-\infty}).
$$

这里只用 $\|B_A\|\le1$ 和初始的 $Y_0$ 迹矩。因 $\int |\Psi_t|_{\mathcal H}^2=1$，再次用 Cauchy–Schwarz 得到 (1)。

## 局部谱测度

取 [window.md](window.md) 中的固定偶集 $S$，$M=\binom N4$，超 Pfaffian $W_S$，概率论 Hermite 多项式 $h_p$ 和标准正态密度 $\phi$。$K$ 取固定 Schwartz 核，$K_\eta(x)=\eta^{-1}K(x/\eta)$。写

$$
 L_S(E,\eta)=\tau_+(\Gamma_S K_\eta(H-E)).
$$

对每个固定 $\zeta>0$，以下结论在所有 $E\in\mathbb R$、$\eta\ge N^{-5/2+\zeta}$ 上成立，误差的绝对上确界先于 $L^2(J)$ 范数，

$$
 \begin{aligned}
 L_S(E,\eta)&=M^{-p/2}W_S
       \int K_\eta(x-E)h_p(x)\phi(x)\,dx
       +O_{L^2}(N^{-2p-1}),&& |S|=4p,\\
 L_S(E,\eta)&=O_{L^2}(N^{-\infty}),&& |S|\equiv2\pmod4.
 \end{aligned}
\tag{21}
$$

证明时取 $0<\epsilon<\min(\zeta,1)$，用与 $H$ 对应的普通 Fourier 变量 $v$。在 $|v|\le b\sqrt N$ 直接用 [window.md (1)、(2)](window.md)，其误差可积。在 $b\sqrt N\le|v|\le N^{5/2-\epsilon}$ 用 (1)，此时物理时间为 $v/\sqrt N$。在余下部分用 $|\tau_+(\Gamma_S e^{ivH})|\le1$ 和
$|\widehat K(\eta v)|\le C_m(1+N^{-5/2+\zeta}|v|)^{-m}$。
由 $\zeta>\epsilon$ 取足够大的固定 $m$，尾积分小于任意给定逆幂。高斯比较项的尾部同样满足该界。积分三角不等式允许在 $E,\eta$ 上先取上确界。由于 (1) 对标记一致，传播区间上的误差也可同时覆盖任意预定多项式大小的标记族。

对硬窗口，$F_N$ 记正宇称经验谱的分布函数，$\Phi$ 为标准正态分布函数。由同一 Fourier 估计可得更细的分布函数展开，见下节。这里只指出 $S=\varnothing$ 的 (21) 直接给出局部律。取非负光滑紧支撑、积分一的核，$\eta_0=N^{-5/2+\zeta/2}$，在任意 $|I|\ge N^{-5/2+\zeta}$ 的区间两端先外扩或内缩 $\eta_0$ 再卷积，夹住区间指示函数。于是 $\rho_N(I)=\tau_+\mathbf1_I(H)$ 满足

$$
 \sup_{I:\,|I|\ge N^{-5/2+\zeta}}
 \frac{|\rho_N(I)-\int_I\phi(x)\,dx|}{|I|}
 =O_{L^2}(N^{-1}+N^{-\zeta/2}).
\tag{22}
$$

这里取核支撑于 $[-1,1]$。一般有符号坐标的平滑与硬窗之差也由两端被改动的正谱质量控制。这给出了能窗内的平均热化，不能直接推出所有精确本征向量的最坏误差。

## 累积分布的修正项

用 $\mu_j=\mathbb E\tau_+ H^j$ 记固定维数的退火矩，置

$$
 \kappa_4=\mu_4-3,\qquad \kappa_6=\mu_6-15\mu_4+30,\qquad
 R=\tau_+H^2-1=\frac1M\sum_\alpha(J_\alpha^2-1).
$$

这里 $N$ 充分大。设

$$
 p_N(x)=\phi(x)\left[
    1+\tfrac12R h_2(x)+\frac{\kappa_4}{24}h_4(x)
      +\frac{\kappa_6}{720}h_6(x)+\frac{\kappa_4^2}{1152}h_8(x)
 \right] .
$$

这是积分为一的有符号函数。对任意固定 $\zeta>0$，

$$
 \boxed{\quad
 \left\|\sup_y\left|F_N(y)-\int_{-\infty}^y p_N(x)\,dx\right|\right\|_{L^2(J)}
 \le C_\zeta N^{-5/2+\zeta}.
 \quad}
\tag{23}
$$

证明时可取 $0<\zeta<1/2$。先在 $|v|\le b\sqrt N$ 细化 [window.md](window.md) 的标量计算。其无插入连通展开给出

$$
 \log\mathbb E\,\tau_+e^{ivH}
 =-\tfrac12 v^2+\frac{\kappa_4}{24}(iv)^4+
           \frac{\kappa_6}{720}(iv)^6+O(N^{-3}|v|^8).
$$

确实，连通的 $l$ 弦项至多为 $l^{l-2}(C/N)^{l-1}(|v|^2/2)^l/l!$，故 $l\ge4$ 的和满足所写界。二、三弦系数由在零点比较 Taylor 系数得到，分别为 $O(N^{-1})$ 和 $O(N^{-2})$。缩小固定 $b$ 后可将所有高于二次的指数项的绝对值之和控制在 $v^2/4$ 内。因此重新取指数并保留到 $N^{-2}$ 后，误差为
$O(N^{-3}e^{-cv^2}(|v|^8+|v|^{10}+|v|^{12}))$。

一阶高斯投影为零。二阶投影只含重复四元组，等于

$$
 \frac12\sum_\alpha
   (\mathbb E\,\partial_\alpha^2\tau_+e^{ivH})(J_\alpha^2-1).
$$

对两个相同的指定插入，[window.md (7)–(9)](window.md) 中相位为一，故每个导数期望为
$M^{-1}(iv)^2 e^{-v^2/2}+O(M^{-1}N^{-1}e^{-cv^2}(|v|^4+|v|^6))$。利用正交性，二阶投影的主项是 $R(iv)^2 e^{-v^2/2}/2$，误差的平方均值范数为 $O(N^{-3}e^{-cv^2}(|v|^4+|v|^6))$。三阶及以上投影沿用该文余项求和，从 $r=3$ 开始，平方均值范数至多 $C N^{-3}|v|^3e^{-cv^2}$。这给出小频带的完整比较，

$$
 \int_{|v|\le b\sqrt N}
 \|\tau_+e^{ivH}-\widehat p_N(v)\|_{L^2(J)}
 \frac{dv}{|v|}\le C N^{-3}.
$$

取 $B=N^{5/2-\zeta}$，由 (1) 和高斯比较项的尾界，上式积分可延至 $|v|\le B$。最后用[分布函数平滑论证](curvature.md)的非负带限核。只需 $F_N$ 单调，比较函数原函数的 Lipschitz 常数可取 $\|p_N\|_\infty$，其 $L^2(J)$ 范数有界。撤去卷积的代价为 $O_{L^2}(1/B)$，即证 (23)。

同样，对非空固定偶集 $S$，在普通 Fourier 变量的低频部分用 [window.md (1)、(2)](window.md) 即得

$$
 \left\|\sup_{I\ \mathrm{区间}}
 \left|\tau_+(\Gamma_S\mathbf1_I(H))-
 \mathbf1_{|S|=4}\frac{J_S}{\sqrt M}\int_I x\phi(x)\,dx\right|\right\|_{L^2(J)}
 \le C_{S,\zeta}N^{-5/2+\zeta}.
\tag{24}
$$

当 $|S|\ne4$ 时约定省略含 $J_S$ 的整项。对 $|S|=4$，低频误差除以 $|v|$ 的积分为 $O(N^{-3})$；对其余四的倍数阶，首项至多为 $O_{L^2}(N^{-4})$ 乘可积的高斯多项式。对 $|S|\equiv2\bmod4$，在零点附近还需处理 $1/|v|$。由零点取值为零及 $\|\tau_+(\Gamma_S H e^{ivH})\|_{L^2(J)}\le1$，可在 $|v|\le e^{-N}$ 内用 $|v|$ 作界，余下用指数小估计。由 (1) 控制高频并作带限平滑后，撤去卷积时，有符号谱质量的总变差由正谱测度控制。根据 (23)，任意半宽 $a$ 的正谱质量同时至多为 $2a\|p_N\|_\infty$ 加两倍的分布函数误差。对平滑核按位移积分、处理两端就给出 (24)。这个误差主要来自分辨率，仍不足以分离一般相邻能级。
