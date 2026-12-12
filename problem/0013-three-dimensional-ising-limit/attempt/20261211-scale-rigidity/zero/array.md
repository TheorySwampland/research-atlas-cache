# 稀疏实窗阵列在小复参数下的有效磁源

以下始终为最近邻、精确临界、单位耦合、无限体积自由态。采用[多盒稿](../response/addition.md)的输入，另用 t13s [有号奇投影 (2)][odd] 和[分离磁点矩][point]。这是这些输入下的候选定理。与只在实外场下用 FKG 比较的稀疏插入不同，本页须控制所有子集的和及小复圆盘中的零点。

## 阵列及单位

取任意固定方差一的切线 $Z$，令 $g_Z(R)=\sqrt{E[Z(0)Z(Re_1)]}$，$Z^{(R)}=Z(R\,\cdot)/g_Z(R)$。用分离点的意义取核。对 $R\ge r>0$ 有
$$
 c(r/R)^\beta\le g_Z(R)/g_Z(r)\le C(r/R)^\alpha,\qquad
                      1/2<\alpha\le\beta<3/4 .                    \tag{1}
$$
$g_Z(1)$ 上下可比常数。放大并改单位后的场仍属于实际切线的轴距一规范，因为每个固定 $R$ 可以与取切线的原格宽合并，再用归一切线族的紧性。该轴距族紧。以下所有 $R\to\infty$ 极限都在已取出的切线上进行。允许 $Z$ 随 $R$ 变化。

固定实光滑紧支有号窗 $h$ 和实非负、非零光滑窗 $\rho$，后者紧支在 $D=(0,1)^3$。把 $D$ 分为 $n^3=N$ 个等大子立方，记中心为 $u_i$。取
$$
  H_{R,n}=\sum_{i=1}^N \rho(u_i)\tau_{R u_i} h,\qquad
  W_i(t)=\frac{\exp(t\rho(u_i) Z(\tau_{R u_i}h))}
                     {E\exp(t\rho(u_i)Z(h))},\qquad
  U_{R,n}(t)=E\prod_i W_i(t).
$$
$t$ 为复数。各单窗分母在 $|t|\le t_0$ 内无零，$t_0>0$ 可依 $h,\rho$ 但与 $R,n,Z$ 无关，由固定窗的 Wick 上盖。这使 $U$ 的零点和原指数矩的零点在此圆盘内完全相同。

## 定理

设 $n\to\infty$，$L=R/n\to\infty$。存在 $\gamma>0$，使下列结论成立。对任意 $|t|\le t_0$（可依参数），置
$$
 A=N g_Z(R)\max_i |Q_Z(t \rho(u_i)h)|,\qquad
 E_0=N g_Z(R) L^{-\gamma}.                                        \tag{2}
$$
这里用磁荷在零附近的复解析延拓，$E_0$ 是误差参数。

1. 若 $A+E_0\to0$，则 $U_{R,n}(t)\to1$，上盖一致时收敛亦一致。
2. 若 $E_0\to0$，$Z^{(R)}\Rightarrow Z_*$，且对某个连续复函数 $f$ 在闭单位立方上有
   $$
       \max_i |N g_Z(R)Q_Z(t\rho(u_i)h)-f(u_i)|\to0 ,
   $$
   则
   $$
                       U_{R,n}(t)\longrightarrow
                                   E\exp Z_*(f{\bf1}_D).            \tag{3}
   $$
   这里 $f$ 必在 $\rho$ 支撑外为零。允许按复紧集一致变化的系数，用 (3) 时也可逐收敛参数列检验一致性。

## 一组分开的局部因子

取非空下标集 $I$，$k=|I|$。记
$$
      \delta_i=\min\big(\{1\}\cup\{|u_i-u_j|_\infty:j\in I,\ j\ne i\}\big),
                         \qquad i\in I .
$$
各 $\delta_i\ge 1/n$。下面组合估计用 $C$ 表与 $k,n,R$ 无关的常数，允许依固定窗和最初选定的 $t_0$。
$$
 \begin{aligned}
 &\left|E\prod_{i\in I}(W_i-1)
   -E\prod_{i\in I} Z(R u_i)\prod_{i\in I}Q_Z(t\rho(u_i)h)\right|\\
 &\hspace{12mm}\le
        k C^k E_0 (A+E_0)^{k-1} N^{-k}
                            \prod_{i\in I}\delta_i^{-\beta},       \tag{4}\\
 &\left|E\prod_{i\in I} Z(R u_i)\right|
           \le C^k g_Z(R)^k\prod_{i\in I}\delta_i^{-\beta}.
 \end{aligned}
$$
点积只在互异点处取核。$k=1$ 时均值和两边主项为零。

为证，先固定全部参数和 $I$，把 $Z$ 退回沿其收敛列的原格，宽度为 $s$，格胞密度乘子 $c_s\asymp1/g_s$。可对各中心平移取最近格点再传回，因固定窗平移连续。各个 $W_i$ 用原格的均值归一，故 $W_i-1$ 在原格均值严格为零，绝对一阶矩有统一上界。依最近邻性，给定各个以 $R u_i$ 为中心、物理半宽 $R\delta_i/5$ 的格面，内部独立。各内因子的条件均值可用
$$
             q_{i,s}\, E[c_s\sigma_{x_i}\mid\Sigma_i],
             \qquad q_{i,s}=\ell(W_i-1)/c_s
$$
替换，其中 $x_i$ 为中心格点、$\Sigma_i$ 为对应格面。按[有号奇投影 (2)][odd]对该面的任意绝对一阶矩一测试，替换的上确界误差至多
$$
                C\frac{g_{\lfloor s R\delta_i\rfloor}}{g_s}
                                                     (R\delta_i)^{-\gamma}.
$$
这里以 $Cs$ 为近端支撑尺度，$L$ 大于其物理半宽的充分大倍数。裸自旋归一后的条件均值上盖为前式去掉最后一因子，由正臂。用 (1) 的格上版本，$g_{\lfloor s R\delta_i\rfloor}/g_s\le C\delta_i^{-\beta}g_{\lfloor sR\rfloor}/g_s$。最后一比值沿格列与 $g_Z(R)$ 一致可比。并且 $q_{i,s}\to Q_Z(t\rho(u_i)h)$，见[磁泛函传递][mag]及指数矩界。联合项逐因子望远镜换掉，再把各裸自旋的条件投影退回。先令 $s\to\infty$，用[分离点收敛][point]得到 (4)。这一步按每个有限阵列取极限，右边的常数对阵列一致，没有要求分离点核对无限阶数一致收敛。若用格点奇偶类版本，可在中心用窄概率窗，磁荷仍为一，再用缓冲投影和连续性送窗宽到零。

## 子集计数

选 $p>1$ 充分接近一使 $2p\beta<3$。有
$$
   N^{-k}\sum_{|I|=k}\prod_{i\in I}\delta_i^{-\beta}
                         \le \frac{C^k k^{k/p}}{k!}.              \tag{5}
$$
对 $k=1$ 直接成立。对有序互异的 $k$ 元组，赋每点一个最近邻，等距按无向边的同一全序决定。因此每个有向圈都是互指的一对。每个点贡献自选边长度的 $-\beta$ 次方。先对均匀独立的有序元组带互异指示用 Hölder，将乘积提升到 $p$ 次，最后开 $p$ 次根。升幂后按至多 $k^k$ 个选择图求和。每张图放松最近条件，在重合处将边核定义为零，只放松非边的互异条件。任一格点出发，均匀终点下非零距离的 $-2p\beta$ 次幂均值至多常数，按格距分层求和即可。逐步积掉入度为零的点，最后积掉每个二圈，费用至多 $C^k$。开根后再除排列数即得 (5)。由于 $p>1$，序列 $C^k k^{k/p}/k!$ 对任意指数因子可和。

## 收敛

将所有 $W_i=1+(W_i-1)$ 展开。由 (4)–(5)，绝对值（除常数一）至多
$$
      \sum_{k\ge1} (k+1)\frac{C^k k^{k/p}}{k!}(A+E_0)^k .
$$
这给第一项。第二项中 $A$ 有界，误差和趋零。固定 $k$，将主项写成有序互异格点和除以 $k!$。在互异构形紧集，$Z^{(R)}$ 的分离点矩一致收敛到 $Z_*$ 的相应核。确实各方均是实际切线的轴距规范，由统一的[分离正则性][smooth]与矩传递，或逐列对每枚切线选更后的一张原格实现。在近碰撞区由 (5) 的 $p$ 次矩证明，对固定 $k$ 一致可积。故主项趋向 $E Z_*(f{\bf1}_D)^k/k!$。对 $k$ 求和得 (3)，有界复窗用 Wick 保证指数矩展开。未要求角向点核在碰撞处延拓。

[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[smooth]: ../../20261211-conformal-locality/stress/kernel.md
