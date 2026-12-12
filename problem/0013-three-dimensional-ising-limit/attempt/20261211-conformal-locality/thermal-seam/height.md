# 双层核的法向变化与原磁核的圆盘积分

采用[两磁腿](pair.md)的记号及输入，$X,Y$ 为同一条实际磁切线的独立副本，$K(1)=1$，写

$$
 \gamma(h)=\sqrt{K(h)},\qquad k(r)=-K'(r)/r,\qquad
 c(h)=2\pi h K(h),\qquad V(h)=\int_0^h c(s)\,ds\asymp h^2 K(h).
$$

取 $G$ 为面差场光滑实柱函数，窗实、光滑、紧支，所有正阶导数有界，要求

$$
                 |\nabla_w G(d)|\le f(w)
                        \quad\text{对任意实输入 }d ,              \tag{1}
$$

其中 $f$ 非负、光滑、紧支。可先取奇部。下文不需 $G$ 递增。用 $x=(z,h),\ y=(z',t)$，$h,t>0$。则在[两个局部条件估计](label.md)和[删图半径 (2)](radius.md)的前提下，

$$
 \boxed{\quad
 |\partial_{x_3}C_G(x,y)|
    \le C\int_P h k(r)\left(1+\frac{\gamma(t)}{\gamma(r)}\right)
                   f(w)\,d^2w,\qquad r=|x-(w,0)|.
 \quad}                                                         \tag{2}
$$

$C$ 不依赖 $G$ 的高阶导数、窗数、分辨率或位置。交换 $x,y$ 给另一条。特别地，

$$
 \begin{aligned}
 \sup_{z,z'} |\partial_{x_3} C_G((z,h),(z',h))|
                         &\le C c(h)\|f\|_\infty,\\
 \int_{\mathbb R^2}\sup_{z'} |\partial_{x_3} C_G((z,h),(z',h))|\,d^2z
                         &\le C c(h)\|f\|_1.                       \tag{3}
 \end{aligned}
$$

所以 $C_G((z,h),(z',h))$ 在 $h\downarrow0$ 一致有极限，记为 $C_{G,0}(z,z')$，且

$$
 \boxed{\quad
   \sup_{z,z'} |C_G((z,h),(z',h))-C_{G,0}(z,z')|
                              \le C V(h)\|f\|_\infty .
 \quad}                                                         \tag{4}
$$

由[热尺度](pair.md#取极限与短对)，$V(h)/A(h)\lesssim h^{2-d_*}$，其中 $d_*<2$。因此在 $|z-z'|\asymp h$ 附近，(4) 对高度变化比单用热碰撞多一个严格幂。这里没有在 $z,z'$ 任意接近时换成水平差商。

## 带宽远窗的标定

先固定物理位置。根用非负面概率窗 $\rho_L$，由一枚光滑窗按 $L$ 倍放大，支于面内 $[L,2L]$ 环带。置

$$
 A_L=X(\rho_L)+Y(\rho_L),\qquad
 b_L=\int_P \rho_L(o) K(|o|)\,d^2o\asymp K(L).
$$

$E[A_L X(x)Y(y)G(D)]/b_L$ 趋于 $C_G(x,y)$。见[固定宽远窗](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)所用的[有号投影](../../20261211-tangent-uniqueness/higher/signed.md)，这里对距原点 $[L,2L]$ 的各个根先用同一相对误差，再正权平均。远距离时 $A_L/b_L$ 可先投至包住全部局部读数的固定大壳，上确界一致有界。取得切线时，原格磁单位 $u_R\asymp1/g_R$，$b_L\asymp u_R^2 g_{LR}^2$，$R$ 是一单位长度的格点数。

## 删图后另一层的一枚点

在 $(w,0)$ 处先取高度 $\epsilon>0$，$\epsilon\ll h$。按[单流删除](../choice/magnetic/delete.md)，在 $x$ 与 $w'=(w,\epsilon)$ 取两枚反号磁腿后，将第一层的面自旋换成删图表 $\Sigma$。记

$$
 B_{L,x,w',y}(H)=
   \frac{E[T_x T_{w'} A_L\,Y(y) H(D)]}
                     {b_L E[T_x T_{w'}]} ,
 \qquad T_x=(X(x)-X(\theta x))/2 .
$$

此式的分母中 $T$ 的期望是未改动图的普通二点。$H$ 是只读差表的有界连续柱函数，先设 $|H|\le1$。对 $L$ 远大于全部位置的模，有

$$
          |B_{L,x,w',y}(H)|\le C\left(1+\gamma(t)/\gamma(r)\right).
                                                                    \tag{5}
$$

证明时固定 $x,w',y,L$，先用给出磁切线的原格。以 $N\asymp LR$ 表远窗距离，其面积权归一，各格权至多 $C/N^2$。$x,w'$ 的格点距离 $l\asymp rR$，高度分别 $a\asymp hR,b\asymp\epsilon R$。取 $\epsilon$ 小于 $h/10$，两高度至多为距离的两倍。全部固定位置先取自由耗尽。每份 $K$ 的删图在第一层删 $K\cup\theta K$，$H$ 只读两层的差表，删去的站均不在面上。在[局部删图 (4)](label.md)取 $s=L(K)+2$，得到删图权下的上界

$$
      C\frac{u_R^2g_N^2}{b_L}
           \left(1+g_{tR}/g_{\min(s,N)}\right).
$$

加二用于容纳相邻边。两枚反号腿自己的磁单位同时出现在分子、分母，在此已约去。用[半径稿 (2)](radius.md)对删图权求和并按总质量归一。总质量在充分晚网格至少为 $c (ab/l^2) g_l^2$，因为在固定 $x,w'$ 先取网格极限，归一二点趋于

$$
   \tfrac12\big(K(|x-w'|)-K(|x-\theta w'|)\big)
                      \asymp h\epsilon K(r)/r^2 .
$$

这里及下文用 $-K'(r)\asymp K(r)/r$，来自径向凸性和两侧滑动幂，见[反号端点稿 (4) 后](../../20261211-ising-c4-10-replica-coupling/energy/normal.md)。固定 $\epsilon$ 的充分晚门槛可依赖位置。故所得上盖为 $C(1+g_{tR}/g_l)$，传极限为 (5)。

原格应用 (4) 时只需对 $L(K)<cN$ 的有限多个半径档取自由耗尽上极限。其余一次使用[局部删图 (3)](label.md)的大半径版本与[尾 (1)](radius.md)。$Y(y)$ 为一枚面外单点，可先给定它周围远离面和根的壳再传极限。$T_x,T_{w'}$ 的两点也分别如此。按分离小壳逼近和固定窗的 Wick 截断，极限就是上式的 $B$。这一论证没有给定删图后使用原格的点核连续性。

## 法向微分

将 $x$ 向上平移，等价于在第一层把面腿和远根一起向下平移。固定 $L$，由[反号法向公式 (6)](../../20261211-ising-c4-10-replica-coupling/energy/normal.md)得到

$$
 -\partial_{x_3}
       \frac{E[A_L X(x)Y(y)G(D)]}{b_L}
 =\int_P h k(r)\,
      \lim_{\epsilon\downarrow0}
       B_{L,x,w',y}(\nabla_w G)\,d^2w+E_L .                       \tag{6}
$$

$E_L$ 为法向导数落在 $X(\rho_L)$ 的项，另一个远根 $Y(\rho_L)$ 不动。此式只把 $x$ 的导数分给第一层的面腿。$E[T_xT_{w'}]/\epsilon\to h k(r)$。带 $X(\rho_L)$ 的一次远根插入不会改变该公式，带 $Y(\rho_L)$ 的项先把整份第二层当作独立因子。$E_L$ 用相同删除展开后没有剩余远腿。$\operatorname{supp}\rho_L$ 上 $h k(|x-o|)\le C hK(L)/L^2$，删图与完整图的面窗有同一固定阶 Wick 上界，$Y(y)$ 用自身固定小壳预测，故 $|E_L|\le C_{G,y}h/L^2$，在固定位置紧集上一致，$t$ 离零。此处允许常数依赖 $G$。

说明 (6) 超出柱多项式的部分。对多项式，先做分离点平移，再对法向长度积分，以单流删除后的剩余面窗 Wick 界去掉各碰撞带，照法向公式原证。对三角多项式逐项求和，因固定窗线性组合的各个绝对指数矩一致有界，保留远腿和 $Y(y)$ 时可先用面外壳与 Cauchy。再对有限坐标上的光滑紧支函数作 Fourier 反演，纯虚指数的模为一，右侧为一次导数，所需 Fourier 权可积。固定 $L,h,t$ 时上述 $B$ 对有界测试的总变差也可直接由删图后的 Wick 界与点壳给出，其常数允许依赖这几项。最后对原柱函数作增大截断，函数至多线性增长，一次导数统一有界，固定窗尾由同一删图矩上盖消去。所有取导可先在面外紧高度段作分布导数。面外点通过小壳的平移核光滑，故左端为普通导数。

先用 (5) 估计右端，再送 $L\to\infty$。可先对法向长度积分，故不要求 $B$ 对 $L$ 单独收敛。得到 (2)。所有界对每一个 $x,y$ 都成立，即使 $x=y$，因为两层的面外插入互不相干。

## 面积积分

直接对 (2) 内核积分，有

$$
 \begin{aligned}
 \int_{\mathbb R^2} h k(r)\,d^2z &=2\pi h K(h),\\
 \int_{\mathbb R^2} h k(r)\,\gamma(t)/\gamma(r)\,d^2z
                &=4\pi h\gamma(t)\gamma(h).
 \end{aligned}
$$

第二式由 $-K'/\sqrt K=-2\gamma'$ 得到。取 $t=h$ 即得 (3)，再用 $C_G$ 反对称及 $c$ 在零可积得到 (4)。同理，对任意非奇异线性变换 $M$，

$$
 \int |C_G((z,h),(Mz,h))-C_{G,0}(z,Mz)|\,d^2z
                \le C (1+|\det M|^{-1}) V(h) \|f\|_1 .           \tag{7}
$$

这条上界允许近于恒等的 $M$，并未得到额外的 $\|M-I\|$。正是这个因子会在[切向读数](curl.md)中出现。
