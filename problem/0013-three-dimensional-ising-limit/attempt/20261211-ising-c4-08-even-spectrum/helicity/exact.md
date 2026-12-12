# 所有剖面的内部速度均可取等号

本页给出第三种[反例](example.md)。把其中参数取为 $C=3700$，其余核公式及[整数核验](identity.md)不变。与[连续剖面的实现](continuous.md)一样，仍有内部质量 $\mathsf M$ 交织三个标签，$h=\kappa$，以及
$$
       q_\kappa=4,\qquad \|F_2+G_2\|^2/2=4 .
$$
加强之处在于对**所有** $g\in C_b^\infty(\mathbb R)$ 实函数，
$$
          \boxed{\quad \tfrac12 [G(g),[\mathsf M^2,G(g)]]
                   =G((g')^2)-G(g')^2 .\quad}                       \tag{1}
$$
这是 $\mathsf M$ 的型域上的等式，$G(g)=\int g(x)\,\mu(dx)$。加入质心坐标 $Y$ 后，[02 的二阶项](../../20261211-ising-c4-02-entropy/metric.md)成为 $D_g=G_{(g')^2}$。本页改用两点和三点的标量概率剖面。没有声称光滑严格正密度的剖面也能同时实现等号。这里也没有构造作用在局部代数上的模群。

## 三个位置

用 $\beta(dr)=2\,dr/(\pi(1+r^2)^2)$，$\theta=\arctan r$，$c=\cos4\theta,\ s=\sin4\theta,\ u=\cos2\theta$。以下 $n,j$ 是 $\mathbb R^3$ 中的正交单位向量，先按均匀二标架抽取，即 $n$ 在单位球上均匀，$j$ 在 $n^\perp$ 的单位圆上均匀。另取角 $\varphi$，写
$$
                 f=j\cos\varphi+(n\times j)\sin\varphi .
$$
固定标架，只动 $\varphi$。在每个参数点取标量概率
$$
            \nu=\sum_{i=1}^3 n_i^2\delta_{r_i},\qquad r_i=f_i/n_i .
                                                                    \tag{2}
$$
$n_i=0$ 的标架可略去。关于权重 $n_i^2$ 的三维实内积，三个向量
$$
                        1,\quad (r_i),\quad (\partial_\varphi r_i)
$$
是标准正交基，因为 $n,f,\partial_\varphi f$ 是标准正交基。所以读数均值零、方差一。在每个固定 $\lambda>0$，令 $m=\sum n_i^2 g(\lambda r_i)$，$p_i=g'(\lambda r_i)$，有
$$
             |\partial_\lambda m|^2+\lambda^{-2}|\partial_\varphi m|^2
                =\sum n_i^2 p_i^2-\left(\sum n_i^2p_i\right)^2 .    \tag{3}
$$
即使若干位置重合，该等式照样成立。

## 角能量和两个标签

取两份空间，分别用 $k=2,1$。标架均按上面的概率，$\varphi$ 独立，角概率为
$$
         m_k(\varphi)d\varphi=
               b_k|\sin(k\varphi)|^{2/k^2-1}d\varphi,\quad
              0\le\varphi<2\pi ,
$$
$b_k$ 是归一化常数。每份空间取上述参数概率的实 $L^2$，每点另有 $\mathbb R^2$ 重数，$\nu$ 在重数上取标量。角能量由
$$
        \int |\partial_\varphi z|^2 m_k(\varphi)d\varphi
$$
给出，用光滑周期函数在图范数中的闭包，再对标架作直积分。可闭性由离开有限个零点后权的正性及光滑性即得。常数的特征值为零，而
$$
     -m_k^{-1}\partial_\varphi(m_k\partial_\varphi \cos k\varphi)
          =2\cos k\varphi,\qquad
        \int \cos^2(k\varphi)m_k(\varphi)d\varphi=\frac{k^2}{k^2+2}. \tag{4}
$$
第一式在开段上直接求导，段端 $m_k\partial_\varphi\cos k\varphi$ 趋零，故也是型意义的特征方程。第二式可用一次分部积分。令 $d$ 在每份上的分量为 $(\cos k\varphi,0)$，则总范数平方为 $2/3+1/3=1$。

定义标架上的两个实函数
$$
    H_2(n,j)=\sum_i n_i^2\big(j_i^2-(1-n_i^2)/2\big),\qquad
    H_1(n,j)=\sum_i n_i^3 j_i .
$$
它们的绝对值均至多一，固定 $n$ 时是 $j$ 方向上的纯二次、一次谐波。取 $L=60$。在 $k=2$ 的空间，$v$ 的分量取
$$
                     L\big(-H_2,\sqrt{1-H_2^2}\big)
$$
并令 $w$ 分量为零。在 $k=1$ 的空间，$w$ 的分量取
$$
                     L\big(H_1,\sqrt{1-H_1^2}\big)
$$
并令 $v$ 分量为零。两份的 $e$ 分量均为零。反射为 $\varphi\mapsto\varphi+\pi$，在 $k=1$ 的空间再乘 $-1$。它反射所有位置，保持 $d,v$，反转 $w$，且与角能量对易。

## 标架积分

对固定 $\varphi$，$(n,f)$ 仍是均匀正交标架，与 $\varphi$ 独立。对 $k=2,1$ 都有
$$
   \mathbb E[\cos(k\varphi)H_k(n,j)\mid n,f]
                       =\frac{k^2}{k^2+2}\,H_k(n,f) .               \tag{5}
$$
因为 $j$ 是将 $f$ 转回角 $\varphi$ 所得的向量，纯谐波展开中正弦项按偶性消失，余下由 (4) 给出。

根据 $n_i^2$ 选择一个坐标 $i$ 并观察 $r=f_i/n_i$。那么 $r$ 的边缘律为 $\beta$，并且
$$
 \boxed{\begin{aligned}
      \mathbb E[H_2(n,f)\mid r]&=-3\cos(4\theta)/40,\\
      \mathbb E[H_1(n,f)\mid r]&= 3\sin(4\theta)/20.
 \end{aligned}}                                                      \tag{6}
$$
验证时由置换对称性固定第一行，在均匀正交矩阵的分布上加权 $3n_1^2$。未加权前，第一行 $(x,y,z)=(n_1,f_1,(n\times f)_1)$ 在单位球上均匀。令 $t=x^2+y^2$。加权后 $t$ 与极角模 $\pi$ 独立，前者为 $\mathrm{Beta}(2,1/2)$，后者密度 $2\cos^2\theta/\pi$ 作用在 $(-\pi/2,\pi/2)$ 上。因此比值为 $\beta$，且 $\mathbb E t=4/5,\ \mathbb E t^2=24/35$。

固定第一行，其余两行各在正交圆上均匀。对任一这样的行 $(X,Y,Z)$，有
$$
   \mathbb E X^4=\frac38(1-x^2)^2,\quad
   \mathbb E X^3Y=-\frac38(1-x^2)xy,\quad
   \mathbb E X^2Y^2=\frac{(1-x^2)(1-y^2)+2x^2y^2}{8}.
$$
这是将两个坐标轴投影到该平面后做圆周积分。故 $H_2,H_1$ 的条件均值依次为
$$
      \frac18-x^2-\frac14y^2+\frac74 x^2y^2+\frac78x^4,\qquad
                      \frac74 x^3y-\frac34 xy .
$$
再代 $x=\sqrt t\cos\theta,\ y=\sqrt t\sin\theta$，用两个 $t$ 矩即得 (6)。

由 (4)–(6) 得到这两块对[角矩阵 (2)](example.md)的全部贡献。以下所有矩阵元均指相对 $d\beta$ 的密度。由于 $\varphi$ 与标架 $(n,f)$ 独立，$dd=1,\ vv=ww=L^2$，且 $vw=0$。另外
$$
       dv=-60\cdot\frac23\cdot\left(-\frac3{40}\right)c=3c,\qquad
       dw= 60\cdot\frac13\cdot\frac3{20}s=3s .                      \tag{7}
$$

## 其余两点块

先从目标矩阵中减掉 (7) 所在的两份完整贡献，再从 $vv,ww$ 各减 $4+2u$。剩余矩阵在 $(e,v,w)$ 上为
$$
    B(\theta)=
       \begin{pmatrix}
       1&2&0\\
       2&C-L^2-5-6c&-3s\\
       0&-3s&C-L^2-4
       \end{pmatrix}.
$$
取 $C=3700$，故正定。按[反例](example.md)第一块的办法，用 $0<\theta<\pi/2$ 上的均匀概率，三列取 $B^{1/2}$，$d$ 为零。标量概率为
$$
        \nu_\theta=\cos^2\theta\,\delta_{\tan\theta}
                      +\sin^2\theta\,\delta_{-\cot\theta} .
$$
此块角能量为零。因两点概率下 $1,r$ 已是标准正交基，(3) 去掉角导数后成立。

最后在 $v,w$ 各添一个 $\sqrt5$ 的常数块，用[连续剖面页](continuous.md)的区间变量 $\zeta$ 及同一角能量 $\int|\partial_\zeta z|^2\,3a^2da$，$a=\sin\zeta$。另加独立参数 $\theta\in(0,\pi/2)$，按
$$
                     (1-\cos(4\theta)/5)\,2d\theta/\pi
$$
取样。每个点用 $\nu_\theta$ 在 $r\mapsto ar$ 下的推前。对 $\theta$ 积分后正是连续剖面页的 $\nu_a$，所以两块合起来补回 $vv,ww$ 的 $4+2u$。令 $t$ 为缩放前的两个位置，$p(t)=g'(\lambda a t)$。径向导数和除以 $\lambda$ 后的角导数依次为
$$
          a\int t p(t)\,d\nu_\theta,\qquad
            \cos\zeta\int t p(t)\,d\nu_\theta .
$$
两者平方之和也是方差，因 $1,t$ 是两点标准正交基。所有两点块的反射都用 $\theta\mapsto\pi/2-\theta$ 并在 $w$ 的重数分量上乘 $-1$。这保持角能量。

## 质量与核验范围

令 $A$ 为各块角能量的直和算子，取[连续剖面 (2)](continuous.md)的径向闭型定义 $\mathsf M^2$。由 (4) 和各常数块，
$$
               A d=2d,\qquad A e=A v=A w=0.
$$
因此 $J_\ell,J_t,J_w$ 仍交织质量，且有全部谱支撑、$\mu(\{0\})=0,\ h=\kappa$。在圆上，固定标架后的读数是 $\varphi$ 的光滑乘子，(3) 又使其导数上盖对标架一致。在 $\lambda\downarrow0$ 时，读数与 $g(0)$ 之差仍至多 $\lambda\|g'\|_\infty$。因此各块乘积导数都可按连续剖面页的型域验证。将 (3) 和两点等式相加，得到 (1)。抛物线的速度等式也逐块成立。

(7) 和补充块一起恢复了[反例 (2)](example.md)的完整矩阵。故[完整核验](identity.md)一字不改地适用，其多项式恒等式对任意 $C$ 成立。这个实现避免了令不同两点权重沿角能量方向变化。三点块的权重 $n_i^2$ 在整个运动中固定，变动的是位置。

**剩余问题。** 式 (1) 只是一条内部二次型恒等式。未从上述模型得到局部测度网、半侧模作用或不同时空方向下的应力全通量，也未证明这种内部数据有相应的量子场论实现。
