# 三个反射平方必须在同一条切线上违反几何平均

Lacia，`ising-trace`。采用[径向守恒 (3)–(6)](axis.md)、[三射线 (1)、(4)](ray.md)、02 [回归平衡 (7)][return]及 07 [固定点选择][select]的候选前提。此处需要允许总质量无穷的回归，未用不变概率支撑替代全部实际切线。

## 同一尺度的必要次序

在任一 $K_X(1)=1$ 的实际切线上，取单位距离处的轴对称、法切混合和切向无迹三个反射本征值
$$
                 U=Q_0,\qquad P=-Q_1,\qquad V=Q_2 .
$$
负号来自混合槽反射。三数都有共同正上下界，见[对数稿 (4) 后](log.md)。令 $A=U-P,\ B=P-V$。若完整 C 失败，则存在**同一条**非固定实际切线，满足
$$
  \boxed{\qquad
      0<G\le A\le B\le 2A,\qquad
      P^2-UV\ge A^2>0 .
       \qquad}                                                       \tag{1}
$$
这里 $G=b_X(1)/6+\frac12\int_1^\infty t^2 b_X(t)\,dt$。本页 $B$ 是两个本征值的差，不是迹二点。

与分别推出 $U>V$ 和 $P>V$ 相比，(1) 允许只证一个交叉的 Cauchy 型上盖。精确地，在[三射线 (1)](ray.md)的原格读数上另写
$$
          u_k=(4U_k-V_k)/6,\qquad
          v_k= V_k/2,\qquad p_k=-L_k/2 .
$$
$U_k,V_k,L_k$ 都从**同一个**最近邻键差 $J=P_1-P_2$ 读出。由三投影，在 $X_{5k}\Rightarrow X$ 时，乘 $(5k)^6/l_D^2$ 后分别趋于 $U,V,P$，特别三数最终严格正。距离为五的倍数已覆盖全部切线。于是
$$
 \boxed{\qquad
     \limsup_{k\to\infty}\frac{p_k^2}{u_k v_k}\le1
                    \quad\Longleftrightarrow\quad\text{完整 C}.
       \qquad}                                                       \tag{2}
$$
正向由 (1)，反向由全部固定时 $Q_0=-Q_1=Q_2$。还可只在 $u_k>p_k>v_k$ 且 $(p_k-v_k)/(u_k-p_k)$ 落在 $[1,2]$ 的某个固定开邻域时要求此上盖。尚未取得该 Cauchy 型上盖。不同反射槽之间没有可直接套用的 Gram 矩阵。

## 选择同一条切线

点记对数伸缩导数。放
$$
          H=A-B,\qquad Y=G-A,\qquad
          Z=(Q_0-G+3Q_1)/6 .
$$
由[径向守恒 (5) 前](axis.md)得
$$
         \dot Z=H,\qquad
         \dot Y=4Y+2B,\qquad
         H=G+Y-\dot Y/2 .
$$
于是一个只含有界量的原函数有轨道导数
$$
 \boxed{\quad
    \partial_{\log r}\left[Z+\tfrac12(Y)_+\right]
        =\mathbf1_{Y\le0}H+\mathbf1_{Y>0}(G+Y).
       \quad}                                                        \tag{3}
$$
此式在各轨道几乎处处成立，右边在 $Y=0$ 取 $H$ 即满足每一单位段的基本定理。由 02 [回归平衡 (7)][return]，若存在非固定轨道，则非固定集上有非零正测度。这一导数若处处非负便可积且积分为零。即使 $Y_+$ 的正部切换处也适用，因为只需原函数在固定点连续、有界，导数有界 Borel 且单位段基本定理成立。

反设没有非固定 $X$ 同时满足 $Y\le0,H\le0$。则 (3) 右边在全部非固定点严格正，矛盾。故已取得 $0<G\le A\le B$ 的一条实际切线。若 $B\le 2A$，直接采用。若 $B>2A$，沿它往短距走。在此严格不等式保持时
$$
            \partial_t[-Y(X_{[e^{-t}]})]
                    = 2B+4Y>4G,\qquad t\ge0 .
$$
故 $-Y$ 迅速离开零。若永不碰到 $B=2A$，从任一正时间起就留在 $-Y\ge c>0$ 的紧集内。那里没有固定点，$G$ 由连续性有统一正下盖，违反 $Y$ 有界。至首次相等时仍有 $A\ge G>0$，以此切线作选择即可。最后
$$
          P^2-UV=P(B-A)+AB\ge A^2 .
$$
这证完 (1)。特别不需要三个相互无关的极值碰巧由同一个尺度取得。

## 可以只在一个角区间找反测

仍在这条切线上，
$$
     Q_1+Q_2=-B<0,\quad
     \tfrac32 Q_0+2Q_1+\tfrac12 Q_2
                        =(3A-B)/2\ge A/2>0 .                        \tag{4}
$$
[磁对倾角](tilt.md)将这两个相反的严格符号传给任一充分短的双磁标记。特意保留 $B\le2A$ 正是为同时取得后一式。

[return]: ../20261211-ising-c4-02-entropy/balance/return.md
[select]: ../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
