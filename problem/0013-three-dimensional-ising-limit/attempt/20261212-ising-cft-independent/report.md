# 用中间层的弱观测传递严格正性

延续[柱传播](cylinder.md)和[局部振荡](oscillation.md)。本页采用 t16v [多块报告 (9)–(11)](../20261211-tangent-uniqueness/harnack/zero.md)的构造，把观测放在有两个长横向的升温柱上。写 $Z_s$ 为第 $s$ 层。

**引理。** $F$ 是递增实层函数，$A(F)+B(F)\le C_0$。若在平稳柱上对每一横向站 $i$ 都有
$$
      \operatorname{Cov}(F(Z_s),\sigma_i(Z_0))\ge c_0 g
                                  \qquad(a\le s\le2a),
 \tag{1}
$$
则存在固定整数 $K$ 和 $c>0$，对每个单站翻转 $e$，
$$
               \Delta_e P^{(K+2)a}F\ge c R_e .
 \tag{2}
$$
常数允许依赖 $C_0,c_0$，与截面面积无关。下文的 $R_e$ 始终来自[柱稿 (7)](cylinder.md#一个指定翻转)。不必假设平稳 $F$ 的总方差有绝对上界。

## 远条件下的稳定性

在 (1) 两层之外再给固定站或任意共同实场，若这些站距 $\sigma_i$ 有至少 $K_0a$，且避开 $F$ 的同一横向位置的固定大邻域，则只要 $K_0$ 足够大，下界仍有 $c_0 g/2$。此处可约定附加条件距 $\sigma_i$ 至少 $K_0a$ 且 $K_0$ 在所有局部截断距离之后选取。

确实，令 $F_l$ 为将距横向位置 $i$ 超过 $l$ 块的输入固定后所得函数，再减去一常数，有 $\|F_l\|_\infty\le C l^2 A(F)$。对差项 $F-F_l$，在 $l/2$ 以内改变一个块的振荡按混合差求和至多为 $C e^{-c l} B(F)$，在外侧用 $2A(F)$。把 $\sigma_i$ 条件为正负两值，使用[单站到块的影响 (5)](cylinder.md)即得差项协方差绝对值至多 $C g e^{-c l}$。选定 $l$ 后，将 $\sigma_i$ 替换为给定周围半径 $c_1 a$ 小盒面时的条件均值，绝对值至多 $C g$，因为该小盒无外场。于是局部有界变量的协方差在有、无远条件下相差至多 $C_l g e^{-c K_0}$，由[远条件的图样密度比](cylinder.md#改变输入块)。先取 $l$ 再取 $K_0$。

## 报告区域和一次下降

在初始层固定除翻转站 $Z$ 外的所有自旋，保持过去的半柱。$Z$ 两值概率有固定正下界，因原近邻条件场有界。取 $K$ 充分大，让 $Y=F(Z_{(K+2)a})$。在 $Ka$ 至 $(K+1)a-1$ 的层中，每一横向块对应体块 $U_j$，写
$$
        M_j=(a^3g)^{-1}\sum_{i\in U_j}\sigma_i,\qquad
                   C_j^0=\operatorname{Cov}(Z,M_j).
$$
由[局部比较 (3)](interior.md)，初始翻转在同一横向位置、第 $a$ 层到上述各层的单站响应两两可比，沿避开初始层的有限小盒链即可。把初始两值的概率乘回，得到 $\sum_j C_j^0\ge c_K R_e$。用有限着色选一个横向两两相距至少 $K_1$ 块的子族 $J$，使 $\sum_{j\in J} C_j^0\ge c_{K,K_1}R_e$，其中 $K_1$ 大到前节适用。

依次在这些体块上报告。每个站独立给出 $z_i=\pm1$，条件概率 $(1+z_i\theta\sigma_i)/2$，$\theta^2=\tau/(a^3q)$，$\tau>0$ 小固定。给定此前块的历史 $\mathcal P$ 后，后验只增加共同实场，故保留 FKG。写 $C_j=\operatorname{Cov}(Z,M_j\mid\mathcal P)$。本次报告的条件协方差平均下降满足
$$
      \operatorname{Cov}(Z,Y\mid\mathcal P)
       - E[\operatorname{Cov}(Z,Y\mid\mathcal P,z_{U_j})\mid\mathcal P]
                                \ge c\tau C_j .
 \tag{3}
$$

为证，暂把 $\mathcal P$ 作为背景。写 $\mu$ 为未加场平稳柱在 $U_j$ 上的边际。当前条件边际及分别按 $Z-EZ$、$Y-EY$ 加权的两份有号边际相对 $\mu$ 的密度绝对值依次至多
$$
                         C,\qquad C C_j,\qquad C.
 \tag{4}
$$
第一项为图样密度比。第二项先在 $U_j$ 外取固定小比例 $a$ 的缓冲壁。两种 $Z$ 边界在该壁的总变差至多为分歧根碰壁概率。用固定数目小盒覆盖壁面，由[单根内点 (3)](interior.md)此概率至多任一内点的磁化差乘 $C/g$，因为内点和各壁片间有避开先前观测与初始层的完整盒链。再在 $U_j$ 平均，乘以 $Z$ 两种条件概率的积。由给定壁后内域规格相同且其密度对 $\mu$ 有常数上界，得第二项。第三项只需给定 $U_j$ 上两种任意图样时 $Y$ 条件均值之差有常数上盖。时间相隔至少 $a$，由[块到块传播](cylinder.md#改变输入块)求和即得。

## 报告级数的误差与相加

在独立公平报告律 $\gamma$ 下，令 $L,D_Z,D_Y$ 为 (4) 三份边际经报告后的密度，常数项依次为 $1,0,0$。对每份有号边际 $\nu$，若 $|d\nu/d\mu|\le H$，其报告密度的 $r$ 阶 Walsh 部分具有二范数平方
$$
 \theta^{2r}\sum_{|S|=r}\nu(\sigma_S)^2
      \le \frac{H^2\theta^{2r}}{r!}
                E_{\mu\otimes\mu}\left|\sum_{i\in U_j}\sigma_i\tau_i\right|^r
      \le H^2(C\tau)^r .
$$
第一步先用 $\nu\otimes\nu$ 展开有号幂，重复标签项仍是平方，再取绝对密度。第二步在偶次用两份 Wick 并对配对和用 Cauchy，每份平方配对的每条边求和至多 $C a^6 q^2$，因体内二点平方行和至多 $C a^3 q^2$，由 $4\beta<3$ 和[柱二点](cylinder.md#周期尾与零动量)。配对数平方至多 $r!$。奇次用相邻偶次插值。四范数再多至多 $3^{r/2}$，可按最后一个符号将多项式写成 $A+zB$，用 $E_z(A+zB)^4\le(A^2+3B^2)^2$ 归纳。

(3) 左边为 $\int D_ZD_Y/L\,d\gamma$。把分母暂换成一，误差至多 $C\tau^{3/2} C_j$，因为 $D_Y/L$ 确定有界，且二范数 $O(\sqrt\tau)$，后者分 $L\ge1/2$ 与其补集使用上述估计。对 $L-1,D_Z$ 用四范数。无分母时各阶正交，二次及以上的总费用 $O(\tau^2 C_j)$。一次项为
$$
      \theta^2\sum_{i\in U_j}\operatorname{Cov}(Z,\sigma_i\mid\mathcal P)
                   \operatorname{Cov}(Y,\sigma_i\mid\mathcal P).
$$
第一因子非负，第二因子由 (1) 的稳定性至少为 $c g$，因此总和至少 $c\tau C_j$。取 $\tau$ 充分小即得 (3)。

为保留未报告的 $C_j$，每揭示别块 $U_l$ 内一站 $i$ 的报告时，协方差 $\operatorname{Cov}(Z,M_j)$ 的平均下降精确为
$$
         \theta^2\,\frac{\operatorname{Cov}(Z,\sigma_i)
                          \operatorname{Cov}(M_j,\sigma_i)}
                               {1-\theta^2(E\sigma_i)^2} ,
$$
均在当时条件下计算。第二因子由任意实场截断比较和[柱指数尾 (2)](cylinder.md)至多 $C g e^{-c d(j,l)}$，第一因子非负且沿此前报告的平均值只会下降，由同一公式与 FKG。故
$$
      \sum_{j\in J}(C_j^0-E C_j)\le C\tau\sum_{l\in J} C_l^0 .
$$
用的是二维块指数和有界。这一处不能把误差按整层面积逐项累加。再缩小固定 $\tau$，相加 (3)，最后剩余条件协方差非负。得到 $\operatorname{Cov}(Z,Y)\ge c R_e$。除以 $2\Pr(Z=+)\Pr(Z=-)$ 即得 (2)。
