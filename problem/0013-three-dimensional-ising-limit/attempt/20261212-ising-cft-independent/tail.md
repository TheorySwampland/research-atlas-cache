# 降温正相的截断二点在三维求和

接[大块偏差 (1)](droplet.md)与[温度平均 (1)](plateau.md)。沿原列，$t\in I\Subset(0,\infty)$ 为降温，$l=\lfloor R\rfloor$，
$$
     C_R(z;t)=u_R^2\langle\sigma_0;\sigma_z\rangle^+_t,\qquad
     w_A(r)=\exp[-A\sqrt{\log(2+r)}].
$$
存在常数 $A,C$ 只依赖此紧段及输入，使充分大 $R$ 后
$$
   \boxed{\quad
      \int_I R^{-3}\sum_{z\in\mathbb Z^3}
                    w_A(|z|/R) C_R(z;t)\,dt\le C .
      \quad}
 \tag{1}
$$
因此可用任意小负幂代替权。由轴向反射与二幂壳，还得
$$
           \int_I C_R(nl e_1;t)\,dt
                         \le C n^{-3} e^{C\sqrt{\log(2+n)}}.
 \tag{2}
$$
这把[旧稿 (3)](plateau.md)的截断平面和提高到略带权的体和，尚未去权、去温度平均或取得指数率。以下另给正场趋零的改进。

## 用大块的平方做偶检验

取 $a>0$ 为 $\inf_I M_X/2$，记 $U=A_K$ 为[大块磁化](droplet.md)，$B_y=u_R\sum_{x\in Q_l(y)}\sigma_x/|Q_l|$ 是远处小块磁化，$|y|_\infty\ge (4K+20) l$。固定 $e$ 为原点水平键。由 FKG，
$$
 \begin{aligned}
  2a\operatorname{Cov}_+(U,B_y)
    &\le \operatorname{Cov}_+(U^2,B_y)
          +|\operatorname{Cov}_+((a-U)_+^2,B_y)| \\
    &\le C e^{C K}\lambda_R\operatorname{Cov}_+(A_e,B_y)
                                     +C e^{-c K^2}.
 \end{aligned}                                                      \tag{3}
$$
首步用 $(U-a)^2=(U-a)_+^2+(a-U)_+^2$，第一项递增。偏低部分用[面积上盖](droplet.md)、共同八阶矩和 Cauchy，$\|B_y\|_2$ 一致，故无需直接计单站代价 $u_R$。

说明偶部的比较。在有限正边界盒将 $\operatorname{Cov}_+(\cdot,B_y)$ 对偶读数看成一族非负外键方向，另一端为正鬼点。对距离介于 $c_0 l$ 与 $2Kl$ 的任意一对 $x,x'$，$x,x'\in Q_{Kl}$，两点先把其中一端固定，将另一端沿避开固定端且有小固定比例 $l$ 缓冲的路移动到距它约 $l/4$。只需 $O(K)$ 个[线性 Harnack (1)](transport.md)盒。再按同稿第二行用重叠小步把这枚分离对整体移到原点附近，至多 $O(K)$ 步。每步允许把盒半径改固定倍，保持远磁标记与鬼点均在完整盒外。用[变温热差 (1)](response.md)即得
$$
    u_R^2 \operatorname{Cov}_+(\sigma_x\sigma_{x'},B_y)
                    \le C e^{C K}\lambda_R\operatorname{Cov}_+(A_e,B_y).
$$
距离小于 $c_0 l$ 的对按总和处理。以 $O(K^3)$ 枚半径 $3c_0 l$ 的盒覆盖近对，$c_0$ 固定小。每盒归一磁平均平方有共同一阶矩上盖。按[外键传递 (1) 的一阶矩版](transport.md#两个内点)，其协方差由同盒标准分离对除以 $q_R$ 支付，再作刚才的移动。这里取离边界有余量的稍大盒，近对均同号，重复覆盖只加上盖。加回体积平均的权再耗尽，证明 (3)。

## 将温度积分花在每个远点一次

左侧取 $y$ 落在 $2^j l\le |y|_\infty<2^{j+1}l$。选
$$
                K=\lceil b\sqrt{j+1}\rceil ,
$$
$b$ 充分大，$j\ge j_0(b)$。由[反射夹逼](plateau.md#以无穷远为第二端)左边协方差至少是 $C_R(2^{j+4}l e_1;t)$。同时有
$$
       \int_I R^{-3}\sum_y\lambda_R
                         \operatorname{Cov}_+(A_e,B_y)\,dt\le C .
 \tag{4}
$$
确实先对有限多相对位移求和，利用平移不变性换成固定原点自旋与平移键配对。在有限正盒对 $u_R\langle\sigma_0\rangle$ 取 $t$ 导数，保留这些键，其余由 GKS 非负。积分后耗尽得到上盖，键按一个方向计需乘三。平均 $B_y$ 的总系数是 $u_R$。最后增大相对位移范围。

在每一壳用 (3)，乘 $e^{-C' K}$ 使第一项系数有共同上界。误差在 $R^{-3}$ 计数下至多 $C2^{3j}e^{-c b^2 j}$，先取 $b$ 使可求和。由 (4) 得
$$
      \int_I\sum_{j\ge j_0}2^{3j}e^{-C''\sqrt j}
                            C_R(2^{j+4}l e_1;t)\,dt\le C .
$$
反射夹逼后移固定多档即可得 (1)–(2)，有界尺度部分由局部行和。对极限正支的单位平滑窗平移协方差同样成立，非负及 Fatou 即够。

## 小正场

在[磁压单位](magnetic.md)有
$$
        \int_I [m_R(t,s)-m_R(t,0)]\,dt
                      \le C s\exp(C\sqrt{1+|\log s|}),\qquad 0<s\le1 .
 \tag{5}
$$
用正场和零场正相的单调耦合，$U_s\ge U_0$。平方差分解如 (3)，得
$$
    2a[m_R(t,s)-m_R(t,0)]\le E_s U^2-E_0 U^2+C e^{-c K^2}.
$$
先只在 $Q_{(4K+20)l}$ 之外增场，以同一偶部移动比较，$E U^2$ 的差至多 $C e^{C K}\lambda_R d_R(t,s)$，$d_R(t,s)$ 是[磁场能量差 (4)](plateau.md)。补加内场用磁矩一致上盖和体积，至多 $C (1+K)^3s$。具体沿路用 $U^2$ 和内场源的协方差，$U$ 各阶矩有界，源分成单位盒求和，磁化和中心化磁矩由[有场小盒](magnetic.md#小盒与边界费用)控制。最后对 $t$ 积分，取 $K=\lceil b\sqrt{1+|\log s|}\rceil$，证 (5)。这项不把 $\partial_s m_R(t,0)$ 当成在 $t$ 上已有统一积分界。
