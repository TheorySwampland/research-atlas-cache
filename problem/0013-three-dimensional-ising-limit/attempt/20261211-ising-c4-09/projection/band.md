# 在不同根距带内各自收磁权

Lacia，ising-max-09。候选。依[各站计时 (1)](clock.md)、01 [二阶矩阵正谱 (1)][pencil]（工作稿对象 49f4b702）及[质量 (3)][count]（514f31c5）。目标是区分许多几乎等距的根与分处许多根距带的根。05 [多片 (1)][many]（工作稿对象 6fffc34d）给近顶排名的幂次下界。这里数的量不同，根的重数不参加带数。

## 射线谱

沿用[计时稿](clock.md)的原格、无源列、$q_i,h_i,t,T$ 和单位 $g=g_R$。记 $\lambda$ 为 $M(zv)$ 的正根倒数，$d=\lambda^2$，$k_x(d)=x/(1-x^2d)$。有正测度 $\mu,\nu_i$ 和复测度 $\sigma_i$，使
$$
 \begin{aligned}
    t(x)&=\int k_x\,d\mu,\qquad q_i(x)=\int k_x\,d\nu_i,\qquad
    h_i(x)=1+\left|\int k_x\,d\sigma_i\right|^2,\\
    &\begin{pmatrix}d\mu&d\sigma_i\\d\overline{\sigma_i}&d\nu_i\end{pmatrix}
                       \succeq0,\qquad
    \int d\mu=g|v|\lesssim1,\quad \int d\nu_i=G_{iv}/g\lesssim1 .
 \end{aligned}                                                     \tag{1}
$$
这是[二阶矩阵正谱][pencil]取远标和单站后作 $\operatorname{diag}(\sqrt g,1/\sqrt g)$ 合同变换，末两项用[质量界][count]及 $i$ 与内窗相距 $\asymp R$。谱在 $[0,F(v)^2]$，正处只在所述 $d$ 上有原子。$\mu$ 由 $t$ 唯一确定，复相位不用跨站耦合。

固定一站，对 $0<y\le q_i(1)$ 记 $x_y=x_i(y)$，$\delta_y=1-x_y^2$。由 (1) 有
$$
     \delta_y\lesssim1/y,\qquad
     \frac{\delta_y}{\delta_{y'}}\le 2y'/y
              \quad(y\ge y'\gg1).
                                                                    \tag{2}
$$
第二式用 $x_{y'}\ge1/2$ 和 $k_{x_y}/k_{x_{y'}}\le 2\delta_{y'}/\delta_y$。

## 两个阈值之间的实际增量

在[计时 (1)](clock.md)所许 $b,T,N$ 下，只看 $q_i(1)\ge b^3$ 的中心。置
$$
     u=b^{1/8},\qquad A=b^{1/3},\qquad B=b,\qquad V=b^3,
     \qquad I_{i,b}=\{d:\delta_V\le 1-d\le\delta_u\},\qquad
     w=k_{x_B}-k_{x_A}.
$$
除至多 $O(N b^{-\delta})$ 个中心外，均有
$$
 \boxed{\quad
    \int_{I_{i,b}}w\,|d\sigma_i|
      \ \ge\ \frac{c\sqrt{h_i(x_B)}}{\log^2 b},\qquad
    \int_{I_{i,b}} w\,d\mu\ \int_{I_{i,b}} w\,d\nu_i
                  \ \ge\ \frac{c h_i(x_B)}{\log^4 b}.
 \quad}                                                            \tag{3}
$$
特别 $\mu$ 一侧的量至少 $c h_i(x_B)/(b\log^4 b)$，$\nu_i$ 一侧至少 $c h_i(x_B)/(T\log^4 b)$。两边分别是 **$t$ 和 $q_i$ 在这段剂量上的增量中由这一带实际提供的部分**，不是在一个端点上的全谱和。若以 (1) 的相位计，则 $|d\sigma_i|$ 在正谱上就是两份原子权的几何平均。

确实，排除[计时 (1)](clock.md)的例外后，
$$
    \left|\int w\,d\sigma_i\right|
       \ge \sqrt{h_i(x_B)-1}-\sqrt{h_i(x_A)-1}
       \ge \sqrt{h_i(x_B)}-\sqrt{h_i(x_A)}
       \gtrsim \sqrt{h_i(x_B)}/\log^2 b .
$$
在 $1-d>\delta_u$ 上，由
$$
       w(d)=\frac{(x_B-x_A)(1+x_A x_B d)}
                       {(1-x_B^2d)(1-x_A^2d)}
               \lesssim(\delta_A/\delta_u)\, k_{x_u}(d)
$$
及 (1)、(2)，这部分即使全取绝对值也至多
$$
     C(u/A)\sqrt{T u}\ \lesssim\ b^{3/16-1/3+\tau/2}.
$$
在 $1-d<\delta_V$ 上，$w\le k_{x_B}\lesssim(\delta_V/\delta_B) k_{x_V}$，故这部分至多 $C(B/V)\sqrt{TV}\lesssim b^{-1/2+\tau/2}$。若 $\delta_V=0$ 则该部分为空。缩小 $\tau$ 使两项均为负次幂，再对非负 $w$ 应用矩阵测度的 Cauchy–Schwarz，得 (3)。

## 分带数

若[原盒列 (1)](column.md)成立，则所有中心 $q_i(1)\gtrsim N^\alpha$。给充分大的 $b_0\ge T^{1/\tau}$，取
$$
      b_j=b_0^{32^j}\le N^{\alpha/4},\qquad j=0,1,\ldots .
$$
在同一列中除 $O(N b_0^{-\delta})$ 个中心外，(3) 对全部这些层同时成立。固定这样一枚中心，则各 $I_{i,b_j}$ 互不交。下一带的最大根距 $1-d$ 至多为本带最小根距的 $2/b_j$ 倍，因 $b_{j+1}^{1/8}=b_j^4$。故同一 $M(zv)$ 上每带都要有实际正根，同一 $t$ 的磁权在各带均须满足 (3)。带端点允许依赖该中心。

若 $T$ 只按 $\log N$ 的某个固定幂增长，可取 $b_0$ 为较大的对数幂，得到至少 $c\log\log N$ 个相互分离的带，例外比例趋零。若 $T$ 达到 $N$ 的固定小幂，则带数只保证相应的有限下界。未给所有带相加超过 $T$ 的下界，特别当 $h_i(x_B)\ll b$ 时，单带所需的远磁权可能很小。没有用一份固定形状的谱去代替随 $N$ 变化的内窗。

[pencil]: ../../20261211-c4-01-dilation-order/rank/pencil.md
[count]: ../../20261211-c4-01-dilation-order/rank/count.md
[many]: ../../20261211-ising-c4-05/zero/many.md
