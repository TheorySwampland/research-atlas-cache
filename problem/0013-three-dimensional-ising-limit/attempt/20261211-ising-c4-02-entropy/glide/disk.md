# 一张原格圆盘上的有限矩阵判据

Lacia，ising-02。三维最近邻、单位耦合、精确临界、零场无限体积自由态。采用[单点判据 (1)](tilt.md)、t13s [局部投影的原格极限 (1)–(6)](../../20261211-tangent-uniqueness/fk/projection.md)、t13v [菱形与楔 (1)–(5)](../../20261211-ising-kac-fold/modular/wedge.md)、07 [平面可加性 (1)](../../20261211-ising-c4-07-radial-comparison/cone/slice.md)和各自候选前提。以下把测试先在原格上全部优化。所用极限代数是含局部重采样的菱形网，可以大于单点稿中的纯磁场网。

## 原格量

令 $R,n\ge1$ 为整数，$g_R^2=G(Re_0)$ 为轴距二点。取零层圆盘
$$
              I=\{z\in\mathbb Z^2:|z|<nR\}.
$$
矩阵指标 $a,a'$ 取遍 $I$ 上的自旋图样。记 $J_0(a)$ 为在零层把盘内值改为 $a$ 后，该层所有至少一端在 $I$ 内的键在 Gibbs 指数中的和。$B_-(a)$ 为同一改动后盘内站与负一层对应站之间的键指数和。定义非负权
$$
    W_{aa'}=\mathbf1_{\{\sigma_I=a\}}\exp\left(
             [J_0(a')-J_0(a)]/2+B_-(a')-B_-(a)\right).
$$
只读零层的盘及其一格边邻和负一层的盘。置 $N=n^4$，定义有限多项式
$$
   p_n(t)=\sum_{k=1}^N(k/N)^{1+in}{N\choose k}t^k(1-t)^{N-k}
                    =\sum_{j=1}^N c_j t^j .
$$
两份矩阵取原格期望
$$
      \rho_{aa'}=E W_{aa'},\qquad
      D_{aa'}=\frac1{g_R}E\left[W_{aa'}\sum_{j=1}^N c_j\sigma_{jRe_0}\right].
$$
在 $\rho$ 的任意正交归一特征基写 $\lambda_i$ 为特征值，$\widetilde D$ 为同一基下的 $D$。定义
$$
       Z_{n,R}=
       2\sum_{\lambda_i+\lambda_j>0}
                 \frac{|\widetilde D_{ij}|^2}{\lambda_i+\lambda_j}
                     -\frac{G(2Re_0)}{G(Re_0)} .
$$
则外层极限存在，且
$$
       \boxed{\qquad
          \lim_{n\to\infty}\limsup_{R\to\infty} Z_{n,R}\le0
                    \quad\Longrightarrow\quad \text{完整 C}.
              \qquad}                                             \tag{1}
$$
这里没有任意测试表的上确界。矩阵维数为 $2^{|I|}$，没有给出快速算法。$W$ 非负，但 $c_j$ 有相位，(1) 前件仍待证。

## 圆盘上的矩阵与伴随

写 $\pi$ 为原格零层律，$c$ 为盘外全部记录。取列向量
$$
           x_c(a)=\sqrt{\pi(a\mid c)},\qquad
           y_c(a)=x_c(a)v(a,c),\qquad
           v=p_n(T_R)\sigma_0/g_R .
$$
$T_R$ 是从零层到第 $R$ 层的真实条件转移。它是正自伴压缩，由层反射及跨层反射正性。具体一步的非负性可在关于半整数层镜面对称的自由盒中展开各跨层键 $\exp(\beta_c ss')=\cosh(\beta_c)(1+ss'\tanh(\beta_c))$，每项是非负系数乘反射平方，再取极限。整层 Markov 性给各整数步的乘法。

按[格权稿 (5)–(6)](../../20261211-tangent-uniqueness/fk/projection.md#投影可以用一份非负的局部格权插入)，给定零层后负侧键改变的条件均值满足
$$
   E[W_{aa'}\mid \sigma_I=a,c]=\sqrt{\pi(a'\mid c)/\pi(a\mid c)} .
$$
这是有限组翻转的密度比，正负侧给定整面后独立同律，盘形任意。又因探针在严格正层，
$$
            \rho=E_c x_c x_c^*,\qquad D=E_c y_c x_c^* .
$$
特别 $\rho\ge0$，迹为一。

在 $L^2(\pi)$ 中乘 $x_c$ 作酉变换，得到以 $c$ 为底、以盘内图样计数测度为纤维的二次空间。真空 $1$ 成为 $x_c$，$v$ 成为 $y_c$。令 $\mathcal L_I$ 为在所有纤维用同一个任意复矩阵 $A$ 的代数，图为 $(A1,\overline{A^*1})$ 的张成。在 $\rho$ 的特征基，
$$
      \langle v,A1\rangle=\operatorname{tr}(D^*A),\qquad
      \|A1\|^2+\|A^*1\|^2
                   =\sum_{ij}(\lambda_i+\lambda_j)|A_{ij}|^2.
$$
内积右线性。以 $P_I$ 表该图的正交投影，配方得
$$
      \|P_I(v,0)\|^2
          =\sum_{\lambda_i+\lambda_j>0}
                  \frac{|\widetilde D_{ij}|^2}{\lambda_i+\lambda_j}.
                                                                    \tag{2}
$$
若 $\lambda_j=0$，则 $x_c$ 在该方向的分量几乎处处为零，对应列也为零。式 (2) 不依赖特征基选择。

## 真实时间只作用于一枚点波

令 $w_R=T_R\sigma_0/g_R$，
$$
         v_{n,R}=T_R^{in}w_R .
$$
零谱处的幂可取零，因 $w_R$ 在该处无分量。则 $\|v_{n,R}\|^2=G(2Re_0)/G(Re_0)$。函数 $t^{1+in}$ 在 $[0,1]$ 补零后 Lipschitz 常数至多 $\sqrt{1+n^2}$。由二项分布的均方差，
$$
       |p_n(t)-t^{1+in}|\le\sqrt{1+n^2}\sqrt{t/N}.
$$
又 $\|T_R^{1/2}\sigma_0/g_R\|^2=1$，所以 $\|v-v_{n,R}\|\le C/n$。记
$$
     Z'_{n,R}=2\|P_I(v_{n,R},0)\|^2-\|v_{n,R}\|^2 ,
$$
则 $|Z'_{n,R}-Z_{n,R}|\le C/n$ 一致于 $R$，即使矩阵最小正特征值很小也成立。

沿给出实际切线 $X$ 的任一格距列，$w_R$ 强收敛到 $\psi_1$，见[单点稿末段](tilt.md#参数两端与回归)。具体先用面窗平均，转移强收敛用 t13s 局部投影稿末节，再由分离二点消去面窗。下文强收敛均按同一共同面柱向量族读取。$T_R$ 强收敛到 $e^{-H}$，$H$ 为连续切线时间能量，极限在零谱无原子。固定 $n$ 后对 $t^{in}$ 作零端连续截断，用 $w_R$ 谱测度的弱收敛控制截去的质量，得到
$$
             v_{n,R}\longrightarrow U(-n)\psi_1,\qquad U(s)=e^{isH}.
                                                                    \tag{3}
$$

## 原格图的两侧逼近

记 $\mathcal M(D_s)$ 为 t13v 菱形稿 (5) 中零时开盘 $D_s$ 的乘法与重采样代数。记 $\mathcal N_s$ 为开外部 $|\mathbf x|>s$ 中所有内紧矩形乘法及矩形局部重采样投影生成的代数。这里重采样的参考矩形也必须严格在外部。用 $\mathcal G(\mathcal B)$ 表代数 $\mathcal B$ 的闭真空图。固定 $n$，沿 (3) 的列有以下两条事实。

* $\mathcal G(\mathcal M(D_n))$ 的每个向量均可由格上 $\mathcal L_I$ 的图向量强逼近。
* $\mathcal L_I$ 的图中任意有界向量列，沿子列取弱极限后都属于 $\mathcal G(\mathcal N_n')$。

第一条只须考虑严格内含于圆盘的矩形乘法与矩形更新的有限和、积及伴随。它们生成圆盘代数，可按 07 [平面可加性 (1) 的证明](../../20261211-ising-c4-07-radial-comparison/cone/slice.md#平面可加性)直接取小正方片及其稍大参考片。该证明从任意有界元与这些小片投影及乘法对易，推出它与整盘的每个更新对易。格上这些更新均在 $\mathcal L_I$。确实对更新域 $u$ 和参考环带 $e$，乘 $x_c$ 后原格局部投影式 (1) 就是在 $u$ 上投到 $\sqrt{\pi(du\mid e)}$ 的秩一投影，此处概率用格点计数密度。它只用参考片。所有生成元及伴随由 t13s 局部投影稿 (2) 强收敛，故有限表给图向量的强逼近。再用有界强星稠密性及对角选择即可。

外部的同类有限表也强收敛，原格版本与 $\mathcal L_I$ 对易。可再用盘与外部参考片之并作同一个平方根条件密度变换，两个不交区域的矩阵作用即各在自己的张量因子上。若图向量 $(A_R1,\overline{A_R^*1})$ 弱趋于 $(b,\bar h)$，对任意外部有限表 $B$ 得
$$
                    \langle h,B\Omega\rangle=\langle B^*\Omega,b\rangle .
$$
弱极限可按可数稠密面柱向量取子列，范数有下半连续性。无需对 $A_R$ 取一致算子范数界。外部和内部均含某枚小菱形的磁场代数，故真空循环。这里外部包含小盘也用上述小矩形生成。循环性可从谱条件直接看，若消去小菱形内任意有限个小面磁指数乘积作用于真空的向量，则各因子独立作小平移后仍为零。以首个平移和相邻平移差为变量，在每个变量沿任一未来类时方向有上半平面延拓。逐个方向取三条线性独立的未来类时方向，用边值唯一性传到任意平移。特别可取任意零时平移，面磁指数的乘积就生成全部面乘法作用于真空的稠密空间。

内外两代数对易，故 $\Omega$ 在 $\mathcal N_n$ 上循环分离。上式对全部 $B\in\mathcal N_n$ 成立，正是 Tomita 伴随的图条件，得到第二条。

此外任意 $\epsilon>0$ 有
$$
                \mathcal N_n'\subset\mathcal M(D_{n+\epsilon}) .
                                                                    \tag{4}
$$
这是 [t13v 菱形稿 (5) 反向证明](../../20261211-ising-kac-fold/modular/wedge.md#菱形的楔交)中的外部删除。该证明对待处理的有界元只用它与半径 $s>n$ 以外的全部乘法及足够小的方片更新对易，此处由 $\mathcal N_n'$ 直接满足。取 $n<s<t<n+\epsilon$，在 $D_s$ 和 $D_t$ 间留参考环带。乘平方根密度后矩阵元可忽略每个外部小方片，再按该稿的退缩网格、窄带和远域估计消去整个 $D_t$ 外记录，得到 (4)。此处不要求半径严格为 $n$ 的圆盘已有 Haag 对偶。

## 解限

置 $\mathcal A_s=U(s)\mathcal M(D_s)U(-s)$，这是下顶点为原点、上顶点时间为 $2s$ 的开菱形代数。写 $R_s$ 为该代数真空图的第一块，
$$
        F(s)=\sup_X\langle \psi_1,(2R_s-1)\psi_1\rangle .
$$
则对每个固定正整数 $n$，
$$
                     \limsup_{R\to\infty} Z'_{n,R}=F(n).           \tag{5}
$$
下盖沿实现每个 $X$ 的整数列使用 (3) 和图向量强逼近。上盖沿取得上极限的列先抽取 $X$，再将 $P_I(v_{n,R},0)$ 取弱极限 $g$。由图的第二条及 (4)，对任意 $\epsilon>0$ 都有 $g\in\mathcal G(\mathcal M(D_{n+\epsilon}))$。令 $w=(U(-n)\psi_1,0)$。若格上投影模平方趋于 $l$，则
$$
          l=\langle w,g\rangle,\qquad \|g\|^2\le l .
$$
所以 $l$ 至多为 $w$ 投到该稍大图上的模平方。以 $U(-n-\epsilon)\psi_1$ 替换第一槽，向量误差至多 $\epsilon\|H\psi_1\|\le C\epsilon$，最后用 $F(n+\epsilon)$ 上盖。$F$ 在正半轴连续，因换单位 $X\mapsto\sigma_{\log u}X$ 给
$$
       F(s/u)=\sup_X
          \frac{\langle\psi_u,(2R_s-1)\psi_u\rangle}{K_X(u)} .
$$
这里所有实际切线在换单位下互相取遍，菱形网的半径乘 $u$。当 $u\to1$，右侧与 $F(s)$ 的差一致趋零，由 $\|2R_s-1\|\le1$、点波 Laplace 上盖及 $K_X(1)=1$。送 $\epsilon\downarrow0$ 得 (5)。

菱形随 $s$ 增加而穷尽未来锥，故 $F(n)$ 非降，其极限是增广网未来锥图第一块 $R^{\rm aug}_X$ 的单点读数上确界。严格地说，递增代数之并在生成代数中有界强星稠密，故图投影强收敛，然后可交换两个上确界。结合 (5) 和 $C/n$ 误差得
$$
    \lim_{n\to\infty}\limsup_{R\to\infty}Z_{n,R}
       =\sup_X\langle\psi_1,(2R^{\rm aug}_X-1)\psi_1\rangle
       \ge \sup_X Y(X) .
$$
最后一步是增广图包含磁场网的图。由单点稿 (1) 得 (1)。未把 $n$ 与 $R$ 的极限交换。
