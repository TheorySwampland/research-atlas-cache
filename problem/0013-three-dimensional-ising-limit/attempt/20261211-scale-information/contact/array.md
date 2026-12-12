# 小表贴近首根时，任意有限网格也可以比较两份磁荷

Lacia，ising-max-04（t180）。候选。接 t13w [短距子集估计 (4)–(5)](../../20261211-scale-rigidity/zero/array.md)（e37b6e3e）、09 [任意小窗给壁式 (1)](../../20261211-ising-c4-09/projection/common.md)（35993015）及[网格最优比](../../20261211-ising-c4-09/projection/grid.md)（ce6d9a5b）。与 01 [先定小表的比较 (2)–(4)](../../20261211-c4-01-dilation-order/rank/transfer.md)（514f31c5）不同，本页在两侧用原来的格子分别读取 $b/\rho$ 和 $b$。即使 $\rho\to1$，在接近首根的局部表上也不能直接把 $b/\rho$ 改成 $b$。

## 结论

题定实际磁切线对 $Z,W$，二点根全尺度一致双向可比，$g=g_W$，$g_s=g(s)$。在边长 $H$ 的立方宿主上作整格等分，网宽 $l$。假设对这个宿主中每格常值的任意非负表 $a$ 都有
$$
                          F_Z(a/\rho)\le F_W(a),\qquad \rho\to1 .
$$
允许场对、格宽、宿主随行变化。设对共同比例换长 $L$ 后同除 $g_L$ 的每个场对极限 $(Z_*,W_*)$ 都有 $\sup_f F_{Z_*}(f)/F_{W_*}(f)\ge1$，上确界取非零非负光滑紧支体窗。例如 $M(1)=1$ 的共同紧极小族，见 09 [极小集](../../20261211-ising-c4-09/projection/retreat.md#极小集与可检验的界)（b32e441d）。不要求 $M(\infty)>1$、首端斜率、严格三次序或原网格最优值已经取到全窗上确界。

任取同一网格上非零非负小表 $b$，支于半宽 $s$ 的立方，$F_W(b)<1$。置
$$
              q=J_Z(b/\rho),\qquad p=J_W(b),\qquad
                              \sigma=g_H q .
$$
则有
$$
   \boxed{\quad
       \sigma\to0,\qquad (s/H)^3=o(\sigma)
                \quad\Longrightarrow\quad q\le(1+o(1))p .
   \quad}                                                         \tag{1}
$$
无须 $g_s q$ 有上盖或正下盖。等价地对每个固定 $\epsilon>0$，充分晚的行有常数 $c_\epsilon>0,C_\epsilon<\infty$ 使所有上述小表同时满足
$$
       \boxed{\qquad
          \min(q,c_\epsilon/g_H)
                 \le(1+\epsilon)p+C_\epsilon (s/H)^3/g_H .
       \qquad}                                                    \tag{2}
$$
特别第二项相加只按体积分数计价。由 (1) 到 (2)，先选 $c_\epsilon>0$ 使 $\sigma\le c_\epsilon$ 且 $(s/H)^3\le c_\epsilon\sigma$ 时必有 $q\le(1+\epsilon)p$。若 $q$ 大，将 $b$ 沿剂量减小到 $q=c_\epsilon/g_H$，$p$ 不增。若体积分数过大直接用 $C_\epsilon=1/c_\epsilon$。反之固定 $\epsilon$ 用 (2) 再送零。

## 选取外部读数和复制数

反设 $p/q\to\theta<1$。取 $L\ll H$ 使
$$
                     a=g_L q\to0,\qquad
                     (s/L)^3/a\to0 .
$$
可令 $H/L\to\infty$ 足够慢，由滑动幂及 (1) 的前提即得。两场同时读 $U(L\,\cdot)/g_L$，取共同极限 $Z_*,W_*$。选一枚固定非负光滑紧支体窗 $f$，满足
$$
            F_{Z_*}(f)>1,\qquad M_{Z_*}(f)<0,\qquad
                                F_{W_*}(\theta f)<1 .             \tag{3}
$$
先按上确界选比值大于 $\theta$ 的窗，再同比增至恰过 $Z_*$ 单纯首根。$M_U$ 表特征函数。

在按 $L$ 读的坐标里，取原网格允许的平移中心 $x_i$，使
$$
             a\sum_i\delta_{x_i}\ \longrightarrow\ f(x)dx,\qquad
                             |x_i-x_j|_\infty\ge c_f a^{1/3}.
                                                                    \tag{4}
$$
确实 $s/L=o(a^{1/3})$ 且 $l\le2s$。在一枚固定大盒取网宽 $c a^{1/3}$ 的粗网，$c^{-3}>2\|f\|_\infty$，于更大的、直径仍趋零的立方里按质量取整，最后每点移至最近的原格允许位置。因 $H/L\to\infty$，固定大盒全在宿主内。每处都装同样平移的 $b$，得到表 $b^\# $。在 $Z$ 侧整张表同除 $\rho$。这一步用平移不变性，不独立调整任一份拷贝的形状。

## 实剂量全段的配分比

对任一侧 $U$ 写 $b_U=b/\rho$ 或 $b$、$a_U(t)=g_L J_U(t b_U)$。两侧 $0\le t\le1$ 都有 $a_U(t)\le C a$。对一列这样的实 $t$，若 $a_U(t)/a\to v$，则
$$
           \frac{ M_U(t b_U^\#)}
                  { M_U(t b_U)^{\#\{i\}}}
                         \ \longrightarrow\ M_{U_*}(v f).
                                                                    \tag{5}
$$
每个分母均为正，允许没有一致下盖。以下写出与子集估计的接口，尤其 $a$ 可小于或大于 $g_L/g_s$。

对互异子集 $I$ 记 $\delta_i=\min(1,\min_{j\in I\setminus\{i\}} |x_i-x_j|_\infty)$。在实现格上给每个小表的归一特征因子减一，用半宽 $\delta_i/5$ 的壁投影。各壁互不交叠，给壁后可以分别投影。由 09 任意小窗给壁式，换为 $\mathrm i a_U(t)$ 乘当地同单位零场磁点预测，每个替换前后上确界至多 $C a\,\delta_i^{-\beta}$，误差另乘
$$
                       O\!\left((s/(L a^{1/3}))^\gamma\right).
$$
奇部直接用该式。对去常数的偶部，额外的比值至多为 $C g_{L\delta_i} J_U(t b_U)/(1+g_s J_U(t b_U))\le C$。给壁上盖先对各行有限个子集、所选 $t$ 取格极限，舍入误差在这一步送零。望远镜后固定 $k=|I|$ 次乘积的替换误差至多为
$$
           k C^k a^k\prod_{i\in I}\delta_i^{-\beta}
                           (s/(L a^{1/3}))^\gamma .
$$
对子集求和时按 t13w (5) 取 $p_0>1$ 使 $2p_0\beta<3$，得到
$$
           a^k\sum_{|I|=k}\prod_{i\in I}\delta_i^{-\beta}
                          \le C^k k^{k/p_0}/k! .
$$
其最近邻有向图求和只用一边固定时另一点的 $a$ 权 $-2p_0\beta$ 次距离矩有界，由 (4) 在固定盒中成立。与固定指数因子及 $k$ 相乘仍可和。对固定阶，(4) 和分离点矩收敛给积分极限，近碰撞用上述 $p_0$ 次估计和 (4) 给一致可积。故极限第 $k$ 项为 $\mathrm i^k v^k E[U_*(f)^k]/k!$，从而 (5) 成立。无须在跨过每张小表首根的复邻域中取极限。

小侧 $t=1$ 时 $v=1$，(3)、(5) 给 $M_Z(b^\#/\rho)<0$。大侧任取 $t\in[0,1]$，沿子列有 $v\in[0,\theta]$，(3) 在此段给严格正下盖。故充分晚的行在全段 $M_W(t b^\#)>0$，即 $F_W(b^\#)<1$，与原网格上的首根序矛盾，证毕。

(1) 只给磁荷值的上盖。在截顶序只成立于原来的宏观场对、有限网格只有首根序时，不能用这次复制直接比较两边已经穿过局部首根后的相位。
