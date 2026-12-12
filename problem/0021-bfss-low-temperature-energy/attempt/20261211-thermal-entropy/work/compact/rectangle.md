# 逐矩阵的矩形配分截断

固定 $m>0$ 和正紧逆温区间 $I$。使用九个完整 Hermitian 玻色矩阵 $X_i$，$\Pi_i=P_i/n$，频率一的振子实模质量为 $n$。每个矩阵的单粒子空间复化为 $M_n(\mathbb C)$，外代数仍用原相对费米子。对每一种玻色矩阵分别按
$$
 \operatorname{Sym}^\bullet(M_n)
   =\bigoplus_\mu S_\mu(\mathbb C^n)\otimes S_\mu(\overline{\mathbb C^n})
$$
分解。取 $k$ 为正整数，$K=kn$。记 $\mathscr P_k$ 为九个配分都满足 $\mu_1\le K$ 的投影。该投影与系统总色表示和一次荷 $\mathsf j_n$ 对易。用 $\mathscr P_k$ 压缩原环境 Hamiltonian 加 $l\mathsf j_n$ 到这一有限维空间，在像上取普通热压，记为 $F_n(k,l)$。则
$$
 \boxed{\ \lim_{l\to\infty}\limsup_{k\to\infty}\limsup_n
   \sup_{\beta\in I}|F_n(k,l)-p_n|=0 .\ }
\tag{1}
$$
更具体地，对任何固定 $l>0$，
$$
 \lim_{k\to\infty}\limsup_n
    \sup_{\beta\in I}(p_n-F_n(k,l))_+=0 .
\tag{2}
$$
逆方向直接由 Galerkin 变分上界和[一次荷热迹比较](../linear/result.md)给出，只多九个中心振子的 $O_{m,I}(n^{-2})$。这里的截断控制每个配分的**最长行**，比只截取总占据数 $\le O(n^2)$ 更强，后者容许集中到一个色行。本节不要求把截断后的带荷态投回同秩且同时保持矩形支撑。

## 有位置支撑的输入

给定误差 $\eta>0$。由[算符范数墙定理](../linear/radius.md)，可取随 $\eta$ 固定的 $L$，对一切大秩和 $\beta\in I$，在物理空间上有态 $\rho$ 满足
$$
 S(\rho)-\beta\langle H_{n,m}^{\rm amb}\rangle_\rho
        \ge n^2(p_n-\eta),\qquad
 \max_i\|X_i\|\le L .
\tag{3}
$$
这里已加完整中心。具体地，先用相对 Dirichlet Gibbs 态，再添中心实坐标 $\operatorname{Tr}X_i/\sqrt n$ 的紧支撑波包，取宽度 $1/\sqrt n$、能量 $O_m(1)$，扩大 $L$ 并在前一步平分误差即可。由 $\beta/2$ 的变分上界，$\langle H\rangle\le C_{m,I} n^2$，$\langle |X|^2+|\Pi|^2\rangle\le C_{m,I} n$，$\eta\le1$ 时常数无需随 $L$ 增大。

## 解析动量记录

在[动量记录](../linear/radius.md#动量记录)的构造中作两个更改。记录波函数取**不作外截断**的实高斯，$\epsilon=\delta/\sqrt n$。将标量截断改为解析的
$$
 f(x)=\mathbb E f_R(x+G),\quad G\sim N(0,1),\qquad B(x)=x-f(x).
$$
$f$ 为奇函数，$0\le f'\le1$，$|f(x)|\le\min(R,|x|)$。在 $|x|\le R/2$，$|B(x)|+|B'(x)|\le C e^{-c R^2}$。令 $Y=\Pi-M=f(\Pi)-Z$ 表示输出动量。$Z$ 的九个矩阵实 HS 坐标方差为 $\epsilon^2$，独立于原来的 $\Pi$。记录被取偏迹后所得的态记为 $\omega$。

说明[记录证明](../linear/clip.md)在新的参数下各项的界。下式中的 $u_R$ 使用 $R/8$ 的动量阈值，
$$
 u_R=R^2 n^{-1}\mathbb E\sum_i\operatorname{Tr}\mathbf1_{\{|\Pi_i|>R/8\}} .
$$
在 (3) 的输入上，固定 $L,\delta$，对充分大的 $R$ 及随后充分大的 $n$ 有
$$
 \begin{aligned}
  n^{-2}(\langle H^{\rm amb}\rangle_\omega-
                       \langle H^{\rm amb}\rangle_\rho)
     &\le C_{m,I}\delta^2+o_{R\to\infty}(1)+o_n(1),\\
  n^{-2}(S(\rho)-S(\omega))
     &\le C_{m,I}\delta^2\log(e/\delta)+o_{R\to\infty}(1)+o_n(1),\\
  n^{-2}\langle\mathsf j_n\rangle_\omega
     &\le C_{m,I}(\sqrt{u_R}+\delta^2)+o_{R\to\infty}(1)+o_n(1).
 \end{aligned}
\tag{4}
$$
$o_{R\to\infty}(1)$ 可依赖 $L,\delta$。逐项核对如下。

* 在 $\Pi_i$ 本征基下，$dB$ 除至少一端 $|\pi_a|>R/2$ 的项外，所有差商至多 $Ce^{-cR^2}$。因而[记录式 (3)–(7)](../linear/clip.md)及[动量式 (10)](../linear/radius.md)的微分预算只需在归一化后另加 $C_\delta e^{-cR^2}$。动能中 $f^2\le x^2$。位置均方增量和四次能扰动按[动量式 (9)–(11)](../linear/radius.md)，其中 $B(L)=0$，趋于零。Yukawa 期望不变。
* 在 $Y$ 的支撑上不再要求硬上界。系统 Casimir 仍至多 $C_m R^2 n^3$，因为 $\|Y_i\|\le R+\|Z_i\|$。原波函数的梯度项可先取 $Z$ 的二阶矩，记录梯度项由 $\mathbb E(\max\|Z_i\|)^4\le C\delta^4$ 和每个高斯线性函数的四阶矩与二阶矩平方同阶，至多将原梯度界乘 $C R^2$。
* 对 $Y_i$ 取 $Q_i=\mathbf1_{\{|Y_i|<R/4\}}$，$k_i=\operatorname{rank}(1-Q_i)$。在 $\max\|Z_i\|\le R/16$ 时，$\sum k_i$ 至多为定义 $u_R$ 的高谱计数。在 $|\Pi_i|>R/2$ 的两侧，$f(\Pi_i)$ 的谱分别在 $[3R/8,R]$ 及其负反射内。因而 $Q_i$ 与两侧投影的积的算符范数至多 $C\|Z_i\|/R$。例如对正侧 $P$，$Q_i P$ 解 Sylvester 方程，左右自伴谱间隔至少 $R/8$，用半群积分 $U=\int_0^\infty e^{u Y_{Q}}Q_i Z_iP\,e^{-u f(\Pi_i)_P}du$ 得此界。两侧各压一次并对 $\|Z_i\|^4$ 平均，低谱部分的 $B$ 可直接按 $Ce^{-c R^2}$ 估计。故[记录式 (9)](../linear/clip.md)的上界仍为 $C_m n^2(\delta^2+R^{-2})+C_\delta n^2e^{-cR^2}$。$\max\|Z_i\|>R/16$ 的概率对充分大固定 $R$ 指数小于一，且独立于原动量，给 $\mathbb E\sum k_i\le n u_R/R^2+o_n(n)$。用记录的 Schur 模及标签熵界即得 (4)。

在 $R=2^jR_0$，$1\le j\le J$ 中仍可选 $u_R\le C_m/J$。因此对固定 $l,\eta$，可先选小 $\delta$，再选大 $R_0,J$，使 (4) 的三个右端在乘上所需的 $1,\beta,\beta l$ 后合计少于 $\eta$。最大允许 $R$ 有固定上界。

## 两个矩阵的指数尾

对固定 $L,\delta,R$，存在 $A,c>0$，使对任一空间方向及 $D\ge A$ 有
$$
 \Pr_\omega\{\|X_i\|>D\}+
 \Pr_\omega\{\|\Pi'_i\|>D\}\le C e^{-c n D}.
\tag{5}
$$
$\Pi'=Y$。第二项直接由 $f(\Pi)$ 有界且有矩阵高斯尾得到。第一项需控制记录引起的位置传播。

令 $T=\pm vv^*$ 为 Hermitian 秩一单位矩阵。对任意 Hermitian $A_0$，$B(A_0+\mathrm i uT)$ 的非自伴部分 HS 范数在 $|u|\le1$ 时至多 $C_R|u|$，与维数无关。确实 $f'$ 的 Fourier 变换为常数倍的 $\sin(Rw)e^{-w^2/2}/w$，按
$$
 f(A)-f(0)I=\int \widehat {f'}(w)
              (e^{\mathrm i w A}-I)/(\mathrm i w)\,dw
$$
的相应 Fourier 归一化，指数的 Duhamel 微分界为 $|w|e^{|w|}\|T\|_2$。$B$ 的线性部分直接估计。此式为整函数延拓。

按[动量式 (9)](../linear/radius.md)，对位置分布可将记录视为高斯相位的混合，其中 $\xi$ 的每个实坐标方差为 $n/(4\delta^2)$。动量平移 $M$ 本身不改变位置分布。对位移 $\Pi_i\mapsto\Pi_i+\mathrm i u T$，指数乘子模方的 $\xi$ 期望至多 $\exp(C_{R,\delta} n u^2)$。原位置沿 $T$ 的支撑在 $[-L,L]$ 内。用[位置移线证明](../linear/radius.md#全部位置的严格支撑)和 $X=\mathrm i\nabla_\Pi/n$，得
$$
 \left\langle e^{2 n u\operatorname{Tr}(T X_i)}\right\rangle_\omega
    \le \exp(2 n |u| L+C_{R,\delta} n u^2).
$$
取固定 $0<u<1$，用球面网即得 (5)。如果 $R$ 随秩在上节的有限集合内选择，常数可取共同值。

## 从相干测量到最长行

频率一的每个完整矩阵振子按实正交模，用复相干变量 $z$，真空的 Husimi 概率密度为 $\pi^{-n^2}e^{-\|z\|_2^2}$。把 $z$ 看成复矩阵。其 Hermitian 实部和虚部分别乘 $\sqrt{2/n}$ 后的边缘分布正是 $X_i$ 和 $\Pi'_i$ 分布各卷积一个真空位置高斯，实坐标方差 $1/(2n)$。该恒等式由一维相干波函数在另一共轭参数上 Plancherel，再对实模张量化。故 (5) 给
$$
 \Pr_\omega^{\rm Hus}\{\|z\|_{\rm op}>D\sqrt n\}\le C e^{-c n D}
                       \qquad(D\ge A')
\tag{6}
$$
（改变常数）。这里不把位置动量算符视为可以联合测量。

设单矩阵事件 $\|z\|_{\rm op}>\sqrt{K/2}$ 的相干 POVM 效应为 $E_K$。它在 $U(n)\times U(n)$ 的独立左右酉下不变。对称代数分解无重，故每个 $\mu$ 空间上为标量。若 $\mu_1>K$，取左最高权向量，第一行 $n$ 个复模的总占据数恰为 $\mu_1$。该行测量的平方长度有形状 $n+\mu_1$、尺度一的 Gamma 分布，因固定次数的相干波函数为高斯乘齐次多项式，取极坐标即得。矩阵算符范数至少为第一行长度，故对 $K$ 充分大，$E_K$ 在这些配分上至少为 $1/2$。由 (6)，当 $k$ 充分大，
$$
 \operatorname{Tr}\omega(1-\mathscr P_k)\le C e^{-c_k n}.
\tag{7}
$$
这里下界只用代表向量，得到的效应不等式对全部相关态成立。

同样，以所有 $9n^2$ 个复模的总相干半径作径向矩，得到 $\langle(1+\mathcal N)^4\rangle_\omega\le C n^8$，$\mathcal N$ 为总占据数。确实在总次数 $d$ 上总半径平方的四阶矩为 $(9n^2+d)\cdots(9n^2+d+3)$，用 $\|z\|_2^2\le n\|z\|^2$ 和 (6) 积分。写 $H$ 为原环境算符。由逐坐标振子升降和有界 CAR，存在固定 $b$ 使
$$
 \|H\psi\|\le C_m n^b\|(1+\mathcal N)^2\psi\|.
$$
只需将有限个不超过四次的单项式按至多多项式个色指标逐项估计。$\mathscr P_k$ 与总占据数对易，故 $H$ 作用在 $\omega$ 或其投影纯化上的范数均为多项式阶。令 $a=\operatorname{Tr}\omega(1-\mathscr P_k)$，$\Psi$ 为纯化，未归一化投影前后能量差的绝对值至多 $\sqrt a(\|H\Psi\|+\|H\mathscr P_k\Psi\|)$，由 (7) 得 $o_n(n^2)$。一次荷罚项非负且与投影对易，未归一化时只减。按成败分块，失败支归一化后的占据数期望至多 $Cn^2/a$，熵损失至多二元熵 $h_2(a)$ 加 $C n^2a\log(e/a)$，也是 $o_n(n^2)$。归一化后将所得态代入 $F_n(k,l)$ 的变分式，在 (3)、(4) 两步损失外只添 $o_n(1)$ 的密度误差。由 $\eta$ 任意即得 (2)，进而得 (1)。
