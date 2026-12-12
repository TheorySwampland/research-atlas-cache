# 零点的角前缀和

任意有限零场铁磁图，$v_i\in\mathbb Z_{\ge0}$，$N=\sum_i v_i\ge1$，$V=\sigma(v)$。$h$ 为任意实背景。令
$$
          E_h e^{zV}= e^{-Nz}P_h(e^{2z}) .
$$
$P_h$ 是 $N$ 次实多项式，常数和首项均正，实正轴无零。把其零点写成 $e^{2x_j+2\mathrm i\theta_j}$，$x_j$ 实且 $0<\theta_1\le\cdots\le\theta_N<\pi$，带重数。由共轭对称 $\theta_{N+1-j}=\pi-\theta_j$，在 $h=0$ 时 $x_j=0$。

## 充分条件

考察
$$
       \sum_{j=1}^m \theta_j(h)\ \ge\
       \sum_{j=1}^m \theta_j(0)
                \qquad (1\le m\le\lfloor N/2\rfloor).             \tag{1}
$$
若 (1) 成立，就有
$$
          |\kappa_{2k,h}(V)|\le (-1)^{k-1}\kappa_{2k,0}(V)
                                       \qquad (k\ge1).              \tag{2}
$$
事实上 (1) 由对称也涵盖其余 $m$，总和相同。用
$$
             L_k(t)=\sum_{\ell\in\mathbb Z}(t+\ell\pi)^{-2k}
                         \qquad(0<t<\pi).
$$
该函数凸。$P_h$ 的逐因子对数导数是 $\coth(z-x_j-\mathrm i\theta_j)$ 之和，取 $2k-1$ 次导数，给
$$
 \frac{|\kappa_{2k,h}(V)|}{(2k-1)!}
 \le\sum_{j,\ell}|x_j+\mathrm i(\theta_j+\ell\pi)|^{-2k}
 \le\sum_j L_k(\theta_j(h))
 \le\sum_j L_k(\theta_j(0))
 =\frac{(-1)^{k-1}\kappa_{2k,0}(V)}{(2k-1)!}.
$$
所用部分分式由 $\sinh$ 的 Euler 乘积或围道积分得到，所取导数后绝对收敛。末个不等式可先对 $t\mapsto(s-t)_+$ 验证，其在角表的和为 $\max_{0\le m\le N}\{ms-\sum_{j\le m}\theta_j\}$，再以非负组合及仿射函数逼近凸函数。

若 (2) 对零实背景的某邻域成立，将右边固定，左边去绝对值并乘 $(-1)^{k-1}$，在 $h=0$ 取极大点的实 Hessian 即给
$$
  (-1)^k\kappa_{2k+2,0}(V^{[2k]},\sigma(u),\sigma(u))\ge0
                                \quad (u\text{ 任意实向量}).         \tag{3}
$$
故对所有图和整数窗证明 (1) 足以得到所有实非负窗的 (2)–(3)，只需有理逼近及齐次性。

## 适用例

* [任意实背景的首根比较](../tube.md) 说明 $m=1$ 时 (1) 成立。若 $\theta_j(h)<\theta_1(0)$，把该根的 $x_j v$ 部分吸收到实背景，会违反无零域。
* 因此 (2)–(3) 对 $N\le3$ 已成立，也适用于它们的任意正倍数。允许背景和两枚探测方向覆盖全图，以及虚源之外任意多枚隐藏站。特别包含三个等剂量站。该推论对两站任意实剂量的 (3) 不如 [t13w 两站稿](../../20261211-scale-rigidity/zero/pair.md) 广。
* 任意图和任意窗的 $k=1$ 可直接用实场协方差比较。任意固定严格正窗、固定图及所有充分大的 $k$ 见 [高阶实背景](background.md)，不要求 (1)。

## 局部检验

正键连通时，沿正窗方向的根单纯。在一枚单根 $\theta$ 附近，实背景 $s u$ 对应的复根写成 $z(s)$，$z(0)=\mathrm i\theta$。由隐微分，
$$
  z'(0)=-\frac{E[\sigma(u)\sin(\theta V)]}{E[V\sin(\theta V)]}
             =:-d,\qquad
  (\Im z)''(0)=\frac{E[(\sigma(u)-d V)^2\cos(\theta V)]}
                         {E[V\sin(\theta V)]}.
$$
前缀边界无重根时，右式对前缀求和半正定，是 (1) 的必要条件。脚本 [prefix.py](prefix.py) 用这条公式。一般的 (1) 和局部前缀和符号均待证。
