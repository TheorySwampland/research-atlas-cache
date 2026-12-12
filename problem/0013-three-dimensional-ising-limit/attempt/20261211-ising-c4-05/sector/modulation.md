# 内部位置概率的变相位

**ising-05，Lacia，候选证明。** 采用[分位外波](packet.md)、[联合角波](angular.md)及所列前件。另用 02 [光滑链式法则 (4)](../../20261211-ising-c4-02-entropy/review/rank.md#光滑函数的链式法则)。这里让相位在内部标记、角及纵向动量上一起变动。相位的振幅无需上盖，控制量只取内部位置概率的导数方差。

## 结论

沿用 $Y_\delta,J_\delta,F,H_{n,g},U_t$。记 $G(g)=\rho(g)$。先令 $L_\delta=L_\delta(b,\rho)$ 为实乘子，关于 $b$ 可测，逐 $b$ 是光滑柱函数
$$
   L_\delta=P_\delta(G(g_1),\ldots,G(g_k)),\qquad
    c_\delta(x)=\sum_i(\partial_i P_\delta) g_i'(x),\qquad
    \Gamma_\delta=\rho(c_\delta^2)-\rho(c_\delta)^2 .
$$
$g_i\in C_b^\infty$，所有参数均可随 $\delta,b$ 变化。令 $C_\delta=e^{iL_\delta}$，在目标上按源内部标架作用。条件为
$$
      \epsilon_\delta=\delta\,\mathop{\rm ess\,sup}_{b,\rho}
                                  \sqrt{\Gamma_\delta}\to0 .         \tag{1}
$$
也允许用分位数 $K$ 作为 $P_\delta$ 的额外变量，对应导数取 02 的 $a_\rho$，见下文。实常数项可为纵向动量的任意可测函数。则[分位外波 (1)](packet.md)中 $J_\delta$ 可换为
$$
                            C_\delta J_\delta .                      \tag{2}
$$
同样，[联合角波 (1)–(3)](angular.md)全部成立。在角积分 (1)–(2) 内还允许 $L_\delta$ 关于 $t$ 可测地变化，只需 (1) 也对 $t$ 一致。这里没有断言对 $q$ 的任意相位都保留 (3)。

## 共同能量图

$b$ 在固定正紧带上，$q$ 可不截断。在内部 $\operatorname{Dom}M$ 上，由 02 的型判别式，
$$
     \left|\delta\|M C_\delta v\|-\delta\|M v\|\right|
                        \le\epsilon_\delta\|v\| .                    \tag{3}
$$
确实按 $\eta\mapsto e^{i\eta L_\delta}$ 展开质量平方，式中二次系数为 $\|\sqrt{\Gamma_\delta}v\|^2$，一次项由非负性控制。逆向亦然。若在 $P_\delta$ 中加入 $K$，先选函数对 $K$ 及其它变量的一阶导数在所用范围有界，对 $K$ 还可经固定截断再增大截断。取 02 的柱逼近 $K_n$，对固定的 $\delta,b$，各位置导数一致有界且逐点收敛。对两份逼近之差用同一判别式，其方差乘固定向量趋零。按 02 [图极限](../../20261211-ising-c4-02-entropy/review/rank.md#图极限及预解)传递 (3)，左端只留极限相位，右端只留极限方差。若取无界 $K$，这里要求 $P_\delta$ 在实轴上相应导数有界，截断的导数取一致有界。

$C_\delta$ 与 $b,k,H_{n,g}$ 都精确强交换。取 $a=(q^2+\delta^2 M^2)/(2b)$，由 (3) 及 $\sqrt{x^2+y^2}$ 的差界，在外变量积分得
$$
 \left|\|\sqrt a\, C_\delta v\|-\|\sqrt a\,v\|\right|
          \le(2b_-)^{-1/2}\epsilon_\delta\|v\| .
$$
因此在该带的相同半阶型域，
$$
 \left\|(1+a)^{-1/2}(C_\delta^*a C_\delta-a)(1+a)^{-1/2}\right\|
                     \le C_{b_-}(\epsilon_\delta+\epsilon_\delta^2).
                                                                    \tag{4}
$$
将两边的二次差平方展开再用自伴型的范数公式即可。写 $T$ 为 (4) 左侧范数中的算子，则 $(1+C_\delta^*a C_\delta)^{-1}=(1+a)^{-1/2}(1+T)^{-1}(1+a)^{-1/2}$。故预解的差在整带算子范数趋零。

在能量紧空间的共同 $b$ 带内，$C_\delta$ 与伴随均保持能量紧性，先用 $a$ 有界谱带上的 (3)，再作普通范数逼近。由预解和连续演算，所得酉与全部 $a$ 谱强交换。因而[分位外波 (2)](packet.md#用任意外波作模型)的等距后再接这一酉，原来的全部模型式及横坐标两部分原样保留。若需把等距用在任意正紧带，可先把 $C_\delta$ 在所给 $b$ 段的补上定义为单位。由[单点消去 (1)](point.md)和[固定轴底态 (2)](ground.md)，(2) 成立。此处没有要求 $C_\delta$ 对局域代数实施自同构。

## 合成

对任意受共同 (1) 控制的相位列，上述外波结论一致成立，否则可以选出一列违反者并重复同一证明。故在[联合角波 (4)](angular.md#真空支撑)逐 $t$ 选择相位后，误差仍由共同小量乘 $\int\|F_j(t)\|^2dt$ 支付。由 (3) 保持角积分的共同能量紧性，且 $C_\delta$ 与 $H_{n,g}$ 强交换。该稿 (5)–(6) 及其去剖面步骤不变。移动谱窗时使用单一相位，不随积分用的角变量改变。

## 可分辨的标记

若 $g$ 光滑紧支且在原点为一，$r_\delta\downarrow0$，则取
$$
        W_\delta=\int g((x-K)/r_\delta)\rho(dx).
$$
它在成功事件上逐点趋于 $w$。所需位置导数为
$$
       c(x)=r_\delta^{-1}\left(
         g'((x-K)/r_\delta)
               -a_\rho(x)\int g'((z-K)/r_\delta)\,\rho(dz)\right).
$$
可先将 $K$ 平滑截到有界段。对固定的 $r_\delta$，在该段以 $K$ 的光滑分割或 Fourier 积分作柱逼近，同时逼近被积函数的一阶导数。再按 (3) 的图传递去掉截断。由于 $\|a_\rho\|_\infty\le\|\eta\|_\infty$，所得导数的上界为 $C_g(1+\|\eta\|_\infty)/r_\delta$。故对任意逐角及逐纵向频率选取的实光滑函数 $A_\delta$，
$$
     L_\delta=A_\delta(W_\delta),\qquad
       \frac{\delta}{r_\delta}\|A_\delta'\|_\infty\to0               \tag{5}
$$
可用以上全部结论。例如 $r_\delta=\sqrt\delta$ 时允许一次对数增长的导数。对同一枚波，$W_\delta$ 可再与若干固定光滑位置读数组合。

**仍缺**　(5) 控制平滑的质量标记。$W_\delta\to w$ 未给相对于发散相位导数的速率，因此若先乘一道随尺度变化的相位，不能直接把其变量换成 $w$。同样，(1) 未容许在所有内部重数上任意选择酉。
