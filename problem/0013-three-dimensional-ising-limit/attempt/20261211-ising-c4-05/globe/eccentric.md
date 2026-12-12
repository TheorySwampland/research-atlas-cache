# 偏心球壳互信息的统一量级

**ising-05，条件证明。** 使用[球面分隔 (1)](sphere.md)、[传递核 (1)](kernel.md)、[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[实场赔率](../../20261211-tangent-uniqueness/box/posterior.md)及另列的上游。全部长度用同一条实际磁切线的物理单位。记 $g_X(s)$ 为距离 $s$ 的磁二点平方根；场单位任意。

## 结论

小球半径 $r$、大球半径 $R$，球心距离 $c<R-r$。记
$$
      h=R-r-c,\qquad \lambda=\frac{R^2+r^2-c^2}{2rR}>1 .
$$
$I_X$ 为两面线性磁迹的经典互信息，等于小球内全部场与大球外全部场的互信息。常数对球心、半径、偏心率与实际切线一致，有
$$
 \boxed{\quad
    I_X(r,R,c)\asymp
     \begin{cases}
        (\lambda^2-1)^{-1}, & h\le r,\\[1mm]
        \big(g_X(h)/g_X(r)\big)^2, & h\ge r .
     \end{cases}\quad}                                             \tag{1}
$$
$\lambda-1=h(R-r+c)/(2rR)$。第一行给近接触时的量级，即使偏心率趋一亦有效。只得到与反演不变量的常数倍比较，不主张等值面本身是 $\lambda$ 的等值面。

## 单个片的上下界

设 $B$ 为大球外全部场，小球球面为 $\Sigma$，大球球心为 $o$。置 $d(x)=R-|x-o|$，$x\in\Sigma$。若一个小球内端或小球面片直径与其到 $B$ 的距离之比有固定上盖，则其与 $B$ 的联合律相对边际乘积密度有固定双向界。用格上实场赔率及有限分片，再传到场。若直径为 $s$，距离 $\ge t\gg s$，则对数密度上盖 $C g_X(t)/g_X(s)$，因原格一端接线上盖是 $C g_{\lfloor tN\rfloor}/g_{\lfloor sN\rfloor}$，$N$ 是格距倒数。取极限用轴向二点收敛。以上上盖在格上固定任何其它已知站后仍成立，两端取未给定部分。对连续场，下文涉及条件的**上盖**只在格上逐片求和后整体传递，避免先对任意极限条件律作同一断言。固定比时互信息有常数上盖，远端时有 $C(g_X(t)/g_X(s))^2$ 上盖，用卡方即可。

若两端各取磁窗加权平均 $U,V$，且联合律关于独立边际的密度 $k$ 至多 $C$，则
$$
        I(U:V)\ge (2C)^{-1}
                    \frac{\operatorname{Cov}(U,V)^2}
                         {\operatorname{Var}(U)\operatorname{Var}(V)} .
                                                                    \tag{2}
$$
确实 $x\log x-x+1\ge (x-1)^2/(2C)$ 于 $[0,C]$，而 $\operatorname{Cov}(U,V)$ 是 $k-1$ 与两份中心化磁窗之积在独立边际上的内积。若 $h\ge r$，取内球半径 $r/4$ 的磁平均，外侧在距最近点向外 $h$ 的位置取半径 $h/4$ 的磁平均。中心与支撑可在共轴直线上取定。跨距可比于 $h$，故协方差有 $c g_X(h)^2$ 下盖，两个方差至多为 $C g_X(r)^2,Cg_X(h)^2$，用二点正性与滑动幂。常数密度上盖与 (2) 得 (1) 第二行下盖，反向用前段。若 $h\le r$，在两侧最靠近处各放一枚半径 $h/4$、距边界固定倍 $h$ 的球，同样得到 $I_X\ge c$。

## 非均匀球帽

当 $h\le r$，有 $h\le d(x)\le h+2r\le3r$。令
$$
                   Q=\int_\Sigma \frac{dA(x)}{d(x)^2}.
$$
先取 $c_0>0$ 充分小，选极大不交的球帽 $\Sigma\cap B(x_i,c_0 d_i)$，其中 $d_i=d(x_i)$。因 $d$ 为一 Lipschitz，交叠的候选帽半径可比，固定倍放大已选帽覆盖全部 $\Sigma$，且每枚放大帽直径至多 $d_i/2$。原帽的面积为 $\pi c_0^2d_i^2$，故总数 $\le C Q$。格上用放大的帽依次揭示小球的完整分隔层，距外端保持 $c d_i$ 间隙。单步已知此前的站后，余下帽内站与 $B$ 的条件信息至多固定常数。先固定几何再送格距到零，按[传递核 (1)](kernel.md)或有限分类下半连续性即可得 $I_X\le C Q$。

下盖只需小球面一侧的稀疏探测。选 $K\gg1$ 固定，反复在剩余紧集中取 $d$ 最小点 $x_i$，从剩余集删去开球 $B(x_i,Kd_i)$。过程有限，因 $d\ge h>0$。按选择次序有
$$
               d_i\le d_j,\quad |x_i-x_j|\ge Kd_i\quad(i<j).
$$
每次所删部分对 $Q$ 贡献至多 $\pi K^2$，用这一部分上 $d(x)\ge d_i$。记所取点数为 $m$，故 $m\ge Q/(\pi K^2)$。

在 $x_i$ 邻近的球面帽 $\Sigma\cap B(x_i,\epsilon d_i)$ 上取磁平均 $U_i$，$\epsilon$ 取固定小常数。在大球外距 $x_i$ 为 $O(d_i)$ 处取半径 $d_i/4$ 的球中磁平均 $V_i$，沿从 $o$ 到 $x_i$ 的方向延长，若 $x_i=o$ 任选方向。两组相隔 $c d_i$，跨距至多 $C d_i$，方差上盖 $C_\epsilon g_X(d_i)^2$ 由球面面积行和及体行和给出。故 (2) 给 $I(U_i:B)\ge c_\epsilon>0$。

对 $i<j$，由 $d_j\le d_i+|x_i-x_j|$ 得 $U_j$ 支撑到 $U_i$ 支撑的距离至少 $K d_i/2$。于是对每个 $i$，
$$
              I(U_i:(U_j)_{j>i})\le C_\epsilon K^{-2\alpha},
$$
只在 $U_i$ 侧用单端小盒混合，另一端可同时读取整个远区。取 $K$ 使此量小于 $c_\epsilon/2$。按**反向选择次序**用链式法则，
$$
 \begin{aligned}
    I_X &\ge I((U_i)_{i=1}^m:B)
       =\sum_i I(U_i:B\mid (U_j)_{j>i})\\
       &\ge \sum_i \big[I(U_i:B)-I(U_i:(U_j)_{j>i})\big]
         \ge m c_\epsilon/2 .
 \end{aligned}                                                       \tag{3}
$$
外端始终使用同一份 $B$，$V_i$ 无须分离。由此得 $I_X\asymp Q$。

## 球面积分

取小球心为原点，$\theta$ 为 $x$ 与大球心连线方向的角。则
$$
  d(x)=\frac{R^2-r^2-c^2+2rc\cos\theta}{R+|x-o|}.
$$
分母在 $[R,2R]$，而
$$
 R^2\int_\Sigma\frac{dA(x)}
                  {(R^2-r^2-c^2+2rc\cos\theta)^2}
    =\frac{4\pi r^2R^2}{(R^2-r^2-c^2)^2-4r^2c^2}
    =\frac{\pi}{\lambda^2-1}.
$$
故 $Q$ 在右端与其四倍之间。这一步也适用于 $c=0$。结合 (3) 得 (1)。
