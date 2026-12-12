# 双随机、交换对称和双向条件单调仍不足以定号

本页给出一个抽象几何次模函数。它只用于区分[两半径稿](transfer.md)中的不同单调性。它不是题面的 Ising 磁化，特别不满足[两项展开 (3)](relative.md)。不据此推断实际切线会违反协方差判据。

## 目标图样

记 $E_s=\mathbb R^3\setminus[-s,s]^3$，固定
$$
                       D=[2/3,2]^3\cup E_2 .
$$
$rD$ 随 $r$ 递减，因为 $D$ 也可写成正八分体中三个坐标都至少 $2/3$ 的部分并 $E_2$。构造一族对立方体对称群不变的非负、非减、次模根响应 $m_\theta$，参数 $\theta\in\mathbb R/(2\pi\mathbb Z)$。任选 $1/2<\Delta<3/4$，要求
$$
            m_\theta(E_s)=m_\theta(sD)=s^{-\Delta},\qquad
      m_\theta(tA)=t^{-\Delta}m_{\theta+\log t}(A).
 \tag{1}
$$
关联的两半径正传输定义为
$$
        \pi_\theta\{u>r,\ v>s\}
                  =m_\theta(rD)+m_\theta(E_s)-m_\theta(rD\cup E_s).
$$
它将满足以下性质。

* 交换 $u,v$ 不变，两边际都是 $\Delta s^{-1-\Delta}ds$，换到磁化坐标后为 Lebesgue 测度。
* 支在 $2/3\le u/v\le3/2$，有密度。两方向的条件律都是单调似然比族，即二维密度每个按两坐标同序的二阶子式非负，在四点均落在带内时严格为正。
* $w_\theta(s)=E_{\pi_\theta}[u/v\mid v=s]$ 不是常数，且 $\operatorname{Cov}_{\nu}(s,w_\theta(s))$ 随 $\theta$ 换号。这里 $\nu(ds)$ 是 $s^{-\Delta}e^{-s}ds$ 的概率归一，正是[协方差 (4)](transfer.md#均值和沿轨道协方差)所取的权。

## 对数坐标中的构造

取 $l=\log(3/2)$，$q(z)=c e^{-z^2}$ 于 $[-l,l]$，区间以外为零，常数 $c$ 使
$$
                   \int q(z)e^{\Delta z/2}\,dz=1 .
$$
令 $\alpha=(\Delta-i)/2$。选实值光滑偶函数 $k$ 于该闭区间，使
$$
            \int q(z)e^{\alpha z} k(z)\,dz=0,\qquad
            \int q(z)e^{(\alpha-1)z} k(z)\,dz\ne0 .
 \tag{2}
$$
例如在实 $L^2(q\,dz)$ 中，从 $\operatorname{Re}\cosh((\alpha-1)z)$ 减去它在 $\operatorname{Re}\cosh(\alpha z),\operatorname{Im}\cosh(\alpha z)$ 张成空间上的正交投影。剩余非零，因为有限个不同指数的指数函数线性无关，且 $1-\Delta/2\ne\Delta/2$。用偶性即得 (2)。

在 $x=\log u,\ y=\log v$ 上取密度
$$
       f_\theta(x,y)=\Delta e^{-\Delta(x+y)/2} q(y-x)
         \left[1+\epsilon k(y-x)
                   \cos\!\left(\frac{x+y}{2}+\theta\right)\right].
 \tag{3}
$$
$\epsilon>0$ 取固定充分小，方括号严格正。密度交换对称。固定 $y$ 用 $z=y-x$ 积分，由 (2) 第一式及 $q$ 的定标，边际恰为 $\Delta e^{-\Delta y}$。另一个边际相同。在带内，
$$
               \partial_x\partial_y\log f_\theta=2+O_k(\epsilon)>0.
$$
若 $x_1<x_2,\ y_1<y_2$ 且交错两角 $(x_1,y_2),(x_2,y_1)$ 落在带内，整个矩形都在带内。对上式积分给严格正子式。若交错两角之一离带，子式非负自动成立。换回原半径或同时使用磁化坐标时，正密度因子和同时逆序均不改变这个结论。

## 用几何响应实现

对 $z\in[-l,l]$ 置
$$
         d_z(a)=\max\{|a|_\infty,\tfrac12 e^z |a|_1\},
                   \qquad d_z(A)=\inf_{a\in A}d_z(a).
$$
$d_z$ 对各坐标置换和翻号不变。$d_z(E_s)=s$，而 $d_z(rD)=e^z r$，后式用到 $(2/3,2/3,2/3)$ 所在角点。对距原点有正距的任意集合 $A$ 定义
$$
       m_\theta(A)=\int_{-l}^{l}\int_{\log d_z(A)}^\infty
                                  f_\theta(y-z,y)\,dy\,dz ,
$$
空集取零。固定 $z$ 后，对并集这份内积分取两份数值之大，对交集至多取两份数值之小。故积分后次模且非减。共同伸缩按 $y$ 换元即为 (1) 第二式。

固定 $z$ 后，在 $rD,E_s$ 两份内积分中取较小者，阈值为 $\max(\log r+z,\log s)$，等价于 $x>\log r,\ y>\log s$。故所定义的传输就是 (3)。两边际给出 (1) 第一式。

## 归一条件均值

固定 $y=\log s$，取 (3) 下 $e^{x-y}$ 的条件均值，得到
$$
       w_\theta(s)=
              \int q(z)e^{(\Delta/2-1)z}\,dz
              +\epsilon\,\operatorname{Re}\!
                \left[e^{i(\log s+\theta)}
                    \int q(z)e^{(\alpha-1)z}k(z)\,dz\right].
$$
第二个积分非零，故 $w_\theta$ 对 $\log s$ 周期且非常数。若协方差对所有 $\theta$ 同号，则由[两半径稿 (4)](transfer.md#均值和沿轨道协方差)，$\int w_\theta\,d\nu$ 随 $\theta$ 单调。因周期性该数只能恒定。换 $\theta$ 等同伸缩，故同稿 (4) 的 Laplace 唯一性又迫使 $w_\theta$ 几乎处处恒定，矛盾。

这个例子保留了真实几何的并集操作、次模、两张图样的纯幂、传输的详细平衡和有序性。对一枚很远的固定立方 $A+n e_1$，该抽象模型却在 $s$ 充分大时使 $p(A+n e_1,s)$ 恰为一，因为每个 $d_z$ 下这时内盒独自决定响应。真实模型的极远损失量级为 $K_X(n e_1)$，二者可以清楚分开。因此若从双向传输入手，还应保留远端磁荷或其它实际格信息。
