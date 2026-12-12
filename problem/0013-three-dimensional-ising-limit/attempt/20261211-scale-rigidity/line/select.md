# 同半径圆环的两倍率次序判据

使用[闭曲线读数 (2)–(4)](loop.md)、t16x [固定段表 (4)][stack]与 t16v [硬钉外律 (1)–(4)][hard]、[单面重建][one]。最后一步用 c4-10 [首次退出 (1)][exit]及其 c4-07 的图表、局部停留和消漂输入。均作候选前提。此处 $\mathcal K$ 为固定探针方差一的实际切线紧集，$T_t$ 为对数时间 $t$ 的空间伸缩后重新归一。$T_t$ 对应空间放大 $e^t$。

## 只需看平面上半径一的圆环组

在一张固定平面取任意有限组半径一的圆周，中心为有理点，中心间距大于二。记其并为 $\Gamma$，允许只取一个。由[闭曲线 (4)](loop.md)，
$$
               \mathcal F_{T_t X}(\Gamma)=\mathcal F_X(e^t\Gamma).
$$
则在上述候选输入下，完整 Comparator C 等价于下述条件。
对每个 $\Gamma$ 与每个 $a=2,3$，可选符号 $\epsilon_{\Gamma,a}\in\{-1,1\}$，使
$$
             \boxed{\qquad
                 \epsilon_{\Gamma,a}
                     [\mathcal F_X(a\Gamma)-\mathcal F_X(\Gamma)]
                            \ge0\quad\text{对全部 }X\in\mathcal K .
                  \qquad}                                         \tag{1}
$$
可按组及倍率分别选择方向。等号允许。必要性来自全律唯一时的固定点性质。**未证明 (1)**。以下证明充分性；不以圆环收弦的单调性代替等比伸缩。

## 任意共同半径能分离切线

先证若 $X,Y\in\mathcal K$ 满足
$$
             \mathcal F_X(r\Gamma)=\mathcal F_Y(r\Gamma)
                       \quad(\Gamma\text{ 如上},\ r>0),             \tag{2}
$$
则 $X=Y$。取平面上 $k\ge2$ 个有理互异点 $A$，$k$ 偶数。在每点放半径 $\delta$ 的小圆，$\delta$ 取充分小的正有理数。对子表 $J$ 记圆组为 $\Gamma_\delta(J)$，空集读数为零。则
$$
    \sum_{J\subset A}(-1)^{k-|J|}
                            \mathcal F_X(\Gamma_\delta(J))
          = q_X(\delta)^k\,[\kappa_{k,X}(A)+O_A(\delta^\eta)] ,     \tag{3}
$$
$q_X(\delta)$ 为单个全正硬圆的磁荷，$q_X(\delta)\asymp 1/g_X(\delta)$，$\eta>0$。$\kappa_{k,X}$ 是分离点场累积量。

核对从[固定段表 (4)][stack]替换所用的差异即可。单个圆周的自身 $\mathcal F$ 在交错和中消失，余下正是硬钉联合概率除以各自边际乘积的对数交错和，见[配平稿末节](balance.md)，这里硬化的对象是**互离**的不同圆。圆的数字化可按弧长格胞取整，每个中心附近至多 $C(1+l)$ 站且当 $l$ 小于固定比例圆半径时至少 $c l$ 站。每站可取在 $[c b u_R/R,C b u_R/R]$ 的场强，沿圆弧等分再合并同站即可。由 t16v [局部质量下的硬钉传递][hard]，单圆荷同样有上述双侧比较。t16x 的式 (4) 在小段之外推到固定尺度盒壁所用的[有号图样首项][rank]只需内部直径 $O(\delta)$ 和归一正权。故对每个圆有相同的 $1+q_R Y_i+O_A(q_R\delta^\eta)$ 的条件投影，$q_R$ 换为该圆的荷，$Y_i$ 是相同的中心磁预测，允许有界格移。最后在互离盒壁上作同一小多圆盘展开，交错和只留每个指标至少一次的项，给 (3)。这也说明几何物件本身的未扣配分无需收敛。

取 $k=2$ 且距离一，由 (2)–(3) 得 $q_X(\delta)/q_Y(\delta)$ 有固定正极限。其余距离给两个体二点核成比例，用旋转不变性和分离连续性，再以固定方差确定比例为一。于是上述荷之比趋于一。所有 $k$ 再用 (3) 得平面上全部分离点累积量相同。Wick 上盖、$2\beta<2$ 及面上指数矩给同一真面律。由[单面重建][one]得 $X=Y$。

## 分离与游走

假设 (1)。任取 $X$ 与一组 $\Gamma$，写 $f(t)=\mathcal F_{T_t X}(\Gamma)$。它有界且一致连续，由流的连续性及 $\mathcal K$ 紧性。对 $\tau=\log2,\log3$ 各有固定方向的差 $f(t+\tau)-f(t)$，因为 (1) 对所有 $T_t X$ 可用。若两方向相反，则 $f$ 在由一正步、一负步生成的加法半群上同向有序。该半群在整条实轴稠密，故 $f$ 恒定。以下为每组固定符号 $\epsilon_\Gamma=\epsilon_{\Gamma,2}$。

设 $T_{t_j}X\to Y$，$t_j\to+\infty$ 或 $t_j\to-\infty$。固定 $s\in\mathbb R$，将 $s+t_j$ 分解为 $\tau$ 的整数倍与余数，沿子列余数收敛。固定余数上整数步是有界单调列，故相邻项差趋零。由一致连续性，用变动余数仍得
$$
           \mathcal F_{T_{s+\tau}Y}(\Gamma)
                               =\mathcal F_{T_sY}(\Gamma).
$$
两个周期不共度，故在 $Y$ 的整条流上各组的读数都恒定。在不同的 $r$ 上重读该恒等式，(2) 说明 $Y$ 对所有伸缩不变。因此原轨道的正负两端聚点全是固定点。

在同一端所有聚点上的 $\mathcal F(\Gamma)$ 值也相同。确实 $t_j=n_j\tau+r_j$，沿子列 $r_j\to r$，则 $T_{n_j\tau}X\to T_{-r}Y=Y$。故值必为同一整数步单调列的端点极限。若对所有 $\Gamma$ 两端的值也一致，则对任意初相位 $s$ 起步的单调列两端相同，$f(s)$ 对 $s$ 恒定。按 (2) 得 $X$ 固定。

将各组列为 $\Gamma_i$，定义连续实函数
$$
           d_0(Y)=\sum_{i\ge1}
                 \frac{2^{-i}\epsilon_{\Gamma_i}\mathcal F_Y(\Gamma_i)}
                      {1+\max_{Z\in\mathcal K}|\mathcal F_Z(\Gamma_i)|}.
$$
对任一非固定 $X$，正端在此函数上的值严格大于负端。故满足[首次退出 (1)][exit]，推出完整 C，含正实格距与任意确定单位的量词。

## 同一组的两侧平均

另一个足够条件是每组、每个倍率各自有同向的二阶差，即
$$
       \epsilon_{\Gamma,a}
        [\mathcal F_X(a\Gamma)+\mathcal F_X(a^{-1}\Gamma)
                                  -2\mathcal F_X(\Gamma)]\ge0
                              \qquad(X\in\mathcal K).
$$
因沿双向整数步有界，凸或凹都迫使常值，从而给 (1)。这个条件也未证明。

[stack]: ../../20261211-ising-kac-fold/filament/stack.md
[hard]: ../../20261211-tangent-uniqueness/field/cube/hausdorff.md
[one]: ../../20261211-tangent-uniqueness/fk/single.md
[exit]: ../../20261211-ising-c4-10-replica-coupling/hinge/exit.md
[rank]: ../../20261211-tangent-uniqueness/higher/signed.md
