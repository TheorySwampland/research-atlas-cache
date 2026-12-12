# 盘心配对的同份数正权检验

Lacia，ising-12。模型固定三维最近邻单位键、精确临界、零场、无限体积自由态。采用[正权复制 (1)–(5)](volume.md)、02 [原格盘心 (1)–(6)](../../20261211-ising-c4-02-entropy/front/center.md)、[中线磁点 (1)–(3)](../../20261211-ising-c4-02-entropy/front/middle.md)、[半圆轨道的单盘等号](../../20261211-ising-c4-02-entropy/front/orbit.md#单盘等号)及其候选上游。目标是 Comparator C。主要结果为[同一份数的单侧判据 (6)–(9)](#只取同一个份数的逐阶单侧判据)，(3)–(5) 是近比值版本。这里只作归约，未取得所需的极限比较。

## 单个对数比

记 $G_R=G(Re_0)$，$\rho=TT^*$，$S=\sigma_0$ 为盘心对角乘法，$K_t=\rho/(t+\rho)$。以下的 $K_t$ 是矩阵，带 $X$ 下标的 $K_X$ 是连续磁二点。取实数 $u$，定义
$$
       F_R(u)=\frac1{G_R}\int_0^\infty
        \operatorname{tr}\big(K_{t e^{-u}} S K_{t e^u} S\big)\,dt .
$$
令 $j(v)=v/\sinh v$，$j(0)=1$。写 $\lambda_i$ 为 $\rho$ 的特征值，$S_{ij}$ 为同一基的矩阵元。取非负偶测度
$$
     d\mu_R=\frac1{G_R}\sum_{\lambda_i\lambda_j>0}
        \sqrt{\lambda_i\lambda_j}\,|S_{ij}|^2
              \delta_{\frac12\log(\lambda_i/\lambda_j)} .
$$
则
$$
   \boxed{\quad F_R(u)=\int j(u+v)d\mu_R(v),\qquad
       \mu_R(\mathbb R)=\Gamma_R,\qquad
       \int_{\mathbb R}F_R(u)du=\tfrac{\pi^2}2\Gamma_R .\quad}     \tag{1}
$$
确实两正特征值 $x,y$ 的乘子积分是 $ab\log(a/b)/(a-b)$，其中 $a=xe^u,b=ye^{-u}$，相等时按连续值。两者有一为零时原被积式为零。最后一式用 $\int j=\pi^2/2$，由正半轴展开 $1/\sinh v$ 按正奇数求和。

## 指数尾和近比值恢复

令 $1/2<\alpha\le\beta<3/4$ 为共同滑动幂。对任意 $0<a<(1-\beta)/(1+\beta)$ 有
$$
              \boxed{\quad
                    \sup_R\int e^{a|v|}\,d\mu_R(v)<\infty .
                    \quad}                                       \tag{2}
$$
为证取 $X=A_{\epsilon R}$，即 02 的偶子格盘心平均。由该稿 (5) 和其上的普通方差界，
$$
   \frac{\|\rho^{1/4}(S-X)\rho^{1/4}\|_{\rm HS}^2}{G_R}
          \le C\epsilon^{1-\beta}(1+|\log\epsilon|)^{1/2},\qquad
   \operatorname{tr}(\rho X^2)\le C\epsilon^{-2\beta}G_R .
$$
在 $|\tfrac12\log(x/y)|>L$ 上，$\sqrt{xy}\le e^{-L}(x+y)$。故 $\mu_R(|v|>L)$ 至多为第一项的两倍加 $4C e^{-L}\epsilon^{-2\beta}$。取 $\epsilon=e^{-L/(1+\beta)}$。若低于 $1/R$，直接取 $X=S$，第一项为零，第二项可用 $G_R^{-1}\le C R^{2\beta}$。若大于允许的固定 $c_0$，则 $L$ 有界，用 02 的 $\sup_R\Gamma_R<\infty$。因此尾至多为 $C(1+L)^{1/2}e^{-L(1-\beta)/(1+\beta)}$，即得 (2)。

取任意一列**互异**实数 $u_n\to0$。若 $F_R(u_n)$ 对每个 $n$ 有指定极限，则只有一份全轴极限函数。事实上 $j(z)$ 在 $|\Im z|<\pi$ 全纯，在每个内闭条带有 $C_b(1+|\Re z|)e^{-|\Re z|}$ 的上盖。由 (1)–(2)，$F_R$ 在每个内闭条带一致有界，在实轴上有共同的 $C_a e^{-a|u|}$ 上盖。任意子列可再抽局部一致收敛子列，恒等定理使极限唯一。由支配收敛，$\Gamma_R$ 的极限即为这份极限函数的积分乘 $2/\pi^2$。这里恢复使用所有固定的 $u_n$，未从单独 $u=0$ 的读数作推断。

## 参考极限以及相反方向

对 $1/2<d<3/4$，令 $\mu_d^*$ 为特征函数
$$
        \widehat\mu_d^*(s)=\operatorname{sech}(\pi s/2)^{2d}
$$
的概率测度，下文给出其正谱实现。令 $F_d^*(u)=\int j(u+v)d\mu_d^*(v)$。则有候选等价
$$
 \boxed{\quad
    \text{完整 C}\quad\Longleftrightarrow\quad
      \exists\,d\in(1/2,3/4)\quad
      \forall n,\qquad F_R(u_n)\longrightarrow F_d^*(u_n).
      \quad}                                                      \tag{3}
$$
右向左已由 (1)–(2) 及 02 的 $\liminf\Gamma_R\ge1$ 判据得到，因为 $F_d^*$ 在同一条带全纯，积分为 $\pi^2/2$。该方向实际上允许任何固定概率测度代替 $\mu_d^*$。

说明左向右。完整 C 下唯一实际切线有某个维数 $d$。先固定小窗宽 $\epsilon$，以 $A_{\epsilon R}$ 代 $S$ 定义 $\mu_{R,\epsilon}$。则对每个实数 $s$，
$$
    \widehat\mu_{R,\epsilon}(s)
       \longrightarrow
      \langle\Delta^{1/4}v_\epsilon,
                 \Delta^{is/2}\Delta^{1/4}v_\epsilon\rangle ,
                                                                    \tag{4}
$$
$\Delta$ 为实际增广盘的模算子，$v_\epsilon$ 是同一面窗的连续向量。为核验小特征值，取 02 [固定切线下的图收敛](../../20261211-ising-c4-02-entropy/glide/hemisphere.md#固定切线的反向)及[面窗收敛](../../20261211-ising-c4-02-entropy/front/center.md#固定面窗的图极限)。格上图第一块在 $i,j$ 槽是 $r=y/(x+y)$，其中 $x=\lambda_i,y=\lambda_j$，格面窗向量的系数为 $X_{ij}\sqrt{y/G_R}$。在 $\eta\le r\le1-\eta$ 作光滑截断，(4) 左侧由图第一块的连续函数 $((1-r)/r)^{(1+is)/2}$ 配该向量给出。零谱列本来不出现，双零槽无贡献。截去的误差为 $O_\epsilon(\sqrt\eta)$，因 $\sqrt{xy}\le C\sqrt\eta(x+y)$ 于两端。连续侧同样用 $\|\Delta^{1/2}v_\epsilon\|=\|v_\epsilon\|$，故去截断即得 (4)。由 (2) 证明中的去窗界及 Cauchy，$\widehat\mu_{R,\epsilon}-\widehat\mu_R$ 在 $s$ 上一致小，先取 $R$ 大再送 $\epsilon\downarrow0$。

由 02 [中线 (2)–(3)](../../20261211-ising-c4-02-entropy/front/middle.md#中线上的向量)，$\Delta^{1/4}v_\epsilon$ 在固定点趋于 $\phi=\Psi(i)/\sqrt{K_X(2)}$。确实该稿 $B=1$ 且条带收缩恒为 $\phi$，中线归一因子为正。由 02 [单盘等号](../../20261211-ising-c4-02-entropy/front/orbit.md#单盘等号)，在时间轴到正半轴的 Cayley 表示中，$\phi$ 是 $2^d e^{i\pi d/2}\Psi(i)$，$\Delta^{is/2}$ 使其沿伸缩变为 $2^d e^{i\pi d/2} e^{dy}\Psi(i e^y)$，$y=\pm\pi s$。内积为
$$
            2^{2d} e^{dy}(1+e^y)^{-2d}
                     =\operatorname{sech}(\pi s/2)^{2d}.
$$
同一正半轴表示只需 $K(r)=r^{-2d}$ 的轴 Gram 核，故给出 $\mu_d^*$ 的正谱实现。由 (2) 的紧性和 Fourier 唯一性，$\mu_R\Rightarrow\mu_d^*$，得 (3)。此处固定点上的增广盘图识别沿用 02 的候选输入。

## 每个比值只需一列确定整数对

用[正权复制 (1)–(4)](volume.md)的 $L_{kl},k(t),\kappa,C,D$。取 $h=1/\log(2+R)$，$t_j=e^{-jh}$，$J=\{j:e^{-DR}\le t_j\le e^{-\kappa R/2}\}$。对每个固定 $u$，有
$$
  \boxed{\qquad
  F_R(u)=\frac{1-e^{-h}}{G_R}\sum_{j\in J}
     t_j L_{k(t_j e^{-u}),k(t_j e^u)}(S)+o(1).
       \qquad}                                                    \tag{5}
$$
原积分的被积式非负且随 $t$ 非增，在 $[t_{j+1},t_j]$ 上至多是右端值的 $e^{2h}$ 倍，由各 $K$ 的算子序及 $\operatorname{tr}(A S B S)$ 对两份正算子的单调性。故求积相对误差 $O(h)$，(1) 给 $F_R$ 一致有界。

大 $t$ 端用 $\|K_t\|_{\rm HS}\le t^{-1}e^{-\kappa R/2}$，小 $t$ 端用 $\|K_t\|_{\rm HS}^2\le t^{-1/2}e^{CR}$，故删带误差为 $O_u(e^{-bR})/G_R$，某个 $b>0$。带内用 $\sqrt t\|K_{t e^{\pm u}}\|_{\rm HS}\le e^{|u|/2}$ 和正权复制 (3) 的 $O_u(t^{1/4})$ 取整界，几何求和仍为指数小除以 $G_R$。即得 (5)。

每张表只有 $O(R\log(2+R))$ 对。两份阶数均指数大，但较大者除以较小者至多 $e^{2|u|}+o(1)$，因为 $\operatorname{tr}K_{t e^{-|u|}}\le e^{2|u|}\operatorname{tr}K_{t e^{|u|}}$，且保留带上两个迹都一致趋于无穷。故对任一预先指定的 $\eta>0$，可把全部 $u_n$ 选在 $0<2|u_n|<\log(1+\eta/2)$，只比较份数比不超过 $1+\eta$ 的正权交叠，保留 (3) 的完整量词。

**边界。** 这里的正权来自外记录 Gram 行列式和投影平方。积分收敛、取整、近比值恢复不提供 (3) 所需的原格极限值。式 (3) 未把 $n$ 随 $R$ 增长，也不以某一固定份数的单张表取代全部半径。

## 只取同一个份数的逐阶单侧判据

式 (3) 的等式可以换成逐阶**下极限**。定义 $a_n=4^{-n}\binom{2n}n$，对整数 $n\ge0$，置
$$
 \begin{aligned}
     M_{n,R}&=\frac1{G_R}\int_0^\infty
      \operatorname{tr}\!\left[K_t(I-2K_t)^{2n} S K_t S\right]dt,\\
     m_n(v)&=\frac12\int_{-1}^1
                     \frac{r^{2n}}{\cosh v+r\sinh v}\,dr,\qquad
     M_n^*(d)=\int m_n(v)\,d\mu_d^*(v).
 \end{aligned}
$$
所有被积式非负。特别 $K_t(I-2K_t)^{2n}$ 为正半定，不用 $I-2K_t$ 本身有符号。有
$$
  \boxed{\quad
       M_{n,R}=\int m_n(v)d\mu_R(v),\qquad
       \Gamma_R=\frac2\pi\sum_{n\ge0}a_n M_{n,R}.
       \quad}                                                       \tag{6}
$$
第一式对每对正谱值 $x,y$ 令 $r=(t-x)/(t+x)$，则
$$
    \frac1{\sqrt{xy}}\frac{x}{x+t}\frac y{y+t}\,dt
      =\frac{dr}{2(\cosh v+r\sinh v)},\qquad
                                       v=\tfrac12\log(x/y).
$$
第二式用 $\sum a_n r^{2n}=(1-r^2)^{-1/2}$ 和正项换序，对每个 $v$，
$$
   \sum_{n\ge0}a_n m_n(v)
         =\frac12\int_0^\pi\frac{d\theta}
                                    {\cosh v+\cos\theta\sinh v}
         =\frac\pi2 .
$$
末式以 $\tan(\theta/2)$ 代换即可。还可从 (1) 检查，置 $z=\tanh u$，在 $F_R(u)$ 中把原来的 $t e^u$ 改名为 $t$ 得
$$
     \cosh(u)F_R(u)=\sum_{n\ge0} z^{2n}M_{n,R}.                    \tag{7}
$$
因为另一份核连同 Jacobian 和 $\cosh u$ 变为
$K_t(I-z(I-2K_t))^{-1}$，奇次项由 $F_R(u)$ 的偶性消去。$|z|<1$ 时可按几何级数绝对积分。

由 (6)，在上述候选输入下
$$
  \boxed{\quad
     \text{完整 C}\quad\Longleftrightarrow\quad
       \exists\,d\in(1/2,3/4)\quad\forall n\ge0,\quad
            \liminf_{R\to\infty} M_{n,R}\ge M_n^*(d).
        \quad}                                                     \tag{8}
$$
确实 $\sum a_n M_n^*(d)=\pi/2$。正项 Fatou 即给 $\liminf\Gamma_R\ge1$，不需要各阶误差一致。反向用 (4) 后的弱收敛和 $0\le m_n(v)\le m_0(v)=j(v)\le1$ 的连续性，每项都有极限等号。此处 $d$ 必须在取各阶下盖之前选定。若只求充分性，仍可把 $\mu_d^*$ 换成任一预先固定的概率测度。

原格非负级数还可一致截断。对任意 $0<a<(1-\beta)/(1+\beta)$，
$$
              \sup_R\sum_{n>N}a_n M_{n,R}\le C_a N^{-a/2}
                          \qquad(N\ge1).
$$
由定义 $m_n(v)\le e^{|v|}/(2n+1)$，另一上盖为 $j(v)\le C(1+|v|)e^{-|v|}$。取两上盖的加权几何平均，第一权重为 $(1+a)/2$。以 (2) 略大于 $a$ 的指数支付 $(1+|v|)e^{a|v|}$，得到 $M_{n,R}\le C_a (1+n)^{-(1+a)/2}$。再用 $a_n\le C(1+n)^{-1/2}$ 即得。

每个固定 $n$ 只须[正权复制 (2)](volume.md)中的**同一个**确定外记录份数。具体地，沿用 (5) 的网格，$k_j=k(t_j)$，则
$$
 \boxed{\quad
  M_{n,R}=\frac{1-e^{-h}}{G_R}\sum_{j\in J} t_j
      \big\|P_{k_j}^{1/2}(I-2P_{k_j})^n S P_{k_j}^{1/2}\big\|_{\rm HS}^2
                         +o_n(1) .
       \quad}                                                      \tag{9}
$$
为证，令 $f_n(p)=p(1-2p)^{2n}$。在 $[0,1]$ 上有 $0\le f_n(p)\le p$，$|f'_n(p)|\le1+4n$。两端截断误差由 (5) 取 $u=0$ 支配。对每对谱值，$p(t)=x/(x+t)$ 满足 $|\partial_{\log t}p|\le p$，故内段乘子 $f_n(p(t)) y/(y+t)$ 的对数时间导数的绝对值至多 $(2+4n)p(t)y/(y+t)$。逐段积分，网格误差由 $O_n(h) F_R(0)$ 支付。带内 $K_{t_j},P_{k_j}$ 对易，在同一基上用 $f_n$ 的 Lipschitz 界，再按 (5) 的 Hilbert–Schmidt 估计直接取整，误差仍指数小除以 $G_R$。最后用迹的循环性得到 (9)。

这里 $P_k$ 是投影的**平均**。式 (9) 中的两个矩阵平方根也可完全去掉。取 $C,D,C_1,\ldots,C_n$ 相互独立且全按同一份 $\mathbb P_k$ 抽样，令 $R_B=I-2\Pi_B$ 为正交反射，则
$$
  \begin{aligned}
  &\big\|P_k^{1/2}(I-2P_k)^n S P_k^{1/2}\big\|_{\rm HS}^2\\
   &\qquad =
     E_{C,D}\left\|
       E_{C_1,\ldots,C_n}\left[
           \Pi_C R_{C_1}\cdots R_{C_n} S \Pi_D\right]
                \right\|_{\rm HS}^2 .
  \end{aligned}
$$
独立性使内层平均给出 $(I-2P_k)^n$，再按 (1) 的投影平方计算。不能直接将同一份投影重复代入，因为 $(I-2\Pi_C)^2=I$ 会丢掉全部阶数信息。也不能把内层平均移到平方外。式 (8)–(9) 给同份数的正量检验，未从原格得到这些逐阶下盖。

## 各阶仍有部分迹序

逐阶量也容许[多镜下盖 (1)–(4)](mirror.md)的原格比较。对任意有限区域 $D$、其中实对角读数 $A$，以 $\mathcal Q_{n,D}(A)$ 表 $M_{n,R}$ 的定义中**去掉** $1/G_R$ 并把 $S$ 换成 $A$、$\rho$ 换成 $\rho_D$ 的二次型。由 (6) 的换元，单对谱值权恰为
$$
       \int_{-1}^1\! \frac{r^{2n}xy}{(1+r)x+(1-r)y}\,dr .
$$
设 $d_{D,u}$ 如多镜稿 (2) 前的矩阵极小化，$u=(1+r)/(1-r)$。则
$$
      \mathcal Q_{n,D}(A)=
           \int_{-1}^1\frac{r^{2n}}{1+r}d_{D,u}(A)\,dr,
     \qquad 0\le\mathcal Q_{n,J}(A)\le\mathcal Q_{n,D}(A)
                   \le\frac{E[A^2]}{2n+1}\quad(D\subset J).        \tag{10}
$$
中间用极小化域的包含，末项用加权调和平均不超过算术平均后把 $r$ 和 $-r$ 合并。零谱按原式取零。故[多镜稿 (3)–(4)](mirror.md#多镜的严格改进)的优化对每个 $n$ 都成立，只要将镜面二次型改成对应半面上的 $\mathcal Q_{n,J}$，把普通方差项改成 $E[A^2]/(2n+1)$。这里对每张镜面在各自有限盒中作 (10)，只把盘端取共同极限，沿子列读各半面项。各盒可按坐标反射与旋转相互搬运，保证半面上的中心自配对相同。单个阶的半面配对一般不等于普通镜像二点。取 $2a_n/\pi$ 的总和才回到多镜稿的 $Q_D$。

## 参照常数

式 (8) 的常数可直接从下式与 (7) 取系数，
$$
    F_d^*(u)=\frac{2^{2d}}{\Gamma(2+2d)}
         \left|\Gamma\left(1+d+\frac{iu}{\pi}\right)\right|^2 .
                                                                    \tag{11}
$$
确实 $j(u)=\frac12\int\operatorname{sech}x\operatorname{sech}(x+u)dx$，取 $r=\tanh x$ 即得。按[正权复制的整轴求积](volume.md#指数带内的稀疏求积)所用的 Fourier 变换，$\widehat j(s)=\frac{\pi^2}2\operatorname{sech}^2(\pi s/2)$。乘 $\widehat\mu_d^*(s)$ 后逆变换，代入 $z=e^{\pi s}$ 即为 Beta 积分 (11)。例如在下端参考值 $d=1/2$ 有 $M_0^*=\pi/4$。这项仅用来核查常数，题定候选指数严格大于 $1/2$。
