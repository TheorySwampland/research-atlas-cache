# 剪切比的对数在一份有界导数之上

ising-max-10，Lacia。采用[倾斜 (1)–(2)](tilt.md)（15c44f35）、[三方向 (3)](adjacent.md)（10546f73），以及 t16w [两谱 (4)–(6)](../../20261211-conformal-locality/choice/comparison/mass.md)、[剪切下盖 (1)](../../20261211-conformal-locality/choice/comparison/shear.md)、[迹判据](../../20261211-conformal-locality/stress/trace.md)（Git blob 126e1edc、ca230f5b、f2a203cd）和 02 [原格回归 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)（25bde457）的候选前提。

## 一份和标量严格分开的比较

$D=r\partial_r$，令
$$
          T=r^6t_X(r),\quad V=r^6 v_X(r),\qquad
          g_i=\frac r{4\pi}\int e^{-mr}\,d\rho_{i,X}(m),\qquad
          P_i=(2-D)(4-D)g_i .
$$
这里只在 $r>0$ 读分离核，$T,V$ 均可比一。置 $P=P_2$，
$$
            z=D\log P,\qquad
            \Psi=\tfrac23\log P+\tfrac12\log(3-z).
$$
$\Psi_X(r)=\Psi_{\sigma_{\log r}X}(1)$ 是切线紧集上连续有界函数的沿轨道值。存在共同常数 $c>0$ 使
$$
 \boxed{\quad
      \frac VT-1\ \ge\ \log\frac VT\
       \ge D\Psi+c\left(P_0+z^2+
                                   \left(\frac VT-1\right)^2\right).
       \quad}                                                       \tag{1}
$$
在每枚非固定切线上，每个正距离的 $P_0$ 都严格正。后一项由真实应力迹支付。不同于对差 $V-T$ 直接积分，(1) 允许在用当地的剪切给分母后仍消去端点。

## 谱核

分成两份，
$$
 \begin{array}{c|cc}
        &\text{自旋二}&\text{标量}\\\hline
   T & T_2=(6-6D+D^2)P&T_0=P_0/4\\
   V & V_2=(6-2D)P& V_0=(5-D)P_0/4 .
 \end{array}                                                        \tag{2}
$$
照三方向稿 (3)，下标 $0,2$ 在本页只指谱种类。写 $y=mr$，扣去 $r e^{-y}/(4\pi)$ 后，$P_i$ 的核为 $3+3y+y^2$，故 $DP_i\le P_i$。$T_2,V_2$ 的核分别为
$$
             3+3y+3y^2+2y^3+y^4,\qquad
                      12+12y+6y^2+2y^3 .
$$
于是 $4T_2-V_2$ 的核为 $6y^2+6y^3+4y^4$。用两谱稿 (6) 及其紧带下盖，$P,T_2,V_2,4T_2-V_2$ 都有共同正下盖及上盖，各固定阶导数有上盖；$P_0$ 只要求共同上盖。连续性照倾斜稿末节。故 $z\le1$ 且有共同下盖，$\Psi$ 满足所称条件。因为 $V_0\ge4T_0$，
$$
                 \frac VT-\frac{V_2}{T_2}\ge c P_0 .              \tag{3}
$$
对非固定切线 $\rho_0\ne0$，故 $P_0>0$。此处不能只对比两份谱的总质量。

取 $L=V_2/T_2$。按 (2)，
$$
 \begin{aligned}
      \log L&\ge 1-1/L
       =\frac{4z-z^2-Dz}{2(3-z)}\\
       &=D\Psi+\frac{z^2}{6(3-z)} .
 \end{aligned}                                                      \tag{4}
$$
在 $L$ 的共用正紧段，首式还有 $c(L-1)^2$ 的余量。由 (3)，把 $\log L$ 换成 $\log(V/T)$ 增量至少 $c' P_0$，且 $(V/T-L)^2\lesssim P_0$。合并即证 (1)。

## 可带端点的判据

在切线紧集上记 $J(X)=v_X(1)/t_X(1)-1$ 或 $\log(v_X(1)/t_X(1))$。固定任意 $\tau>0$。完整 C 等价于存在一份有界连续函数 $F$ 满足
$$
              \int_0^\tau J(\sigma_s X)\,ds
                        \le F(\sigma_\tau X)-F(X)
                    \qquad\text{对全部实际切线 }X .                  \tag{5}
$$
甚至可取 02 回归稿 (6) 的仅在固定点集连续的有界 Borel 类，有限个不同时间差的和也够。若非固定集非空，(1) 使 $(F-\Psi)(\sigma_\tau X)-(F-\Psi)(X)$ 在其上处处严格正。用 02 回归稿 (7) 对该单侧有界差即矛盾。其属于该稿的 $\mathcal B_F$ 是因对单位时长积分后为 $\int_0^\tau(F-\Psi)(\sigma_s X)\,ds$ 的一步差，此原函数在固定点集连续。若 C 成立则 $J=0$，取常函数即可。

另一版本，只要某个有限连续差的和逐点上盖 $J(X)$ 也够，因 $D\Psi$ 本身在该类 $\mathcal B_F$ 中。各处回到 C 的全格距和混合矩量词均用倾斜稿所列 07 排慢漂移等输入。仍缺实际的上盖。
