# 法向一次标记的磁偶极标定

本页使用 [单端混合分部积分 (2)](../boundary.md) 的 $c_1^O(t),a_1,H_0$，[镜偶插入](contact.md) 的壳假设和 t13s [单镜秩一 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md) 的磁行。应力部分另使用 t13t [点插入](../../20261211-conformal-locality/local/point.md) 与 [刚体 Ward 公式 (3)](../../20261211-conformal-locality/stress/contact.md)。均为同题工作稿下的条件论证。

## 一次标记只读磁偶极

任一实际磁切线 $X$，$K(r)=E[X(0)X(r e_3)]$，$K(1)=1$，$g(r)=\sqrt{K(r)}$。以总质量一的单位球面积元定义下列远端插入，始终只在分离核中使用，
$$
 S_k=-\frac{3}{K'(1)}\int_{S^2}\omega_k X(\omega)\,d\omega,
 \qquad
 \langle\partial_\ell X(0) S_k\rangle=\delta_{\ell k}.
$$
$K'(1)<0$ 由 [点标记稿 (9)](../mark.md) 所用的轴向凸性比较得到。对镜偶三次插入 $O$，置
$$
 N^O_k(z)=\langle O(z)X(0) S_k\rangle,\qquad 0<|z|<1/2 .
$$
若 $O$ 有翻号奇部，其贡献为零。取任一固定 $0<R<1/4$，则对某个 $\eta>0$，
$$
 \boxed{\quad
  \frac{c_1^O(t)}{a_1}
      =2\int_{|x|^2+t^2<R^2} N^O_3((-x,t))\,d^2x
           +O(t^\eta).
     \quad}                                                       \tag{1}
$$
特别地，若 $O$ 还是正交标量，$N^O_k(rn)=n_k D_O(r)$，$|n|=1$，则
$$
   \frac{c_1^O(t)}{a_1}=4\pi t\int_t^R D_O(r)\,dr+O(t^\eta),
                 \qquad |D_O(r)|\lesssim r^{-2}.                  \tag{2}
$$
磁腿 $X(0)$ 与 $S_k$ 相距恒为一。式 (1) 可在未建立尺度律时使用。

### 证明

令 $z=(-x,t)$，$r=|z|$。$O(z),X(0)$ 分别取半径 $r/8$ 的小壳，乘积为内读数，对第三轴反射取奇部 $A$。另取 $B$ 为 $\partial_3X(0)$ 的小壳代表，也取镜奇。对第一枚壳，$t\ll r$ 时可使 $O(-x,\pm t)$ 共用一张壳，以上下差及位置导数估计得到
$$
         \|A\|_\infty\le C r^{-3}g(r)\min(1,t/r),\qquad
         \|B\|_\infty\le C r^{-1}g(r).
$$
这里 $0<t\le r$。给远端 $H_0-\theta H_0$ 作水平平移 $-x$ 得 $J_x$，$\theta$ 是水平反射。对 $|x|$ 充分小，$J_x$ 和 $S_3$ 均为距零固定正距的镜奇读数，磁腿可在各自附近的固定小壳表示。未要求两份远端之间分离。

以 $A,B$ 为两内端，$J_x,S_3$ 为两外端，按单镜秩一 (2) 取配对行列式。每个主项至多为相应两范数乘 $C r/g(r)$，两枚主项相乘在行列式中相消，余项多 $r^\eta$。固定 $r,t,x$ 先在原格用有界磁柱逼近各壳，取镜奇投影，再传到切线。固定范数上盖的逼近可在二次空间中进行，且 $S_3$ 可以按球上每一磁点与其镜像的差分别传递再积分。故
$$
 \langle O(z)X(0)J_x\rangle
   =N^O_3(z)\,\langle\partial_3 X(0)J_x\rangle
           +O\big(r^{-2+\eta}\min(1,t/r)\big).                    \tag{3}
$$
同一磁行的上盖给 $|N^O_3(z)|\le C r^{-2}\min(1,t/r)$。对于任意 $k$，只用关于第 $k$ 轴的镜奇投影，不用上下差，给 $|N_k^O(z)|\le C r^{-2}$。若插入有各阶壳导数上盖，相应 $\partial_z^m N_k^O$ 的上盖为 $C_m r^{-2-m}$。

在 $c_1^O(t)$ 的定义中把面窗 $g_*$ 限在充分小的固定邻域，在更小邻域内恒一，所花 $O(t)$ 见 [单端稿 (6)](../boundary.md)。给出真面后两侧条件独立，平移水平位置得到
$$
     c_1^O(t)=\int g_*(x)\langle O(z)X(0) J_x\rangle\,d^2x .
$$
在 (3) 中 $\langle\partial_3 X(0)J_x\rangle=2a_1+O(|x|)$，由分离二点核的光滑性。用 $2a_1$ 代换后代价为 $O(t\log(1/t))$，(3) 的余项积分为 $O(t^\eta)$，这里已取 $0<\eta<1$。再用 $N_3^O$ 的上下差上盖把截断换成 (1) 所示圆盘，固定远环只花 $O(t)$。这证明 (1)。对正交标量，使用 $n_3=t/r$ 及 $d^2x$ 的径向面积元 $2\pi r\,dr$ 即得 (2)。

## 一般切线的应力迹

令 $\Theta=\sum_i T_{ii}$，$N_{ij,k}=N_k^{T_{ij}}$。取下一式的 $A(r)$，定义
$$
 \begin{aligned}
 N_{ij,k}(rn)
     &= A(r)(\delta_{ik} n_j+\delta_{jk} n_i)
            +B(r)\delta_{ij} n_k+C(r)n_i n_j n_k,\\
 \lambda_1(r)&=-\frac{16\pi}{3}\,r^2 A(r),\qquad
 q_1(t)=t\int_t^R\lambda_1(r)\frac{dr}{r^2}.
 \end{aligned}                                                     \tag{4}
$$
首式由正交协变和 $T$ 对称得到。虽 $T_{a3}$ 非镜偶，这里只对其分离核使用上段的任意轴镜奇上盖，无须给它定义 $c_1$。$\lambda_1$ 及其任何固定阶对数导数有界。则
$$
 \boxed{\quad
     \frac{c_1^\Theta(t)}{a_1}
       =\frac92 q_1(t)-\frac32\lambda_1(t)-3+O(t^\eta).
       \quad}                                                      \tag{5}
$$
故若左侧有极限 $L$，必有 $\lambda_1(t),q_1(t)\to 1+L/3$。反之若 $\lambda_1(t)$ 收敛，左侧有相应极限。两向的正幂收敛也保留正幂，允许缩小指数。

确实，在分离环带中取 $\partial_i N_{ij,k}=0$ 的 $\delta_{jk}$ 系数，得 $rA'+3A+B=0$。以在原点附近为常数、在单位球之前已经为零的速度作平移 Ward 测试，得
$$
          -\frac{4\pi r^2}{3}(4A+B+C)=1 .
$$
负号来自径向截断从一降到零，右侧是原点磁腿导数与 $S_k$ 的归一配对。令 $c_0=-3/(4\pi)$，则
$$
 \begin{aligned}
 B&=-3A-rA',\qquad C=c_0/r^2-A+rA',\\
 D_\Theta&=2A+3B+C=c_0/r^2-8A-2rA'
           =\frac{3}{4\pi r^2}
                   \left(\lambda_1(r)-1+\tfrac12 r\lambda_1'(r)\right).
 \end{aligned}
$$
将后式代入 (2) 并作一次分部积分，得 (5)。此外 $tq_1'=q_1-\lambda_1$，所以 (5) 的右端主项于 $q_1-1$ 是算子 $3+\tfrac32 t\partial_t$。有界解满足
$$
        q_1(t)-1=\frac{2}{3t^2}
                 \int_0^t s\,\frac{c_1^\Theta(s)}{a_1}\,ds
                                  +O(t^\eta),
$$
从而得到两向极限结论。

还可用 (1) 独立核对 $T_{33}$ 的符号。此时 $N_{33,3}=(2A+B)n_3+C n_3^3$，故主项为
$$
       4\pi t[-rA(r)]_{t}^R+
       4\pi t^3[A(r)/r]_{t}^R+
       4\pi t^3 c_0 \int_t^R r^{-4}\,dr=-1+O(t).
$$
依赖 $A(t)$ 的两枚下端值恰好相消。

## 有尺度律时的初级标量

额外假设 $X$ 有磁维数 $\Delta$ 的尺度律，$O=O_v$ 是 t13t [迹峰两磁系数 (1)](../../20261211-conformal-locality/choice/drift/coefficient.md) 的三维偶初级标量，具有本页所用的壳上盖。该稿的 $c_X(v)$ 采用同一轴距一归一。于是
$$
            \boxed{\quad
                c_1^{O_v}(t)/a_1 =
                     \frac{6\pi}{\Delta}\,c_X(v)+O(t^\eta).
                    \quad}                                        \tag{6}
$$
事实上 $K'(1)=-2\Delta$，且
$$
   N_k^{O_v}(rn)
     =\frac{3c_X(v)}{2\Delta r^3}
             \int_{S^2}\omega_k|\omega-rn|^{-3}\,d\omega
     =\frac{3c_X(v)}{2\Delta r^2}n_k+O(r^{-1}).
$$
用 (2) 即得 (6)。因此此类标量在一次标记中的不可见方向恰是其两磁系数的核。若要排除 $c_X(v)=0$ 的非零标量，一次标记在 [单端稿 (2)](../boundary.md) 中的全部乘子仍不够，须另用二次标记或非接触配对。

本页的 $\lambda_1$ 取球平均中的磁偶极，和 [伸缩接触差 (8)](exchange.md) 的磁单极 $\lambda_X$ 是两个系数。在有尺度律时 $\Theta$ 的分离核为零，故 $\lambda_1\to1$，而 $\lambda_X\to\Delta$。本页没有从 (5) 推出任意切线上的迹核消失。
