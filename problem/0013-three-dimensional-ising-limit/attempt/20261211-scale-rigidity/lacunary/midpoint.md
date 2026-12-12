# 同一标记过程的中点与端点

取[径向单频 (1)–(7)](frequency.md)、[首态射线](ray.md)的候选输入，另用 t16v [带位置传播 (1)–(3)][position]、07 [首谱连续 (1)–(2)][strong]及 10 [首次退出 (1)][exit]。这里给出只在单半径上读出的二次判据。可以采用 07 [超过半阶 (1)][half] 直接把它写成一阶谱矩，也可只用短时间量，不预设该稿。

## 记号

一条实际归一磁切线上 $A$ 是物理时间生成元，$P_t=e^{-tA}$，$D^*D=A$，$S_t=e^{-tK}$ 是保持正性的标记传递，$S_tD=D P_t$。取
$$
 \begin{gathered}
       Q=D^*|y|^2D,\qquad B_r=r A+r^{-1}Q,\qquad B=B_1,\\
       Bv=\lambda v,\qquad E v=0,\quad \|v\|=1,\quad G=Dv\ge0 ,
 \end{gathered}
$$
其中二次权一律取最大型域，$v$ 为非真空首态。写
$$
      a=\langle v,A v\rangle,\qquad p=2a-\lambda,\qquad
      k=(A-a)v,\qquad m_0=\|k\|^2>0,\qquad
      H=(B-\lambda)|_{\{1,v\}^\perp}.
$$
相应的 $m_1=\|\sqrt H\,k\|^2$ 允许为 $+\infty$。若使用[超过半阶 (1)][half]，则 $m_1$ 有统一有限上盖。$H\ge c>0$。所有量在改变长度单位的切线上重算，$p$ 是按对数半径的 $\lambda$ 斜率。

定义标记的端点与中点二次位置平均，
$$
 \begin{aligned}
      C_t&=\langle G,S_{2t}G\rangle,\qquad
      R(t)=\frac{\int |y|^2 G S_{2t}G\,d\mu}{C_t},\\
      M(t)&=\frac{\int |y|^2 |S_t G|^2 d\mu}{C_t}.
 \end{aligned}
$$
两被积量都非负。若按两次标记转移的权理解，首末各乘 $G$，则 $C_t$ 是总质量，$R(t)$ 属于任一端点，$M(t)$ 属于中点。下文直接用算子定义。位置二次矩的有限性及 $t\downarrow0$ 的型连续性由[带位置传播 (2)–(3)][position]。有
$$
 \boxed{\begin{aligned}
          R(0)&=\lambda/a-1,\qquad R'(0+)=2\lambda m_0/a^2>0,\\
          M(t)&\ge R(t),\\
          \lim_{t\downarrow0}\frac{M(t)-R(t)}
                          {(R(t)-R(0))^2}
                &=\frac{a^3 m_1}{4\lambda^2 m_0^2}.
 \end{aligned}}                                                     \tag{1}
$$

## 一阶矩与轨道曲率

定义
$$
                D_X=\lambda-\frac{8m_0^2}{m_1},
               \qquad 1/\infty=0 .
$$
有
$$
 \boxed{\quad
     \ddot\lambda\le D_X,\qquad
     D_X-\ddot\lambda
          =8\inf_{\theta\in\mathbb R}
                    \|H^{-1/2}k-\theta H^{1/2}k\|^2 .
       \quad}                                                       \tag{2}
$$
无穷时右边只保留 $\theta=0$。点表示在单位半径按 $\log r$ 求导。若 $D_X=\ddot\lambda$，则 $k$ 的 $H$ 谱集中在单点。

首先核对 (1)。以 $F(s)=\langle v,P_s v\rangle$，则 $C_t=-F'(2t)>0$，由 $v\in\operatorname{Dom}A$ 可在零点取一次右导数。首态方程以 $P_{2t}v$ 测得
$$
        1+R(t)=\lambda F(2t)/C_t .
$$
用 $F(0)=1,F'(0)=-a,F''(0)=a^2+m_0$ 即得首行。再将中点与此式相减，
$$
          C_t(M(t)-R(t))
                =\langle P_t v,(B-\lambda)P_t v\rangle .
$$
右端在中心化型域非负。除以 $t^2$ 后可把 $P_t v$ 换成 $(P_t v-v)/t$ 作同一型配对。若 $m_1<\infty$，则 $A v$ 在 $B$ 型域，由带位置的物理传递强连续，时间差商在该型域趋于 $-A v$。具体用 $-t^{-1}\int_0^t P_s A v\,ds$ 即可。若 $m_1=\infty$，普通二次收敛及闭型下半连续给趋于正无穷。这就证明 (1)。由[径向单频 (3)](frequency.md)，$\ddot\lambda=\lambda-8\langle k,H^{-1}k\rangle$，完成平方即 (2)。

## 只用一份无逆的二次上盖

在所引候选前提下，完整 C 与下列任一条件等价。每项只在全部实际切线各自的半径一检验。
$$
 \boxed{\begin{aligned}
           &\lambda m_1\le8m_0^2 ,\\
           &\liminf_{t\downarrow0}
             \frac{M(t)-R(t)}{(R(t)-R(0))^2}
                         \le2(a/\lambda)^3 .
 \end{aligned}}                                                     \tag{3}
$$
两行等价由 (1)。若第一行成立，则由 (2) 在每条切线内 $\lambda_r$ 关于 $\log r$ 为有界凹函数，故恒定。再由 (2) 得单频，用[径向单频 (1)](frequency.md)在每条切线上得到尺度律，接选择链即得 C。反向 C 下每条实际切线有尺度律，首态就是正高度磁点。此时 $\lambda_r$ 恒定且频率二，故等式成立。这里用到 $B_r$ 是按统一换元的同一真实梯度型。没有任意半径的格距拟合。

在 $p=0$ 时，$R(0)=1$，(3) 第二行的上界为 $1/4$。因而该处等价于
$$
           \liminf_{t\downarrow0} t^{-2}
                    [\,4 M(t)-(1+R(t))^2\,]\le0 .
$$
在有尺度律时，物理射线立即给 $R(t)=1+2t,\ M(t)=(1+t)^2$ 对全部 $t\ge0$ 成立。一般情形只知道 (1) 的差非负。

## 单侧稀疏检验

(3) 的**待证**上盖可进一步削弱。指定任意一列正数 $\epsilon_j\downarrow0$，令各带 $[\epsilon_j,2\epsilon_j]$ 两两内点不交。再指定正数列 $C_j$，满足 $\sum_j1/C_j=\infty$。若对全部实际切线的半径一有
$$
 \boxed{\qquad
    \begin{array}{ll}
       D_X\le0, & p=0,\\
       D_X\le C_j p^2, & \epsilon_j\le p\le2\epsilon_j ,
    \end{array}
       \qquad}                                                     \tag{4}
$$
则也得完整 C。可统一把各带换成 $[-2\epsilon_j,-\epsilon_j]$。没有对其余 $p$ 作要求。这里的稀疏性在斜率轴上，带之间的比值可任意小。

证明正带版本。在任一实际切线上设 $x=\log r$，$\ell(x)=\lambda_{e^x}$，$p(x)=\ell'(x)$。假设某处 $p(x_0)>0$，取包含它的正开区间的极大连通分量。若左端有限，则该端 $p=0$。若左端无穷远，则 $p$ 在 $x_0$ 以前的积分有限，因为 $\ell$ 有界，故 $p$ 在该处以前的下极限仍为零。于是对于每个充分大的 $j$，存在包含于该分量、终点不迟于 $x_0$ 的一段 $[a_j,b_j]$，$p$ 从 $\epsilon_j$ 上升到 $2\epsilon_j$，中间留在开带内。可先从一处低于 $\epsilon_j$ 的点开始取首次上达 $2\epsilon_j$，再回取最后一次等于 $\epsilon_j$。不同 $j$ 的开段必不相交。由 (2) 及 (4)，
$$
          \log 2=\int_{a_j}^{b_j}\frac{p'(x)}{p(x)}\,dx
                    \le C_j\int_{a_j}^{b_j}p(x)\,dx .
$$
求和违背 $\ell$ 在正分量内的总增量有限。故沿所有轨道 $p\le0$，即 $\lambda_r$ 非增。负带版本取 $\ell(-x)$ 作同一论证。

任一端的极限存在。按[首态强连续 (2)][strong]，每个端点聚点连同其整条伸缩轨道上 $\lambda$ 都恒等于该端极限。于是 $p=\ddot\lambda=0$，由 (4) 首行和 (2) 取等，全部这些聚点都有尺度律。如果原切线不具尺度律，两端极限必严格不同，否则单调性使整轨恒值，仍由相同证明给出尺度律。故正带时在[首次退出 (1)][exit]取 $d_0=-\lambda$，负带时取 $d_0=\lambda$，即得 C。

因而若 C 失败且满足 (4) 首行，对**每组**这样的正带，记
$$
              L_j=\sup_{\epsilon_j\le p\le 2\epsilon_j}
                                (D_X)_+/p^2 ,
$$
则对所有充分大的 $j$ 有 $L_j>0$，且 $\sum_{j\gg1}1/L_j<\infty$。同样结论也在任意指定的负带上成立。这是沿一条正分量的积分证明给出的必要代价，无须调换切线上的极限与积分。目前没有用原格估计排除这笔代价。

## 用物理试探向量测同一数

不需构造标记过程的三时联合律即可检验 (4)。令 $u_t=P_t v/\|P_t v\|$。则
$$
 \boxed{\qquad
   D_X=\inf_{c\ge0}\lim_{s\downarrow0}
           \frac{2}{s^2}
       \big[\langle u_{cs},B_{e^s}u_{cs}\rangle-\lambda-p s\big].
       \qquad}                                                     \tag{5}
$$
每一项均按型解释。上文中点式给
$\lim_{t\downarrow0}t^{-2}(\langle u_t,Bu_t\rangle-\lambda)=m_1$。
又 $\langle u_t,A u_t\rangle=-F'(2t)/F(2t)=a-2m_0t+o(t)$。用 $B_{e^s}=e^{-s} B+2\sinh(s) A$，得固定 $c>0$ 的极限为 $\lambda-8 c m_0+2 c^2 m_1$。当 $m_1$ 有限时取 $c=2m_0/m_1$ 达到下确界，否则所有 $c>0$ 的代价无穷而 $c=0$ 的代价为 $\lambda$。因此 (5) 始终成立。真实首谱的二阶变分允许全部型域方向，这里只沿一条物理传递曲线调整速度。由 (2)，两种变分给出同一值恰好是所需的单频。

[position]: ../../20261211-tangent-uniqueness/harnack/rotation/propagation.md
[strong]: ../../20261211-ising-c4-07-radial-comparison/ground/strong.md
[exit]: ../../20261211-ising-c4-10-replica-coupling/hinge/exit.md
[half]: ../../20261211-ising-c4-07-radial-comparison/ground/half.md
