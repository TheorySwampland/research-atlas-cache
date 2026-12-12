# 混合有限自旋的光向平移与整环

Lacia，t16x。沿用[近核稿](cone.md)及[外部正规性稿](normal.md)的记号、候选前件，另用 02 [有限自旋 (2) 的方向多项式][source]、07 [普通角][ordinary]及 08 [抛物线荷 (1)–(6)][tight]。本页只对固定有限自旋带，不要求各行分别满足近核条件。

## 光向导数

设 $w_i$ 满足近核稿 (1) 的质量反对偶界与**总和**的正长度小量，$\mathbf1_{|S|\le j}w_i=w_i$。令 $\psi$ 为支在严格未来类时锥内的光滑紧支动量窗，$n_\theta=(1,\cos\theta,\sin\theta)/\sqrt2$。在各自的标架上用同一内部向量，置
$$
     W_{i,\theta}=(i b_\theta)^j\psi(P) w_i,\qquad
        W_\theta=[W_{i,\theta}],\qquad b_\theta=P\cdot n_\theta .
$$
由 02 方向多项式，$W_{i,\theta}$ 是次数 $\le j$ 的三角多项式，全部系数有共同有界能带和范数上盖。下文 $\tau_x$ 是实时间及空间平移，$\partial_v$ 为 $x$ 沿 $v$ 的导数。对收缩 $C$ 写
$$
       f_C(\theta,x)=\omega_{W_\theta}(\tau_x C),\qquad
       g_C(\theta,x)=\partial_{n_\theta} f_C(\theta,x),\qquad
       G(R)=\sup_{\theta,\ C\in\mathfrak E_R,\ \|C\|\le1}
                         |g_C(\theta,0)| .
$$
$\mathfrak E_R$ 此处取全部紧含 $|\mathbf x|>|x^0|+R$ 的小菱形生成的代数。则对任意 $0<d<1$，
$$
             \boxed{\quad
          \sum_{k\ge3}2^{2kd}G(2^k)^2<\infty .
                         \quad}                                    \tag{1}
$$
若以单轴 $e^{-i u a}W_{i,\theta}$ 满足近核稿 (6) 的 $2+s$ 位置上盖，则范围扩为 $0<d<1+s/2$。此外对每个固定方向，
$$
           \boxed{\qquad Z_{\rm vac}W_\theta\in\mathcal H_X .\qquad} \tag{2}
$$

先证 (1)。$f_C,g_C$ 对 $\theta$ 的次数至多 $2j,2j+1$。故只需对有限个固定实光滑短角权 $\eta$ 估计 $\int\eta g_C$，取 $4j+3$ 个不同中心附近足够窄的窗即可由插值给出。把近核稿的 $A_r$ 角平均先留在积分中，在其左右槽均用 $W_{i,\theta}$。对含 $H_{n_\theta,g_r}$ 的部分，将两端波各按三角多项式展开，得有限个**固定**能带波之间以光滑角权所作的应力交换子配对。复权可取实虚两部，角 Fourier 因子并入两槽的同一交换子权。于是对外部收缩，此部分仍为任意 $R$ 逆幂。余下
$b_\theta-H_{n_\theta,g_r}$ 及其法向磨光误差在合回的 $W_{i,\theta}$ 上逐角支付。在该轴上乘子 $(ib_\theta)^j\psi(P)$ 不含任何自旋行权重，故近核稿 (3) 可直接用于总和。后续二阶矩、二幂平方和和角积分步骤相同。这里没有以 $Q_\theta$ 的紧性去推另一轴上的紧性。

## 去掉旁观零能

每个 $W_\theta$ 在自己的轴上满足 08 抛物线荷 (1)。同轴横向外逃量的角平均为零，即对光滑单调横窗 $h_R$，
$$
  \lim_{R\to\infty}\lim_\omega\int
     \langle W_{i,\theta},(b_\theta-H_{n_\theta,h_R})
                                      W_{i,\theta}\rangle\,d\theta=0 .
$$
这由近核稿 (3) 与 $0\le b_\theta-H_{n_\theta,h_R}
\le\min(b_\theta,Q_\theta/R^2)$ 得到。因 $W_{i,\theta}$ 是有限三角多项式，积分波属于 07 普通角空间。按 08 抛物线稿 (6) 后所用的约化与正性，压至真空中心支撑并取 $R\to\infty$，得
$$
      \int\langle Z_{\rm vac} W_\theta,
          (1\otimes P_{\rm sp}\cdot n_\theta)
                       Z_{\rm vac} W_\theta\rangle\,d\theta=0 .
$$
这里 $P_{\rm sp}$ 是该中心支撑上的旁观平移，谱在闭未来锥。除零动量外，每个旁观谱点与 $n_\theta$ 的配对只可能在至多一个方向为零。用 $W_\theta$ 的有限展开和谱定理，固定各系数的谱测度之和作共同标量测度，再按角 Fubini，即得压缩波的每个系数都在旁观零能空间。故 $Z_{\rm vac}W_\theta$ 对每个 $\theta$ 属于 $\overline{\pi(\mathfrak A_X)\ker D}$。08 抛物线稿 (2) 后的固定轴结论用在 $W_\theta$ 上，得到 (2)。

## 光向方程的有限阶消元

记 $\ell=4j+1$。取 $\ell+2$ 个互异角 $\theta_i$，对应光向 $n_i$。对任意方向 $v$，有只依赖这些角的系数 $c_{i,\beta}(\theta,v)$，在 $v$ 上是 $\ell$ 次齐次多项式，在 $\theta$ 上光滑，使
$$
    \boxed{\quad
      \partial_v^\ell f_C(\theta,x)
        =\sum_{i,\ |\beta|=\ell-1} c_{i,\beta}(\theta,v)\,
                         \partial_x^\beta g_C(\theta_i,x) .
                \quad}                                             \tag{3}
$$
确实，任取其中 $\ell$ 个角组成 $I$，$f_C$ 由这些角的取值三角插值。对它作 $\prod_{i\in I}\partial_{n_i}$，各项总能提出本角的导数，得到右边的形式。所有这些乘积是三变量的齐次 $\ell$ 次微分算子的基。个数为 $\binom{\ell+2}2$，且每次在符号变量中取一枚同时消去未用两方向的非零协向量，只有对应的那一项不为零，因为任意三方向线性无关。遂得 (3)。

一般地，若 $G(R)\le C R^{-d}$，$d>0$，则在所有 $C\in\mathfrak E_R$ 收缩上
$$
  \sup_\theta\|\nabla_x f_C(\theta,0)\|
             \le C'[R^{-1}+R^{-d}\log(2R)].                        \tag{4}
$$
为证明，令 $F=\partial_e f_C(\theta,\cdot)$，$e$ 为任一单位矢量。对 $v$ 以支于单位小球的光滑概率密度 $\rho$ 取平均，沿 $tv$ 用端点 $T=cR$ 的反向 Taylor 等式
$$
   F(0)=\sum_{k=0}^{\ell-1}\frac{(-T)^k}{k!}\partial_v^k F(Tv)
       +\frac{(-1)^\ell}{(\ell-1)!}
              \int_0^T t^{\ell-1}\partial_v^\ell F(tv)\,dt .        \tag{5}
$$
$c$ 取小使全部测试保持在半径 $R/2$ 外。端点积分将 $k+1$ 个导数移至 $v$ 权，每项至多 $C/T$。积分项用 (3)，将 $\ell$ 个导数移至 $v$ 权，得到 $C G(R/2)/t$。在 $0<t<R^{-(1+d)}$ 直接用共同能带给出的固定阶导数上盖，得 (4)。特别是 $G(R)$ 达任一正次幂，即足以使远处固定观测在超极限的每个平移聚点上空间直线不变。

## 带角缝的联合上盖

若有 $G(R)\le C R^{-d}$，$d>1$，则**所有** $W_\theta$ 都属于强收敛副本 $\mathcal H_X$。给出比 (4) 所能直接得到的更强估计。取支于零时平面 $|x_1|\ge L,\ |x_2|\le T_0$ 的任一收缩 $C$，$L>4$，支撑可有多块，用 $K=1+T_0/L$。有
$$
 \boxed{\quad
  \sup_\theta|f_C(\theta,0)-\|W_\theta\|^2\omega_\Omega(C)|
                       \le C_{d,j}\, K^\ell L^{1-d}.
                 \quad}                                            \tag{6}
$$

这次在 (5) 令 $F=f_C(\theta,\cdot)$，平均窗为中心 $(0,0,1)$、半径 $c/K$ 的光滑概率窗，$c$ 取充分小的固定数。$t\le 4(T_0+L)$ 时所有平移后支撑均保持在外部 $L/2$，由第一空间分量减去绝对时间估计。$t>4(T_0+L)$ 时由第二空间分量，保持在外部 $t/4$。故积分项用 (3)，将 $\ell-1$ 个导数移至 $v$ 权，抵掉 $t^{\ell-1}$，总上盖为
$$
         C K^{\ell-1}\left[(T_0+L)G(L/2)+
                       \int_{4(T_0+L)}^\infty G(t/4)\,dt\right].
$$
这给 (6) 的误差。

端点 $T\to\infty$ 时，对每个固定 $C,\theta,v$ 有 $f_C(\theta,Tv)\to\|W_\theta\|^2\omega_\Omega(C)$。确实任一趋无穷的列取自由超极限，平移向量保持能带，固定观测再作任一固定空间平移时，由 (4) 的导数界，差在极限为零。按[外部稿 (6) 前](normal.md#通过缝隙移动整份观测)的迭代超极限，用 07 空间直线结论即可。因每个超极限一致，得通常极限。端点和中将每一项的 $k$ 个导数移至平均窗，权与 $T$ 无关，故可用有界收敛。对常数函数该和就是此常数，于是端点给 (6) 左端的真空项。无需逐元给出趋近真空所需的共同 $T$。

最后按[外部稿 (7)–(8)](normal.md#从有限层到-2)的角图，$L$ 为 $2^k$ 除以至多固定次 $k$ 幂，$K$ 为至多固定次 $k$ 幂。故 (6) 仍给严格的 $2^k$ 负幂，代替该稿 (7) 足够，得到其 (2)。结合本页 (2) 证得 $W_\theta\in\mathcal H_X$。由有限个方向插值取出任一系数也一样。若要求固定轴上不带 $(ib_\theta)^j$ 的波，只须先将原严格类时紧支窗除以这一无零因子。

**限度。** 在已知的 $0<d<1$ 下，(4) 未消去长度正比于半径的平移费用。本页把这个障碍统一到单轴的光向导数上，未证明 $d>1$ 或强位置 $2+s$ 矩。

[source]: ../../20261211-ising-c4-02-entropy/front/source.md
[ordinary]: ../../20261211-ising-c4-07-radial-comparison/massless/ordinary.md
[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md
