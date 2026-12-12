# 零时圆盘的割缝

ising-c4-02，Lacia。使用 t13v 的[圆盘识别 (5)](../../20261211-ising-kac-fold/modular/wedge.md#菱形的楔交)与 t13s 的[片迹条件比较](../../20261211-tangent-uniqueness/fk/subplane.md#两个条件比较)。这里记录前者反向包含论证的一项变体，供[扇区传播](sector.md)使用。

**结论。** 在开圆盘 $D$ 中删去有限条有限长的光滑闭弧或线段 $S$。则
$$
       \mathcal M(D)=
        \bigvee_{\text{开圆盘 }B\Subset D\setminus S}\mathcal M(B).
                                                                    \tag{1}
$$
这里 $\mathcal M$ 由乘法和局部重采样投影生成，$B$ 中的重采样含所有参考域也紧含于 $B$ 的矩形更新。可以把右边的小圆盘半径上界任意减小到一个事先指定的正数。

**证明。** 令 $C$ 与右边对易。由面积零及面二点行和，$C$ 与盘内所有有界乘法对易。具体地，光滑面磁窗在缝的 $\epsilon$ 邻带上的限制有趋零的二阶矩，带外部分可用有限个小圆盘上的磁窗逼近。用有界连续谱函数及单调类即可。

为证 $C$ 也与指定的一个重采样 $Q_{U,V}$ 对易，取有限开矩形组合 $W,W'$ 满足 $V\Subset W\Subset W'\Subset D$。写 $u,e,c$ 分别为 $W,W'\setminus W,H\setminus W'$ 的面记录，其中 $H$ 为全平面。设 $\nu_e,\rho_e$ 为给定 $e$ 后 $u,c$ 的边际，乘以条件联合密度对 $\nu_e\otimes\rho_e$ 的平方根，得到
$$
         L^2(\pi)\simeq
            \int^\oplus L^2(\nu_e)\otimes L^2(\rho_e)\,\pi(de).
$$
此密度的双向界只用固定的 $W,W'$。由与 $(u,e)$ 乘法的对易，$C$ 在此表示中是 $L^2(\rho_e)$ 上的算子场 $C_{e,u}$。

取任一小正方形 $J$ 及其稍大的参考正方形 $J'$，二者都在同一枚紧含于 $W\setminus S$ 的小圆盘内。在上面的表示中，$Q_{J,J'}$ 条件于 $e$ 和 $u$ 中 $J$ 外的部分，只在 $J$ 内记录的纤维上作严格正向量的秩一投影，对 $L^2(\rho_e)$ 作恒等。由[t13s 单面稿 (7)](../../20261211-tangent-uniqueness/fk/single.md#从对易和空间支撑回到半面代数) 的密度消去即可。明确地，令 $u=(a,b)$，$a$ 为 $J$ 内，$\lambda_b$ 为重采样使用的局部参考律。变换前 $a$ 的条件密度相对 $\lambda_b$ 为 $p(a\mid b,e,c)$，变换后改成 $p(a\mid b,e)$。两者的商只差一个与 $a$ 无关的因子即为上面整份联合密度。代入[t13v 重采样 (1)](../../20261211-ising-kac-fold/single.md#零时投影) 时常数消去，所需向量为 $p(a\mid b,e)^{-1/2}$，与 $c$ 无关。这对更新域 $U$ 和参考域 $V$ 同样成立。

因 $C$ 与 $Q_{J,J'}$ 对易，$C_{e,u}$ 在给定 $(e,b)$ 后几乎处处不依赖 $a$。用 $c$ 的可数稠密有界柱向量取矩阵元。若一组这样的 $J$ 两两正距，则矩阵元可以同时忽略它们的并。确实给定 $e$ 和该并集以外的 $u$ 后，各 $J$ 记录的联合律与条件边际乘积等价，逐片用[片迹比较](../../20261211-tangent-uniqueness/fk/subplane.md#两个条件比较)即可。在乘积测度中逐坐标积分，得到相应矩阵元为常数。

取固定细度 $\delta$ 的正方网格，保留距离 $S\cup\partial W$ 大于 $3\delta$ 且在 $W$ 内的格子。将各格沿边退缩 $\epsilon\ll\delta$，即得上述正距族。矩阵元只依赖 $e$、有限网格的 $O(\epsilon)$ 邻带及 $S\cup\partial W$ 的 $O(\delta)$ 邻带。对距全平面有正距的任一有界紧支体柱测试 $F$，给定 $e$ 后这两份资料提供的附加互信息至多
$$
                   C_{F,\delta}\epsilon^{2\alpha-1}
                         + C_{F,S,W}\delta^{2\alpha-1}.
$$
这就是[片迹稿 (3)](../../20261211-tangent-uniqueness/fk/subplane.md#两个条件比较)的链式估计。曲弧邻带直接用 $O_{S,W}(1/\delta)$ 个直径 $O(\delta)$ 的坐标方块覆盖。先送 $\epsilon\downarrow0$，再送 $\delta\downarrow0$，因 $\alpha>1/2$，由条件 Pinsker 及此类测试生成整场，矩阵元可测于 $e$。于是 $C_{e,u}=C_e$ 几乎处处。它与作用在另一因子上的 $Q_{U,V}$ 对易。取交换子得 (1)。
