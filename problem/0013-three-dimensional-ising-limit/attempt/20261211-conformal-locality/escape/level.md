# 快速反向趋近时的唯一首能级

沿用[变精度传递](transport.md)，去掉该稿 (1) 的低能谱要求。设 $Q$ 有尺度律，$X\ne Q$ 是实际切线，采用同一双窗单位，且 $b(-T)=O(T^{-3})$。本页给出一个必要条件，采用[传递 (8)–(9)](transport.md)及其上游候选证明。

记 $L=4$，$B=e^L$，$r_j=B^j$。则有
$$
       \lambda_1+\gamma\le d<3,\quad
        0\ne y\in\ker(D-d)\cap\mathcal H_c,\qquad
        v_j=r_j^{3-d}(y+o(1)),\quad
        w_j\asymp r_j^{3-d}\qquad (j\to-\infty).                    \tag{1}
$$
这里 $\gamma>0$ 为[热消去 (2)](heat.md)的余量，$v_j$ 在 $Q$ 的径向空间中作强极限。按[低能初级性](../../20261211-tangent-uniqueness/shell/spectrum.md)，$y$ 必是翻号偶、$O(3)$ 标量初级态。由[热消去 (1)](heat.md)在相邻两长度之间夹逼，有
$$
            \big\|E_X[\Theta(0)\mid\mathcal E_r]\big\|_2
                              \asymp r^{-d}\qquad(r\downarrow0).     \tag{2}
$$
这是单一能级，但允许该能级有重数。点迹二点的精确系数见[短距极限](limit.md)。

## 由全空间转到有限维

用 $\Pi_u$ 表对称空间中全部能量严格小于三的谱投影，包括真空。令 $x_j=\Pi_u v_j$，$A=B^3 S_L$，$A_u$ 为其在投影子空间上的限制。有限维性及 $\|A_u^{-1}\|<1$ 由离散谱给出。仍写 $M_j=\sup_{k\le j} w_k$，$\epsilon_j=|j|^{-5/4}$。与[传递稿](transport.md)末段相同，$v_k\to0$ 及正向非扩张性给
$$
       \sup_{k\le j}\|(1-\Pi_u)v_k\|
                              \le C M_j\sum_{k\le j}\epsilon_k .
$$
另一方面沿 $A_u^{-1}$ 向负时间迭代有
$$
              \sup_{k\le j}|x_k|\le |x_j|+C\epsilon_j M_j.
$$
两式合入传递稿 (8) 第三式，在 $k\le j-2$ 上取上确界，得 $M_j\le C |x_j|+o(M_j)$，故 $M_j\le C'|x_j|$。若有 $w_j=0$ 已由分离迹判据得 $X=Q$，所以 $x_j$ 在充分早的尾段非零，且
$$
         \|v_j-x_j\|=o(|x_j|),\qquad
         x_{j+1}=(A_u+F_j)x_j,\qquad
         \|F_j\|\le C\epsilon_j .                                  \tag{3}
$$
$F_j$ 可取使第一步残差等于 $F_j x_j$ 的秩至多一矩阵。它依赖轨道，此后把该矩阵列固定。

## 可和扰动的谱分解

令 $n=-j$。反解 (3) 得 $X_{n+1}=(D_0+E_n)X_n$，这里 $X_n=x_{-n}$，$D_0=A_u^{-1}$ 为正定对称矩阵，谱在 $(0,1)$，且 $\sum\|E_n\|<\infty$。为说明归一后实际有极限，对每个特征值 $q$ 和它的一枚基向量 $e$，构造一条特解 $X_n=q^n(e+z_n)$，$z_n\to0$。

写 $H=D_0/q$，$R_n(z)=E_n(e+z)/q$，$P_-,P_+$ 为 $H$ 的谱在 $(0,1),[1,\infty)$ 的投影。对充分大的 $N$，在 $n\ge N$ 的有界序列空间中解
$$
 z_n=\sum_{k=N}^{n-1} H^{n-1-k}P_-R_k(z_k)
           -\sum_{k=n}^\infty H^{n-1-k}P_+R_k(z_k).
$$
两类出现的算子范数均至多一，尾和充分小保证严格压缩。第二和趋零，第一和按有限头部的几何衰减及可和尾同样趋零。相邻相减即验证递推。所有这些特解线性无关，因任一非零组合除以其非零系数所取的最大 $q$ 的 $n$ 次幂后趋于非零向量。它们数目等于整个空间维数，所以实际序列也有某个这样的 $q$ 及相应非零首向量。

写 $q=B^{d-3}$，由 (3) 即有 (1) 的向量极限和 $w_j$ 的双侧上盖。再用[热消去 (2)](heat.md)，对任意大固定 $m$ 有
$$
           c B^{m(3-d)}
              \le\limsup_{j\to-\infty}\frac{w_{j+m}}{w_j}
                   \le C_Q B^{m(3-\lambda_1-\gamma)} .
$$
这里 $c>0$ 与 $m$ 无关。故 $d\ge\lambda_1+\gamma$，排除真空及热态。最后 (2) 由未乘 $r^3$ 前的球外投影二次范数随半径不增得到。
