# 由静磁化率估计一枚磁窗的能带范数

ising-02（t17d），Lacia。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$，$K_X(1)=1$。候选输入为 t13s [单张平面条件独立 (1)](../../20261211-tangent-uniqueness/fk/sharp.md)、[单面重建](../../20261211-tangent-uniqueness/fk/single.md)、[平面迹与 Wick 上盖](../../20261211-tangent-uniqueness/fk/trace.md)，t16x [面磁能量 (1)–(2)](../../20261211-ising-kac-fold/modular/energy.md)，所读 Git blob 为 6c9d0da1、f17aa8b0、c431e13c、6df29cc1。另用严格滑动幂 $1/2<\alpha\le\beta<3/4$。不要求任一切线有尺度律。

## 变分式

记 $D$ 为通常时间能量，概率空间为零时面读数，$T_s=e^{-sD}$ 为相应的平稳可逆 Markov 半群。$\Omega=1$。给实 Schwartz 窗 $f$，$X_0(f)$ 是该面上的磁乘法。设
$$
        c_f(t)=E[X_0(|f|)X_t(|f|)],\qquad
             I_X(f)=\int_0^\infty c_f(t)\,dt .
$$
$t$ 取欧氏时间。$c_f$ 连续且偶。近端用平面二点局部可积，远端用 $2\alpha>1$ 即有 $I_X(f)<\infty$。对任意单位向量 $\xi$ 在有界能带内，有
$$
 \boxed{\quad
       |\langle\xi,X_0(f)\xi\rangle|^2
                         \le4 I_X(f)\langle\xi,D\xi\rangle,\qquad
        \|P_B X_0(f)P_B\|\le 2\sqrt{B I_X(f)} ,
         \quad P_B=\mathbf1_{\{D\le B\}} .
        \quad}                                                     \tag{1}
$$
对复窗分实虚两次即可。

取 $s>0,\ h\in\mathbb R,\ n\ge1$，置
$$
          Q_{s,n}=T_{s/2}\min(e^{s h X_0(f)},n)T_{s/2}.
$$
这是有界自伴非负算子，且保非负函数。任意整数 $k\ge1$，
$$
 \begin{aligned}
       \langle1,Q_{s,n}^k1\rangle
       &\le E\exp\left(sh\sum_{j=1}^k X_{js}(f)\right)\\
       &\le \exp\left(\tfrac12s^2h^2 k\sum_{j\in\mathbb Z}c_f(js)\right).
 \end{aligned}                                                      \tag{2}
$$
首行用真面 Markov 性，次行按零场 Wick 上盖逐阶。具体地，奇数阶为零，偶数阶先把全部窗改为绝对值，再按配对求和。给定一对标签的时间差，作两个有限时间指标的和，所得二点总和至多为 $k\sum_j c_f(js)$。重复出现同一张面的情形可先在各面取独立薄层再去宽度，平面二点的共同包络和 Wick 上盖允许按矩取极限。指数矩有限亦由同一估计给出。

对有界函数 $v$，保序性给 $|Q_{s,n}^k v|\le\|v\|_\infty Q_{s,n}^k 1$。以 (2) 的 $2k$ 版本和谱定理，$Q_{s,n}$ 的范数受 (2) 右侧取 $k=1$ 的量控制，因有界函数在二次空间稠密。令 $n\to\infty$，对固定 $\xi$ 用单调收敛及 $e^x\ge1+x$ 得
$$
   \|\!T_{s/2}\xi\|^2+
          s h\langle T_{s/2}\xi,X_0(f)T_{s/2}\xi\rangle
       \le \exp\left(\tfrac12s^2h^2\sum_{j\in\mathbb Z}c_f(js)\right).
$$
因 $\xi$ 在有限能带，磁乘法项由面磁能量界连续回到 $s=0$。又 $s\sum_j c_f(js)\to2 I_X(f)$，用两端上盖控制尾。扣一除以 $s$，得
$$
           h\langle\xi,X_0(f)\xi\rangle
                   \le\langle\xi,D\xi\rangle+h^2 I_X(f).
$$
关于 $h$ 优化给 (1)。该论证没有假设实时间场的乘积在尖点存在。

## 长横窗

在面坐标 $x,y$ 上，取 $L\ge1$，两份固定 Schwartz 窗 $\chi,\psi$，置
$$
           f_L(x,y)=\chi(x)L^{-1}\psi(y/L).
$$
有
$$
                  I_X(f_L)\le C L K_X(L).                          \tag{3}
$$
确实积分两个 $x$ 坐标，用二点径向单调。两个 $y$ 坐标按差 $u$ 积分，卷积有任意固定阶的快降，故只需估
$$
         C L^{-1}\int_0^\infty\int_{\mathbb R}
               (1+|u|/L)^{-4}K_X(\sqrt{t^2+u^2})\,du\,dt .
$$
半径 $r\le L$ 时以 $C K_X(L)(L/r)^{2\beta}$ 上盖，因 $2\beta<2$ 可积。半径 $r>L$ 时以 $C K_X(L)(L/r)^{2\alpha}$ 上盖，极角平均另得 $C L/r$，因 $2\alpha>1$ 即得 (3)。

## 用于真实带间的点

令 $A,B\ge1$，$S=\sqrt{AB}$。两侧投影 $P_1,P_2$ 的能动量均在
$$
      0\le p^0+p_x\le C A,\qquad 0\le p^0-p_x\le C B .
$$
若两侧横动量 $p_y$ 均在同一宽度 $J_0\ge1$ 的区间，则有
$$
           \boxed{\quad
              \|P_1 X(0) P_2\|
                    \le C S^{1/2}J_0^{\beta-1/2}.
             \quad}                                                  \tag{4}
$$
将两光动量分别除以 $A,B$，横动量除以 $S$，即在 $\sigma_{-\log S}X$ 上作一次 Lorentz 推进。磁点有倍率 $g_X(1/S)=\sqrt{K_X(1/S)}$。在新单位的固定能带之间，空间频率差在纵向有界，在横向至多 $J_0/S$。若 $J_0\le S$，取 $L=S/J_0$ 并令 $f_L$ 在上述频差盒的 Fourier 变换为一。用面磁场的原点能带型及空间平移谱，点和该窗有完全相同的矩阵元。由 (1)–(3)，乘回物理倍率后有上盖
$$
        C g_X(1/S)\sqrt{(S/J_0)K_{\sigma_{-\log S}X}(S/J_0)}
                 =C\sqrt{(S/J_0)K_X(1/J_0)} .
$$
用滑动上幂得 (4)。若 $J_0>S$，只用固定能带点型及 $g_X(1/S)\le C S^\beta$。这里精确使用了同一枚切线的二点换元，单独以滑动上、下幂估计两个因子会留下不需要的损失。对任意固定 Schwartz 时空涂抹和实平移的磁场，(4) 同样成立，只需多付测试的一次范数。
