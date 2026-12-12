# 互补观测按磁响应排序

本页只用有限表。与[同步创新](innovation.md)相比，这里直接通过后验协方差构造一个正鞅，不再引入定权端点。单层正鞅的来源见 t13v [源导数速度 (1)](../../20261211-ising-kac-fold/martingale.md)。当前起点是给出整份配平记录后的双层后验，竖键随补全逐渐消失。排序只用于补全，不改变原始配平记录。

## 两种方向

取[中间尺度](../clock/window.md)的单位和记号，使用物理密度 $\Xi_i=(X_i,Y_i)$，细胞体积 $v=S^{-3}$。所有位置和均用细胞体积计算。$F=\sum_i v(X_i+Y_i)$，$A=E F^2$，$\mathcal Z_t$ 为配平过滤，记
$$
  r_t(i)=(a_t(i),b_t(i))=E[F\Xi_i\mid\mathcal Z_t],\qquad
  g_t(i)=\min(a_t(i),b_t(i)),\qquad J(t)=A^{-1}E\sum_i v g_t(i).
$$
本页 $r_t$ 是两分量响应，不是[终端比例](terminal.md)。令
$$
 v_t(i)=(p_t(i),-q_t(i)),\quad u_t(i)=(q_t(i),p_t(i)),\quad
     w_t(i)=\min(p_t(i),q_t(i)).
$$
$u_t=r_t/|r_t|$，$V_t(i)=v_t(i)\cdot\Xi_i$，$dZ_i(t)=\sqrt v\,V_t(i)dt+dW_i(t)$。以下 $T$ 固定，先给出全部 $\mathcal Z_T$。对原来时标 $t\in[0,T]$ 的互补方向 $u_t(i)$，定义
$$
                L(i,t)=u_t(i)\cdot r_T(i)>0 .                        \tag{1}
$$
这个数使用 $T$ 而不是 $t$ 的响应。注意
$$
                   E[w_t(i)L(i,t)\mid\mathcal Z_t]=g_t(i).          \tag{2}
$$

## 按档给出报告

取
$$
          I_{j,n}(t)=\mathbf1_{\{2^n\le L(j,t)<2^{n+1}\}},
                       \qquad n\in\mathbb Z.
$$
从小到大遍历非空档，每档时间参数 $0\le t\le T$。给定 $\mathcal Z_T$ 后，活跃档只有有限个，因为位置表有限、$r_T$ 的每个分量严格正且有界，$u_t$ 处于第一象限单位弧内。每档各位置的报告为
$$
           dK_{j,n}(t)=I_{j,n}(t)\sqrt v\,
                              u_t(j)\cdot\Xi_j\,dt+dW'_{j,n}(t).
$$
给定信号与 $\mathcal Z_T$ 时各 $W'$ 是独立布朗运动，未开通的位置只加纯噪声。可在固定可数份布朗运动空间上实现，空档跳过。以 $a=(n,t)$ 表按字典序的时刻，$\tau(j,t)$ 是位置 $j$ 的原时标 $t$ 唯一活跃的时刻。全期每个位置都活跃恰好 $T$ 个时间单位。

给出至 $a$ 的记录后，未定权后验只增加两层实场和非负的剩余竖键。剩余密度为该位置尚未给出的原时标上的 $\int p_t q_t\,dt$，由[正交补全 (7)](../clock/completion.md)的平方项相消。各位置所有档结束后实场质量是
$$
       y_j=\sqrt v\int_0^T v_t(j)dZ_j(t)
                 +\sqrt v\sum_n\int_0^T I_{j,n}(t)u_t(j)dK_{j,n}(t).
                                                                    \tag{3}
$$
此时两层独立，后验是各自在其真实实场上的普通 Ising 表。给出信号与 $Z$ 时第二项的条件分布不依赖该排列，因此 (3) 的两层报告与普通正交补全的联合律相同。不声称其报告路径在重排时刻与原来同时给出的路径相同。

## 正响应鞅

记 $C_a$ 为当前后验的两层协方差核，$m_a$ 为当前后验均值。核作用按体积计，即 $(C_a f)(i)=\sum_j v C_a(i,j)f(j)$。用两分量非负密度 $f_a$ 解
$$
 \begin{aligned}
   f_{\rm start}(j)&=(1,1),\qquad D_a=C_a f_a,\\
   \partial_t f_{(n,t)}(j)&=I_{j,n}(t) u_t(j)\,
                               [u_t(j)\cdot D_{(n,t)}(j)] .
 \end{aligned}                                                       \tag{4}
$$
相邻档首末相接。系数逐项非负，故 $f_a\ge(1,1)$。有限表上的确定性上盖允许依赖站数、信号振幅和 $T$，可以用正系数线性方程及 $\sum_n\int\sum_j I_{j,n}(t)dt=T\#\{j\}$，不必上盖档数。$D_a$ 各分量严格正，因为每个站仍有严格正方差且当前表 FKG。

在给定 $\mathcal Z_T$ 的第二段过滤中，$D_a$ 是真鞅，初值 $D_{\rm start}=r_T$。确实，记
$$
    F_a=\sum_j v f_a(j)\cdot\Xi_j,\qquad
    dB'_{j,n}=dK_{j,n}-I_{j,n}\sqrt v\,u_t(j)\cdot m_a(j)dt .
$$
$B'$ 是第二段的标准创新。协方差微分的负漂移为
$$
     -v\sum_j I_{j,n} C_a(i,j) u_t(j)u_t(j)^\mathsf T C_a(j,k)\,dt
$$
于第 $i,k$ 块。乘 $f_a$ 后与 (4) 的正漂移相消，得到
$$
       dD_a(i)=\sum_j I_{j,n}(t)\sqrt v\,
              \kappa_a(F_a,\Xi_i,u_t(j)\cdot\Xi_j)\,dB'_{j,n} ,      \tag{5}
$$
三阶累积量按当前后验，计算时 $f_a$ 视作固定。有限表的有界性给真鞅。公式允许一枚原站出现多次。

## 一次传递的正测度

定义对每个原时标 $s$ 和标签位置 $i$，
$$
                U(i,s)=u_s(i)\cdot D_{\tau(i,s)}(i).
$$
由 (4)–(5) 有 $E[U(i,s)\mid\mathcal Z_T]=L(i,s)$。因此在位置和两段记录上定义概率
$$
        \boxed{\qquad
            dQ_s(i,\omega)=\frac{v w_s(i)U(i,s)}{A J(s)}\,dP(\omega).
                \qquad}                                             \tag{6}
$$
这里右侧按 $i$ 求和，$P$ 是两段真实未定权试验，(2) 给归一化。没有定义单独的端点试验。

记 $K^X_{iz}(y^X), K^Y_{iz}(y^Y)$ 为 (3) 末值下的两层普通后验协方差，粗层重复坐标按相同的物理密度计算。再由 (4) 及 $D$ 的鞅性，
$$
 \boxed{\quad
  J(T)\ge\int_0^T J(s)\,
           E_{Q_s}\sum_z v\min\big(K^X_{iz}(y^X),K^Y_{iz}(y^Y)\big)\,ds .
  \quad}                                                            \tag{7}
$$
事实上 $f_{\rm end}^e(i)=1+\int_0^T u_s^e(i)U(i,s)ds$，两层各自下盖于 $\int_0^T w_s(i)U(i,s)ds$。两层末端核都非负，故 $D_{\rm end}^e(z)$ 下盖于这个公共量在本层核下的像。对两层取小，按 $z$ 积分，再用 $\min(a_T(z),b_T(z))\ge E[\min_e D_{\rm end}^e(z)\mid\mathcal Z_T]$ 得 (7)。

## 为什么排序

给出 $i,s,\mathcal Z_T$ 后，(6) 下第二段路径相对于给定 $\mathcal Z_T$ 的真实第二段路径，密度为 $U(i,s)/L(i,s)$。其在时刻 $a\le\tau(i,s)$ 的密度为 $u_s(i)\cdot D_a(i)/L(i,s)$。若 $a=(n,t)$ 且 $j$ 活跃，必有
$$
               L(j,t)\le 2L(i,s),\qquad
               E[f_a^e(l)\mid \mathcal Z_T]\le 1+2T L(i,s)
                   \quad\text{对任意 }l,e .                        \tag{8}
$$
首式由档号。次式按 (4) 积分，在每个较早时刻用 $E[D_{(n',r)}(l)\mid\mathcal Z_T]=r_T(l)$，其中每次活跃的 $L(l,r)\le2L(i,s)$。这是未定权均值，不必把随机的 $f_a$ 逐路径上盖于右式。下一页[分段漂移](record.md)在消去密度分母后使用它。
