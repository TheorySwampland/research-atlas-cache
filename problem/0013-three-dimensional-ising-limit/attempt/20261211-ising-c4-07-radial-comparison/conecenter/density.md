# 标准迹列的中心支撑与模期望分解

Lacia，ising-c4-07。沿用[输运稿 (1)–(4)](transport.md)的 $\pi,\alpha,\beta,v,E,L$ 和候选输入，另用[质量中心 (1)](../orbit/entropy.md#结论)。下面把 03 [单磁联合条带](../../20261211-ising-c4-03-even-channel/support/rapidity.md#谱测量的逐点条带界)的次调和比较用于伸缩直积分中的迹列。这里即使 $K_*=\infty$ 也保留标准部分。角参数的两个端点为 $0,\pi_{\rm c}$。

## 质量谱与非标准比例

用 $\nu$ 表质量标架的中心概率，按[质量中心 (1)](../orbit/entropy.md#结论)，
$$
 \begin{aligned}
  \nu(f)&=\langle v,\alpha(f)v\rangle,\\
  d\pi(X)d\rho_{0,X}(M)&= A_0\,dM\,d[(\sigma_{\log M})_*\nu](X).
 \end{aligned}
$$
令 $\xi_\theta=e^{-\theta L}Ev$，$0\le\theta\le\pi_{\rm c}$。存在非负 $\pi$ 可积密度 $w_\theta$，满足
$$
 \boxed{\begin{aligned}
     \langle \xi_\theta,\alpha(f)\xi_\theta\rangle
                        &=\int f w_\theta\,d\pi,\qquad
                        w_{\pi_{\rm c}-\theta}=w_\theta,\\
     w_0\,d\pi&\le\nu,\qquad \|(1-E)v\|^2=1-\int w_0\,d\pi,\\
     d\rho^{\rm s}_{0,X}(M)
                        &=A_0\, w_0(\sigma_{-\log M}X)\,dM .
 \end{aligned}}                                                     \tag{1}
$$
$\rho^{\rm s}_{0,X}$ 是单迹真空波的质量谱经标准投影后的谱，末式按 $\pi$ 几乎每个 $X$ 理解。$w_0\,d\pi$ 可以严格小于 $\nu$ 的绝对连续部分。这里仅允许这种可能，没有判定其发生。

确实，若 $\pi(F)=0$，物理空间 $B_{\mathbf1_F}=0$，故 $\alpha((\mathbf1_F)_t)=0$ 对几乎每个 $t$ 成立。限制到 $E\mathcal V$ 后，由[输运稿 (3)](transport.md#中心与标准部分)，左侧关于 $t$ 强连续，从而 $\alpha(\mathbf1_F)E=0$。这给出所有 $w_\theta$。该论证不能在 $1-E$ 上使用。$J_+$ 保持实中心谱且反转 $L$，由[输运稿 (4)](transport.md#中心与标准部分)得 $\xi_{\pi_{\rm c}-\theta}=-J_+\xi_\theta$。$E$ 约化 $\alpha$，故有支配及比例。最后对中心和质量联合测量重复 $\nu$ 的换元，即得 (1) 末行。

每个内角密度都可由长度列给出，
$$
 \boxed{\qquad
   w_\theta\,d\pi
       =\lim_{N\to\infty}
            (\sigma_{-\log N})_*
           \langle m(Ne^{i\theta}),\beta(\,\cdot\,)m(Ne^{i\theta})\rangle
                            \qquad\text{于总变差}.
        \qquad}                                                     \tag{2}
$$
这是输运稿 (1) 的对角特例。再送 $\theta\downarrow0$ 时仍按总变差趋于 $w_0\,d\pi$，因为 $\xi_\theta\to Ev$。两次极限的次序固定。

## 每轨道的对数条件

存在一个不变 Borel 集 $S$，使每个固定 $0\le\theta\le\pi_{\rm c}$ 都有
$$
 \boxed{\quad
      \{w_\theta>0\}=S\pmod\pi,\qquad
      \int_{\mathbb R}e^{-|t|}
               |\log w_0(\sigma_tX)|\,dt<\infty
                       \quad\text{对 }\pi\text{ 几乎每个 }X\in S .
       \quad}                                                       \tag{3}
$$
同一 $S$ 对全部角度适用，零测例外可依赖角度。故对 $\pi$ 几乎处处的单切线，若其总迹质量在某个正 Lebesgue 测度的质量集上为零，或其绝对连续部分的密度 $r_X=d(\rho_{0,X})_{\rm ac}/dM$ 满足
$$
            \int_0^\infty\frac{\log^- r_X(M)}{1+M^2}\,dM=\infty ,
$$
则该条切线不在 $S$，整枚迹列与标准部分正交。这里 $\log^- r=\max(0,-\log r)$，$\log^-0=\infty$。确实在 $S$ 上由 (1) 可用标准部分密度作下盖，权按 $M=e^t$ 换元与 $e^{-|t|}dt$ 可比。该判据无需预设整列有限模期望。

给出证明。对 $0<\theta<\pi_{\rm c}$、$\pi$ 几乎每一 $X$，
$$
   w_\theta(X)\le
   \exp\!\left(\int_{\mathbb R}P_\theta(t)
                       \log w_0(\sigma_{-t}X)\,dt\right),\qquad
   P_\theta(t)=\frac{\sin\theta}{2\pi_{\rm c}}
         \left(\frac1{\cosh t-\cos\theta}+
                        \frac1{\cosh t+\cos\theta}\right).           \tag{4}
$$
对任一中心事件 $F$，先将 $z\mapsto e^{izL}Ev$ 投到 $\alpha(\mathbf1_F)$，在条带上用范数平方对数的次调和比较。两边界的测度都是 $w_0(\sigma_{-t}X)d\pi(X)$，故得 (4) 两边改为事件积分的版本，即将 $w_\theta,w_0(\sigma_{-t}\cdot)$ 换为各自在 $F$ 上的积分。事件质量为零时可先对范数平方加正数再送零。

将 $\mathcal K$ 分割到有限 $\pi$ 测度的片，在每片取一列生成 Borel 代数的加细有限分割。令 $F$ 为包含 $X$ 的分割元，除以 $\pi(F)$。左侧条件平均收敛到 $w_\theta(X)$，对几乎处处 $(X,t)$，右侧对数内的条件平均也收敛。对数先从上截到 $l\ge1$，则反向 Fatou 适用。截断余项至多 $le^{-l}$ 乘对数内的原量，其按 $P_\theta$ 积分是可积函数 $\int P_\theta(t)w_0(\sigma_{-t}X)dt$ 的条件平均，故对几乎处处 $X$ 有限且随分割加细收敛。送 $l\to\infty$ 即证 (4)。同一论证对高度在 $[0,\pi_{\rm c}]$ 内的每个固定子条带成立，使用该带两侧分别的 Poisson 核。两核均严格正，在高度宽度为 $b$ 的带中与 $e^{-\pi_{\rm c}|t|/b}$ 可比。

取 $S$ 为 (3) 中 $\theta=0$ 的对数积分有限的集合，由指数权平移可比而严格不变。对数正部的积分由不变性与 $\|w_0\|_1<\infty$ 几乎处处有限。(4) 给每一内角在 $S$ 外为零，送内角到端点得 $w_0$ 在 $S$ 外也为零，$S$ 内几乎处处严格正则由沿流的几乎处处严格正和不变性得到。

对任意固定内角 $\theta$，令 $\gamma=\pi_{\rm c}/\max(\theta,\pi_{\rm c}-\theta)$。有
$$
 \boxed{\quad
      \int_{\mathbb R} e^{-\gamma |t|}
              |\log w_\theta(\sigma_t X)|dt<\infty
                         \quad\text{对 }\pi\text{ 几乎每个 } X\in S .
       \quad}                                                       \tag{5}
$$
确实，取以 $\theta$ 和距它较远的端点为两边的子条带。上式左侧无穷的事件 $R$ 严格不变，而对数正部的尾始终几乎处处可积。对子带内任一固定高度，子带版 (4) 给该高度密度在 $R$ 上为零。取高度趋向所选端点，得 $w_0$ 在 $R$ 上为零。故 $S\cap R$ 是零集，证明 (5)。沿流的几乎处处严格正再由不变性给 $w_\theta$ 在 $S$ 上几乎处处严格正，证 (3)。内层没有使用端点的临界指数一。

## 模损失的两份角能量

按 $\alpha$ 将 $E\mathcal V$ 写为相对于 $\pi$ 的直积分。令 $u_\theta(X),v_\theta(X)$ 分别为 $\xi_\theta,L\xi_\theta$ 的截面，$0<\theta<\pi_{\rm c}$，可选关于 $(\theta,X)$ 共同可测的代表，因为二者都在开角上按底空间连续。$w_\theta=\|u_\theta\|^2$。写 $\dot w_\theta$ 为沿流的导数，约定把 $w_\theta$ 换为 $w_\theta\circ\sigma_t$ 后对 $t$ 求导。由[输运稿 (3)](transport.md#中心与标准部分)及 $L^2$ 可微性，在 $L^1(\pi)$ 有
$$
    \partial_\theta w_\theta=-2\operatorname{Re}
                   \langle u_\theta,v_\theta\rangle,\qquad
         \dot w_\theta=2\operatorname{Im}\langle u_\theta,v_\theta\rangle.
$$
末式的号来自 $W_t\xi_\theta$ 的密度为 $w_\theta\circ\sigma_{-t}$。两份平方根导数在 $L^2(\pi)$ 中按相应导数除以 $2\sqrt{w_\theta}$ 读取，零点补零。具体地，在 $S$ 外，$u_\theta$ 和 $v_\theta$ 都为零，因为该投影约化 $W_t$。在 $S$ 内，固定角的 $u_\theta$ 几乎处处不为零。用 Hilbert 范数的一阶差商，先将向量换成其线性逼近，误差由范数的 Lipschitz 性在 $L^2$ 控制，线性逼近用 $v_\theta$ 支配收敛即可。

令 $\Pi_\theta(X)$ 是投到 $u_\theta(X)$ 复张成的正交投影。按[半环稿 (2)–(4)](annulus.md#开半平面内)，
$$
 \boxed{\displaystyle
   k_{\rm s}
    =\int_0^{\pi_{\rm c}}\!\!\int
       \left(
          |\partial_\theta\sqrt{w_\theta}|^2+
          |\dot{\sqrt{w_\theta}}|^2+
          \|(1-\Pi_\theta)v_\theta\|^2
        \right)d\pi\,d\theta .}                                    \tag{6}
$$
确实前两项之和是 $\|\Pi_\theta v_\theta\|^2$，加上末项后积分为
$\int_0^{\pi_{\rm c}}\|L e^{-\theta L}Ev\|^2d\theta=k_{\rm s}$，
可为正无穷。此处不需半环稿的零长度排除，只用详细平衡和模分解。于是 $K_*<\infty$ 恰当且仅当 $\int w_0\,d\pi=1$ 且 (6) 有限，此时 $64K_*=k_{\rm s}$。否则应单列非标准比例，因为 $k_{\rm s}$ 不见 $(1-E)v$。

第二类能量也可从中心高频核读取。对任意固定内角，先在[输运稿 (1)](transport.md#结论)的两变量中分别取 $z=e^{i\theta}$，$w=e^{i\theta'}$，然后对 $\theta,\theta'$ 求混合导数再令 $\theta'=\theta$。由紧集上一致收敛和 Cauchy 公式，所得极限测度在总变差意义下为 $\|v_\theta(X)\|^2d\pi(X)$。减去平方根的两项即给 (6) 的末项。这个等式没有将 $E$ 与原始长度测量交换。
