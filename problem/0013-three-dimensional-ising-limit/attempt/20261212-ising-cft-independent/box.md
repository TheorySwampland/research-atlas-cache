# 自由盒中已有与有序相同量级的二点

本页加强[有序相下界](cold.md)。约定同该页，$R$ 先取充分大的二幂。对固定 $0<\tau\le\tau_0$，有常数 $A,c_\tau>0$，使降温的最近邻自由盒
$$
  \boxed{\qquad
     G_{\beta_c+\tau/\mathcal T_R,\ B_{\lceil A nR\rceil}(0)}^{\rm f}
                   (0,n R e_1)\ge c_\tau q_R
                    \qquad(n\ge1,\ n\ \text{整数}).
       \qquad}
 \tag{1}
$$
$A,c_\tau$ 无须随 $n,R$ 改变。更强地，只在[周期小盒中心](mass.md#周期排列的临界内盒)增键即可。这里对有限盒直接证明，不从无限体序参量猜测有限盒松弛速度。

## 有自由边界时的粗格镜像序

对固定中心 $0$ 的自由立方体，内部用周期中心增键模型，截在边界处的键按其在无限图中的强度限制。记
$$
         h_{L,\theta}(n)=q_R^{-1}
             G_{\theta,B_{LR}(0)}^{\rm f}(0,nR e_1),
                          \quad n\le L .
$$
则[镜像序 (2)](surface.md)的坐标上界仍成立，在一范数不超 $L$ 时下界也成立。事实上对 $x_i=kR/2$ 或 $x_i-x_j=kR$，$k\ge0$，把不含中心的一侧镜到含中心侧，远侧立方体的像包含于近侧。斜面时，远侧 $x_i-x_j\ge kR$ 的两坐标换为 $x_j+kR,x_i-kR$，仍在原范围。缺失的点可加成孤立站。成对边的近侧强度至少为远侧强度。把每一对自旋写成 $V+U,V-U$，相应指数中除了同类积的非负系数外，异类积的系数是两侧强度之差，也非负。镜面点同理。均匀自旋求和每个展开单项式非负。原点与测试点在近侧时，二点差有非负系数展开。因此可把多余坐标置零，并可沿斜镜把两坐标合并成一范数。原点若在镜上，用对称性即可。任一粗格角点为中心的盒由平移得同一比较。

当 $L\ge A_0 n$，有
$$
            c n^{-2\beta}\le h_{L,\theta}(n)\le C .
 \tag{2}
$$
下界用临界自由盒，齐次全格减去大盒正壁均值积，见[内盒 (1)](interior.md)的首段，在精确临界用全尺度磁幂即可。上界仍用粗格角点附近的临界盒。$A_0$ 充分大固定。

## 比较不同半径盒中的磁腿

固定大整数 $B\ge\max(12,3A_0)$，$n\ge256$，目标图取 $B_{BnR}(0)$。以粗格为单位，取 $x=0,y=ne_1$，沿横向 $|w|_\infty\le n/64$、纵向 $\lceil n/8\rceil\le j\le n-\lceil n/8\rceil$ 的平行线。记 $U_j,V_j$ 为两个端点到 $(j,w)$ 的磁腿除以 $q_R$。写
$$
       H_n=h_{(B-1)n,\theta}(\lceil9 n/16\rceil),\qquad
       L_n=h_{(B+1)n,\theta}(\lfloor13 n/16\rfloor).
$$
以各端点为中心，包含于目标图和包含目标图的两种立方体分别给下界与上界，GKS 只改外部。**每一个** $j$ 处至少有一条腿大于等于 $H_n$，因为到较近端点的一范数至多 $n/2+2n/64$。起点有 $U\ge H_n,V\le L_n$，终点反过来，因到远端的最大范数至少 $\lfloor13n/16\rfloor$。另有 $h_{Bn,\theta}(n)\le L_n$。

在第一象限写 $(U_j,V_j)=r_j(\cos\varphi_j,\sin\varphi_j)$。因 $r_j\ge H_n$ 且任意两角差的绝对值至多 $\pi/2$，
$$
 \sum_j |U_j V_{j+1}-V_j U_{j+1}|
   \ge \frac2\pi H_n^2
          [\arctan(H_n/L_n)-\arctan(L_n/H_n)]_+ .
 \tag{3}
$$
这一步无需第二端的角点磁腿在目标图内单调。$s\ge1$ 时 $s(\arctan s-\arctan(1/s))\ge c\log s$。相加 $c n^2$ 条线，使用[单胞偏导](cell.md)的增键版并除以目标二点，
$$
       \partial_\theta\log h_{Bn,\theta}(n)
                    \ge c n^2 H_n\, [\log(H_n/L_n)]_+ .
$$
实际偏导只选取以所用粗边起点为最小角的胞。它们彼此不同，且外端与盒壁在每个胞的 $0.9R$ 缓冲外。

## 连锁求和

由 (2) 及积分，
$$
       \int_0^\tau [\log(H_n/L_n)]_+\,d\theta
                     \le C(1+\log n)n^{-2+2\beta}.
 \tag{4}
$$
取 $n_0=256$，$n_{i+1}=\lceil4 n_i/3\rceil$。逐步有
$$
    (B-1)n_{i+1}\ge(B+1)n_i,\qquad
      \lceil9n_{i+1}/16\rceil\le\lfloor13n_i/16\rfloor,
                 \qquad H_{n_{i+1}}\ge L_{n_i}.
$$
最后一项由增域及同图轴向单调性。故相加 (4)，得 $\int_0^\tau\log(H_{n_0}/L_{n_j})\,d\theta\le C$，右侧全程一致。$H_{n_0}\ge c$，$L_{n_j}$ 随参数增大，故 $L_{n_j}(\tau)\ge c e^{-C/\tau}$。对一般 $n$，取首个 $\lfloor13 n_j/16\rfloor\ge n$，扩大外盒至 $A n$ 再缩短轴距即可，$A$ 可取固定大常数。由此证 (1)。
