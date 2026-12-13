# 直线上的最低奇初级恰有自旋正负二分之一

在[最低奇态](line-leading.md)的同列 E 及格上候选输入下，使用单位二点归一的体磁场 $\sigma$（相应同倍改变线外读数），$s=\Delta_\sigma$。则
$$
       \boxed{\quad m=\tfrac12,\qquad
               s+\nu\le d_*<s+1,\qquad \nu>0 .\quad}                        \tag{1}
$$
这对指定的同一实际共形场是条件结论。没有给格点标度指数的数值。

## 单点读数和角序

沿用[径向空间 (1)](line-radial.md)。球内避开轴线的单磁点向量可由小窗取得。确实以固定小盒的正图表将磁点投影到盒面，代价 $C g_{cR}$，对两点的投影差另有相对连续模，见 t16v [面迹 (6)](../20261211-tangent-uniqueness/fk/trace.md)所用的有号端点估计。具体地，原格上对任意外部资料，以原格磁首项代替两近点处的自旋，系数同为一，误差为 $C g_{cR}(|x-y|/(cR))^\eta$，由[有号磁首项 (2)](../20261211-tangent-uniqueness/higher/signed.md)直接给出。任意壁条件下都成立，取外端为单个图样指标即可。两枚互离点各自投影，因而格上二点在分离紧集有连续极限，以磁窗弱极限识别。与反演像分开的微小窗于是按反射内积 Cauchy，得点向量。[磁矩阵元 (4)](line-leading.md)也可逐点读。

在垂直于轴的平面 $z=0$，令 $0<r<1$，记 $C(r,\theta)$ 为半径 $r,1$ 两点、角差 $\theta$ 的带线磁二点。取 $\theta=0$ 时同侧的标架，绕一周反号。由几何协变，$C$ 偶且反周期。记
$$
              C_0(r,\theta)=(1-2r\cos\theta+r^2)^{-s}.
$$
[折叠 (2)](line-fold.md)及[有号比较 (3)](signed-even.md)给
$$
 \begin{aligned}
    C(r,\alpha-\beta)\pm C(r,\alpha+\beta)
        &\ge C_0(r,\alpha-\beta)-C_0(r,\alpha+\beta)>0,
                                       &&0<\alpha,\beta<\pi,\\
             |C(r,\theta)|&\le C_0(r,\theta).
 \end{aligned}                                                             \tag{2}
$$
特别 $C(r,\theta)$ 随 $\theta\in[0,\pi]$ 严格下降，$\theta=\pi$ 时为零。比较 $0\le\theta_1<\theta_2\le\pi$ 时取 $\alpha=(\theta_2+\theta_1)/2,\ \beta=(\theta_2-\theta_1)/2$。

径向谱分解给
$$
        C(r,\theta)= b^2 r^{d_*-s}\cos(m\theta)
                               +O(r^{d_*-s+\gamma_0}),\qquad
        C(r,0)\ge b^2 r^{d_*-s}.                                            \tag{3}
$$
第二式对所有 $0<r<1$。在半径 $\sqrt r$ 的点上取 (1) 的径向反射配对，另一点在同半径转角 $\theta$，反演因子与恢复 $r,1$ 两个半径的伸缩因子抵消，故角差零时就是点态的范数平方。最低投影给所示首项。固定 $\rho_0<1$，从 $\rho_0$ 用 $P_t$ 缩到 $\sqrt r$，更高谱的正隙给对角度一致的余项，$\gamma_0>0$。由 (2) 的非负性，$\cos(m\theta)$ 在 $[0,\pi]$ 非负，故 $m=1/2$。

## 严格排除上端点

(2) 的加号右侧在 $r\downarrow0$ 时为 $4sr\sin\alpha\sin\beta+O(r^2)$。故 $d_*-s\le1$。若等号成立，先送 $r$ 趋零，然后令 $\alpha,\beta\uparrow\pi$，得到
$$
       2 b^2\cos(\alpha/2)\cos(\beta/2)\ge4s\sin\alpha\sin\beta,
               \qquad b^2\ge 8s .
$$
而 (2)–(3) 在同角给出
$$
             b^2\le \inf_{0<r<1}\frac{(1-r)^{-2s}}r
                     =\frac{(1+2s)^{1+2s}}{(2s)^{2s}}<8s .                \tag{4}
$$
末步在 $s=1/2$ 两边相等，左式对数导数 $2\log(1+1/(2s))<1/s$。这给严格矛盾。下端正隙已由[逐层裂缝损失 (2)](line-radial.md)得到。

## 其余半奇整数

每个正半奇整数 $l$ 也都在单磁场产生的径向空间出现，未判定其最低维数。将 (2) 第一式取 $\alpha+\beta=\pi$，得 $C(r,\theta)\ge C_0(r,\theta)-C_0(r,\pi)$ 对 $0\le\theta<\pi$。当 $r\uparrow1$，$\int_0^\pi C(r,\theta)\cos(l\theta)\,d\theta$ 严格为正。事实上原点附近余弦大于一半，$s>1/2$ 使这一段积分发散，其余固定远段由 (2) 一致有界。由角度反射配对，积分正比于转动频率 $\pm l$ 的点态投影范数平方。故各频率均有非空离散谱。
