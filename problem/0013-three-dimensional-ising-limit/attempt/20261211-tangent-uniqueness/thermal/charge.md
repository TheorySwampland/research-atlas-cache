# 自旋场切线上的归一化远端热响应

使用[热秩一](rank.md)和[热响应两端幂界](wedge.md)。写 $X_R(x)=u_R\sigma_{\lfloor Rx\rfloor}$ 为格胞密度，$u_R\asymp1/g_R$，沿给定尺度列取得磁切线 $X$。允许固定非零常数倍。选非负光滑紧支概率密度 $\phi$，令 $\phi_y(x)=\phi(x-y)$，记
$$
       \lambda_R=L\big(X_R(\phi)^2\big),\qquad
       \Lambda_X(F)=\lim_{|y|\to\infty}
          \frac{\operatorname{Cov}(F,X(\phi_y)^2)}
               {\operatorname{Cov}(X(\phi)^2,X(\phi_y)^2)} .        \tag{1}
$$
$L$ 是[原格热泛函](rank.md)，$F$ 读固定有界区内的磁场。则 $\lambda_R\asymp P(1,R)^{-1}$，(1) 的极限存在，且
$$
    |\Lambda_X(F)|\le C_D E|F|,\quad
    \Lambda_X(1)=0,\quad \Lambda_X(X(\phi)^2)=1,\qquad
    \Lambda_X(F)=\lim_{R\to\infty} L(F_R)/\lambda_R .                \tag{2}
$$
第一式对 $D$ 上所有可积读数成立。末式沿所给尺度列，先对有界连续磁柱函数及其乘固定磁多项式、实源指数成立。该热响应平移不变，其值由磁切线决定。反过来，对任一固定有界开区，知道
$$
                        H_X(f)=\frac{\Lambda_X(e^{X(f)})}
                                             {E e^{X(f)}}           \tag{3}
$$
在该区内任意小的非负光滑源上取值，即可恢复该区内的全部场律。最后一项与[磁响应恢复](../transport/charge.md)平行，热方向在零源的一阶导数为零，须另证小正源的导数有严格下界。

## 两个相距有限的磁点

由[热秩一稿的极限定义](rank.md)，取两个固定格点 $i\ne j$，$d=|i-j|_\infty$。它们的自旋积与第 $N$ 枚外体窗乘积的协方差由[分离稿](separation.md)可比于 $p_{i,j}(r_N)$，其中 $r_N$ 为外窗尺度。用[准乘](product.md)并除以最近邻的同一量，得到
$$
              L(\sigma_i\sigma_j)\asymp q_d/P(1,d).                \tag{4}
$$
重合时为零。常数不依赖格点。于是 $\lambda_R$ 的上界由[热秩一 (2)](rank.md)及二点行和得到，下界取 $\phi$ 正的一对分离子盒应用 (4) 即可。

在任意固定有界范围内，格胞核
$$
                   A_R(x,y)=\lambda_R^{-1} L(X_R(x)X_R(y))
$$
一致有界。对两个不同格胞且 $d\le R$，它与
$$
                         (q_d/q_R)P(d,R)
$$
可比。由[下幂与上幂](wedge.md)，有
$$
          c(d/R)^{1-\gamma}\le A_R(x,y)\le C(d/R)^\gamma .         \tag{5}
$$
离开对角时，在任一固定有界范围内有正的上下界。故只要 (2) 得证，$\Lambda_X(X(g)X(h))$ 就有一枚由 $X$ 确定的核 $A_X(x,y)$。对 $0<|x-y|\le1$，它几乎处处满足 (5) 中以 $|x-y|$ 代 $d/R$ 的上下界。这里无需已知缩放指数。

## 传递到切线

取 $F_R$ 支撑于固定有界物理区 $D$，取 $|y|$ 足够大。[两端热秩一 (3)](rank.md) 给
$$
 \left|
 \frac{\operatorname{Cov}(F_R,X_R(\phi_y)^2)}
      {\operatorname{Cov}(X_R(\phi)^2,X_R(\phi_y)^2)}
          -\frac{L(F_R)}{\lambda_R}
        \right|\le C_D |y|^{-\gamma} E|F_R|.                       \tag{6}
$$
其中分母与 $P(R,\lfloor R|y|\rfloor)^2$ 可比。上界用两端缓冲，下界可在两个窗内各取一对有正权的分离子盒，逐项用[两端乘积比较](product.md)和 GKS。格胞中心取整只改变固定倍数。

先固定 $y$，分母一致有正下界。由磁矩及一致指数矩可沿切线传递协方差，再取 $|y|\to\infty$，得到 (1)、(2)，且误差如 (6)。在固定有界区，右边的一阶范数控制允许由柱函数延到 $L^1$。具体地，(6) 和 (2) 的格侧上界首先给出远端协方差泛函在柱函数上的同一连续界。由条件期望，它的有界密度表征对所有可积函数仍成立，任取 $L^1$ 逼近即可。平移不变性可直接由原格 $L$ 平移不变和光滑窗平移的连续性得到，固定平移先取到最近格点。对任意固定的非负测试乘积，$\Lambda_X$ 非负，因为格侧的标准外窗是非负权自旋积之和，可逐项用 GKS。该结论包括任意阶，自旋翻号使奇数阶为零。

## 从小正源的热响应恢复场律

令 $M(f)=E e^{X(f)}$。在任一固定有限维源空间，$M$、$\Lambda_X(e^{X(f)})$ 在实域均为解析函数。写
$$
        D\log M(f)[g]=\int m_f(x)g(x)\,dx,\qquad
        D H_X(f)[g]=\int s_f(x)g(x)\,dx .
$$
对非零非负固定源 $f$ 及充分小的 $t>0$，在任一固定有界盒 $D$ 内，
$$
             0\le m_{tf}(x)\le C_f t,\qquad
             c_{f,D}t\le s_{tf}(x)\le C_{f,D} t
                          \quad\text{几乎处处}.                    \tag{7}
$$
第一项由 GHS 和二点行和。对第二项，先看非负方向 $g$。令
$$
                  B_t(g)=\Lambda_X(e^{tX(f)}X(g)).
$$
展开指数，逐项非负，故 $B_t(g)\ge t\iint f(z) A_X(z,x)g(x)\,dzdx\ge c_{f,D}t\int g$，最后由 (5) 及远离对角的正下界得到。又有 $B_t(g)\le t B_1(g)$ 于 $0<t\le1$。对 $g$ 支撑在 $D$ 中，$B_1(g)\le C_{f,D}\int g$。取单位小球中所有平移 $y$，令 $f_*$ 为非负光滑紧支函数，支配全部平移 $f_y$。由平移不变性及逐项非负，
$$
 B_1(g)\le \Lambda_X(e^{X(f_*)}X(g_y)).
$$
对 $y$ 在单位球取平均，平均窗的上确界至多 $C\int g$，支撑固定。由 (2)、Cauchy 和二点行和得到上界。故 $B_t$ 有相应的有界密度。最后 $M(tf)=1+O(t^2)$，$H_X(tf)=O(t^2)$，而
$$
              D H_X(tf)[g]=B_t(g)/M(tf)-H_X(tf)\int m_{tf} g .
$$
这证明 (7)。

取任意光滑紧支的 $b$，令 $\phi_{h,x}(z)=h^{-3}\phi((z-x)/h)$。由[短点对自平均](../entropy/recovery.md)，
$$
              \int b(x)[X(\phi_{h,x})^2-E X(\phi_{h,x})^2]\,dx
                                    \longrightarrow0\quad\text{于 }L^2 .
$$
将 $\Lambda_X(e^{X(v)})=H_X(v) M(v)$ 沿 $\phi_{h,x}$ 求两次导数，再对 $b(x)$ 积分。两边可以减去同一方差项，乘实指数后刚才的误差在一阶范数趋零，(2) 仍然适用。一次导数的乘积用 (7) 和磨光收敛。因此
$$
      \lim_{h\downarrow0}\int b(x)D^2H_X(tf)[\phi_{h,x},\phi_{h,x}]\,dx
                          =-2\int b(x)s_{tf}(x)m_{tf}(x)\,dx .       \tag{8}
$$

若两条切线在某个开区全部小非负源上的 (3) 相同，由非负方向右导数及其线性延拓，$s_{tf}$ 与 (8) 左侧都相同。对 $b$ 只取开区内紧支。由 (7) 得出两者 $m_{tf}$ 一致。沿 $tf$ 积分得出 $M(tf)$ 一致。对任意有限枚非负测试，使用有限维解析性即得全部联合律，再把有号测试分解为非负测试之差。这证明恢复结论。此处仍缺不同原格尺度下 (3) 实际一致的估计。
