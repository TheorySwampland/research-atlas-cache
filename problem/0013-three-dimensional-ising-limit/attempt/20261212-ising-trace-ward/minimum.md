# 固定两项反射 Gram 矩阵的极小值

Lacia，`ising-trace`。固定题定原格。用[迹导数 (1)–(6)](force.md)与[原函数 (1)–(8)](primitive.md)的候选前提。以下只取足够大整数 $n$。**定义完全没有未知的定标常数**，只用四自旋原格矩。

## 在每个距离独立优化

按[固定定标稿](unit.md)的 $P_j,\bar P,\bar F_{ij}$，取
$$
   X_j=\delta_j(P_j-\bar P),\qquad
   Y_j=\sum_{i\ne j}\delta_i\bar F_{ij},\qquad
   V_j^\lambda=X_j+\lambda Y_j .
$$
本页 $X_j$ 表局部键差导数。令
$$
 \begin{aligned}
   M(n)&=-E
    \begin{pmatrix}X_3(0)\\Y_3(0)\end{pmatrix}
    \begin{pmatrix}X_3(ne_3)&Y_3(ne_3)\end{pmatrix},\\
   K_\lambda(n)&=(1,\lambda)M(n)(1,\lambda)^\top,\qquad
   K_{\min}(n)=\min_{\lambda\in\mathbb R}K_\lambda(n).
 \end{aligned}                                                       \tag{1}
$$
关于第三轴的镜，两个分量都为奇。故 $M$ 为实对称半正定，按半正定序非增。记真实值 $\lambda_*=l_D/l_F$。由[迹导数 (1)](force.md)，$K_{\lambda_*}(n)=(l_D/3)^2 K(n)$。有常数 $\tau>0$ 使
$$
 \boxed{\begin{gathered}
    M_{22}(n)\asymp n^{-8},\qquad
       K_{\min}(n)=\det M(n)/M_{22}(n),\\
       K_{\min}(n)\le K_{\lambda_*}(n)
                 \le C K_{\min}(n)+C n^{-8-\tau}.
 \end{gathered}}                                                     \tag{2}
$$
因此[原函数 (8)](primitive.md)的两个求和门槛可以直接逐项代入 $K_{\min}$。特别
$$
  \begin{aligned}
     \det M(n)&=o(n^{-16}) \quad\Longleftrightarrow\quad
                     n^6 C_{\rm tr}(n,0)\to0,\\
     \sum_{j\gg1} 2^{8j}\sqrt{\det M(2^j)}&<\infty
                     \quad\Longrightarrow\quad \text{完整 C},\\
     \sum_{j\gg1} j\,2^{8j}\sqrt{\det M(2^j)}&<\infty
                     \quad\Longrightarrow\quad \text{Atlas \#13 与完整 C}.
  \end{aligned}                                                       \tag{3}
$$
后两式不需要 07 的固定点选择。采用该选择，第一式也等价于完整 C。当前只有 $\det M(n)=O(n^{-16})$。

## 旋度识别唯一比例

已知 $M_{11},M_{22}\lesssim n^{-8}$，用[半线 (2)](line.md)及[单位极限 (8)](unit.md)对两端各作一次差分即可。对不同的 $i,j$ 定义
$$
        \mathcal C_{ij}(U)=\delta_i U_j-\delta_j U_i,\qquad
        Z_{ij}=P_j-P_i .
$$
有分离估计
$$
        |E[\mathcal C_{ij}(V^{\lambda_*})(0)Z_{ij}(x)]|
                          \lesssim n^{-8-\tau}\quad(|x|\asymp n) .  \tag{4}
$$
由[迹导数 (5)](force.md)，$V_j^{\lambda_*}=(l_D/3)W_j$ 在此配对中可换成 $(l_D/3)\delta_j A_n$，计入另一次差分即得，两个差分交换。关键是右端出现了严格幂。另一方面，有统一 $c>0$ 使
$$
     \max_{x\in\mathbb Z^3,\ x/n\in[3,4]^3}
               |E[\mathcal C_{ij}(Y)(0) Z_{ij}(x)]|\ge c n^{-8}.    \tag{5}
$$
事实上沿任一实际磁列 $Y_j$ 缩放到 $l_F\partial_j T_{jj}$，由[固定定标稿](unit.md)和分离守恒。将 (5) 中的配对乘 $n^8$，在固定分离区域一致趋于
$$
             -l_F l_D\partial_i\partial_j
              \langle(T_{jj}-T_{ii})(0)(T_{jj}-T_{ii})(x/n)\rangle .
$$
若某列使最大值趋零，解析性给该极限混导在整个正卦限为零。固定第三个坐标，矩形积分，再把右端及上端送到无穷远，衰减给括号内二点在正卦限恒零。连续性与垂直轴上的[严格正下界](shear.md)矛盾。

把 $\mathcal C_{ij}$ 的附加差分移到 $Z_{ij}$ 上。对 $V_j^\lambda$ 用垂直 $j$ 轴的镜，置于距原点 $n/2$，对另一项换成 $i$ 轴镜。在 (5) 的整个格盒里，另一端到镜至少 $2n$，其反射范数由两端差分上盖至多 $C n^{-4}$，两项都适用。第一端的反射范数由立方对称恰为 $\sqrt{K_\lambda(n)}$。所以
$$
      \left|E[\mathcal C_{ij}(V^\lambda)(0)Z_{ij}(x)]\right|
                           \le C n^{-4}\sqrt{K_\lambda(n)} .
$$
取 $Y$ 同理，(5) 先给 $M_{22}$ 的下界。再用 (4)–(5) 相减，得到对每个实 $\lambda$ **一致**的
$$
                   |\lambda-\lambda_*|
                           \le C n^4\sqrt{K_\lambda(n)}+C n^{-\tau}.
                                                                      \tag{6}
$$
取 $\lambda=-M_{12}/M_{22}$，用二次型的三角不等式和 $M_{22}$ 上盖，证明 (2)，必要时缩小 $\tau$。因此逐个距离调到最小不会掩盖迹。这个结论不能由两个分量各自的量级推出，(4)–(5) 各需一端使用非零剪切校准。
