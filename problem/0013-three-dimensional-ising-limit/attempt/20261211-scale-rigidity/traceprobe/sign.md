# 只用非线性预测均方的伸缩判据

采用[相对熵 (1)–(3)](entropy.md)、[首次不同阶 (1)–(2)](first.md)、t13s [短磁对 (3)][pair]与[单面重建][one]。动力选择用 10 [首次退出 (1)][exit]及其 07 上游。保留全部候选前提。目标为[完整 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)，不把纯幂加入题面。

## 判据

固定边长一的开面方片 $D$，取 $0\le c\in C_c^\infty(D)$、$c\ne0$、$b=c^2\le1$。$Q_{t b}(x)$ 是给出 $\sqrt{tb}\,\xi+W$ 后，磁点最优预测扣去最佳线性预测的均方，详见[相对熵稿](entropy.md)。它只用普通磁窗和报告，不含应力或单腿。$\lambda_X=-K'_X(1)/2$，$K_X(1)=1$。下列条件与完整 C 等价。

* 对每一枚 $b$ 有任意小的 $t>0$，每次可以选一个 $\epsilon=\pm1$，使全部实际切线 $X$ 都满足
$$
       \boxed{\qquad
          \epsilon\int_D\!
           \big((2\lambda_X-2)b-x\cdot\nabla b\big)
                                  Q_{t b}(x)\,dx\ge0 .
       \qquad}                                                       \tag{1}
$$

允许 $\epsilon$ 依赖 $b,t$，不要求不同精度的方向相同。等价地，$\lambda_X$ 和[非线性均方读数 (3)](entropy.md)中的 $\Lambda_X(t b)$ 有共同的次序。必要性由唯一切线及[熵微分 (2)](entropy.md)立即得到。**实际次序待证。**

## 不用另设二点比较

若两枚实际切线 $X,Z$ 在每一枚这样的 $b$ 上都有一列 $t\downarrow0$ 使 $\mathcal E_X(t b)=\mathcal E_Z(t b)$，则两场同律。先由[四次项 (1)](first.md)及极化，得两条切线在 $D$ 的 $U_4^2$ 逐分离构形相等。极化时只须取支撑互离的四枚非负光滑函数的平方，以任意正系数组合，整体缩小以满足上界，这些组合仍是一枚光滑函数的平方。对四枚位置取窄窗，按分离连续性即可。四阶累积量非正，因此 $U_4$ 本身相等。由[短磁对 (3)][pair]，
$$
            \lim_{x'\to x} U_4(x,x',y,z)
                         =-2K(|x-y|)K(|x-z|)
$$
对互异的 $x,y,z$ 成立。两核为正，再令 $z\to y$ 即得 $K$ 在 $D$ 内相等。这里没有把面场的平方当成点变量。

递归应用[首次不同阶 (2)](first.md)得所有更高阶 $U_m^2$ 相等。每个偶阶磁累积量有固定交替符号，见[反号删除和虚源系数][edge]及[严格共面式][planar]，故 $U_m$ 相等。实解析延拓给全部共面分离构形，面内可积的 Wick 上盖去碰撞，所有线性窗的指数矩和[单面重建][one]得整场同律。

## 单调读数的选择

对每枚固定 $b,t$，$\mathcal E_X(t b)$ 关于切线连续。由[面报告密度][density]对 $d\omega=b\,dx$ 的格上极限，给定切线列时逐项取足够细的原格，同时逼近切线和该熵，所得对角列的熵仍收敛到极限切线的值。对固定 $X$，$b$ 的有界面积一次连续性由[熵微分 (1)](entropy.md)。因此只需选一组可数、在模板中一致稠密的光滑平方；上一节用到的各阶系数也连续，可由[首次不同阶稿 (5)–(6)](first.md)的固定阶张量公式得到。若只取可数族，先延拓四次系数，恢复二点后再逐阶延拓。

在每枚可数模板上选择 (1) 的读数列，记全部有号熵为 $f_j(X)=\epsilon_j\mathcal E_X(t_j b_j)$。由[熵微分 (2)](entropy.md)，(1) 的左边乘 $t/2$ 就是这份有号熵沿正向尺度流的导数。故每个 $f_j$ 沿每条完整轨道非减。设
$$
               H(X)=\sum_{j\ge1}
                    \frac{2^{-j} f_j(X)}{1+\sup_Z |f_j(Z)|}.
$$
$H$ 连续。沿整条轨道恒定时，各 $f_j$ 也恒定，由上节的分离性知该轨道固定。每条轨道两端的极限集均紧且不变，其上 $H$ 恒定，故其中每个点都固定。对任一非固定轨道，正端 $H$ 值严格大于负端。由[首次退出 (1)][exit]即得 C。这一步需要实际原格的选择链，仅凭抽象紧流的端值次序不能排除不同固定点之间的慢漂移。

[pair]: ../../20261211-tangent-uniqueness/defect/thermal-slope.md
[one]: ../../20261211-tangent-uniqueness/fk/single.md
[edge]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[planar]: ../../20261211-conformal-locality/choice/magnetic/planar.md
[density]: ../../20261211-ising-kac-fold/report.md
[exit]: ../../20261211-ising-c4-10-replica-coupling/hinge/exit.md
