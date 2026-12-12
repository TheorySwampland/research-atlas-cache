# 首根与整函数的速度也有零积分

本端 ising-c4-01。候选。沿用[平衡稿 (P)、(1)、(3)][balance]，假设 $\mu$ 对有限组分离磁矩的每个 $C^1$ 函数都有速度绝对可积且积分为零。这正是 c4-07 [不变测度 (2)][avg] 的强度。此页不要求每条轨道有端点。用 $\sigma_t$ 表归一伸缩流，点表示对 $t$ 微分于零。以 $C_0(X)=E_X X(u_0)X(v_0)$ 为固定分离二点，读
$$
 \begin{aligned}
 W_X(f)&=X(f)/\sqrt{C_0(X)},\\
 L_X(z;f)&=E_X e^{z W_X(f)},\qquad
 B_{X,j}(f)=\left(\text{$s\mapsto L_X(i s;f)$ 的第 $j$ 个正零点}\right)^{-1}.
 \end{aligned}
$$
$B_{X,1}(f)=F_X(f)/\sqrt{C_0(X)}$。整函数用实 Schwartz 窗，零点用非负非零 Schwartz 窗。排名 $j\ge1$ 任意固定。

## 结论

任何有限多个 $L_X(z;f)$ 的实部、虚部、固定阶 $z$ 导数、$B_{X,j}(f)$ 与同样规范的任意 Schwartz 混合矩的 $C^1$ 函数 $G$ 都满足
$$
   \boxed{\quad
     \int_{\mathcal U}|\dot G|\,d\mu<\infty,\qquad
     \int_{\mathcal U}\dot G\,d\mu=0,\qquad
     \int_{\mathcal U}(G\circ\sigma_t-G)\,d\mu=0\quad(t\in\mathbb R).
   \quad}                                                          \tag{1}
$$
最后的差绝对可积。$G$ 只需在实际读数值域的开邻域有定义，例如允许取两枚正窗的首根倒数之比。借此可用[符号判据](sign.md)检测未定常的尺度行为。

## 明确磁阶与支撑的费用

仍用[平衡稿 (4)][balance]的 $\alpha,\beta,\rho,H,W(\mathbf x),d_i,d$。该式右侧可写成
$$
         C^n n^7 H(X)\,(1+\max_i|x_i|)^\rho
                    d^{-\beta-\rho}\prod_i d_i^{-\beta}             \tag{2}
$$
以一个不依赖 $n,\mathbf x$ 的 $C$，$n\ge2$。为核对依赖，逐项看其证明。

* 每一磁腿用半径 $c'd_i$ 的壳预测，上盖 $C d_i^{-\beta}$。壳两两分开，用开壳条件独立逐个替换，因子至多 $C^n$。近圈的行列式只用再增加一条参考磁腿，给固定常数乘 $C^n$，按腿求和乘 $n$。参考项的 $C_0^{-n/2}$ 也只需指数因子。
* 中间区域取 $0\le\chi\le1$，每个尺度的 $L_r-L_{2r}$ 在该尺度至六阶导数至多 $C n^6$，因为未求导的因子模不超过一。支撑可由至多 $C n$ 个小片覆盖，取固定小网格的光滑单位分割，逐片不再付重叠费用。该尺度的壳操作只涉及一份迹插入。对 $r\le1$ 沿用原上盖，$1<r\lesssim R_0$ 按[平衡稿 (5)][balance]用 $C H r^\rho$，求和给 $C H R_0^\rho$。
* 取 $R_0\asymp 1+\max_i |x_i|$，常数含固定参考几何。远圈的偶混合因子改为 $C(R_0/r)^{2\alpha}$，随着 $r\gtrsim R_0$ 求和仍只多 $C R_0^\rho$。所有补片用同一尺度的估计即可。

上述常数不要求从原格所有阶同时取极限。每个固定阶有[平衡稿][balance]所用的 Ward 公式，公式成立后才按实际壳代表的范数估计。后续 (2) 对每一阶使用同一 $H$ 和 $\rho$。

取 $p>1$ 使 $p(3\beta+\rho)<3$，令 $w_f(x)=(1+|x|)^\rho |f(x)|$，$N(f)=\|w_f\|_1+\|w_f\|_\infty$。有
$$
 \boxed{\quad
       |\dot M_{\mathbf f}(X)|
            \le H(X) C_p^n n^{n/p}\prod_{i=1}^n N(f_i).
     \quad}                                                        \tag{3}
$$
确实，在测度 $\prod_i w_{f_i}(x_i)\,d^3x_i$ 下，按 Hölder 只须估计 $d^{-p(\beta+\rho)}\prod_i d_i^{-p\beta}$ 的积分。最近邻图至多 $n^n$ 种，额外的负幂选择一枚达到 $d$ 的站至多 $n$ 种。每个森林边的幂至多 $p(3\beta+\rho)<3$，对叶 $x_i$ 积分只付 $C_p N(f_i)$，最后的根同理。开 $p$ 次方，与 Hölder 的另一因子相乘，所有只依赖 $n$ 的固定多项式吸收到 $C_p^n$，得 (3)。

按[平衡稿 (4) 后的分离逼近][balance]，先截去 Schwartz 尾部再作分离逼近，将 (1) 传到混合矩。这里处理 $C^1$ 函数时，有限张表同时逼近，各读数趋于极限，速度误差在 $L^1(\mu)$ 趋零。值的逼近对紧切线集一致，由 Wick 上盖和滑动幂控制固定可积包络即可。函数的普通导数在实际紧值域附近有界，用链式法则及支配收敛得到 (1) 的前两项。若函数只给定在开邻域，取光滑截断扩张后再使用。末项沿流积分并用不变性。

## 解析传递与排名

对任意固定 $r<\infty$，
$$
       \sum_{n\ge2}\frac{r^n}{n!}
                  \left|\partial_t E_{\sigma_t X} W_{\sigma_t X}(f)^n
                           \big|_{t=0}\right|\le C_{f,r} H(X)
$$
因为 $1/p<1$。固定个 $z$ 导数仍可用稍大半径支付。$t$ 在紧集时 (2) 可由同一 $H(X)$ 乘常数上盖，如[平衡稿][balance]所述。因此 $L_X$ 的沿流导数可局部一致逐项取，Taylor 截断使速度误差在每个固定 $z$ 圆盘上一致由 $o(1)H(X)$ 上盖。函数值自身及任意固定阶的 $z$ 导数由 Wick 界一致逼近。由此 (1) 传到整函数读数。

按 t13s [正窗任意排名单根][ray]和[零点计数][count]，所读第 $j$ 个正零点 $y_j(X)$ 处处存在且单纯，在 $\mathcal K$ 上连续。对每个固定 $j$，前 $j+1$ 根的间距和前 $j$ 枚根的斜率绝对值有一致正下界，且 $0<c_j\le y_j\le C_j<\infty$。于是对于 $L_X(i s;f)$ 的充分高阶 Taylor 截断，在 $y_j(X)$ 邻域有唯一正根 $y_j^{(m)}$，仍为第 $j$ 枚。确实先选共同小间隔保证根附近导数同号且离零，余下直到第 $j$ 根邻域以外的实紧区间用紧性和无根给正的模下界。实截断多项式在这些区间连同一阶导数一致逼近。注意这一步不要求截断多项式在整个复平面只有实根。

每个充分大的 $m$ 上，$y_j^{(m)}$ 是有限组混合矩在其实际值域附近的 $C^1$ 函数，用局部的第 $j$ 正根隐函数即可，重叠处按排名一致。并且 $y_j^{(m)}\to y_j$ 一致。对
$$
          \dot y_j(X)=-\frac{\dot L_X(i y_j;f)}
                              {\partial_s L_X(i s;f)|_{s=y_j}}
$$
及截断版，分母有共同正模下界，分子与其 $s$ 导数由 $C H(X)$ 上盖，故速度误差支配收敛到零。再取倒数和任意有限 $C^1$ 组合，得 (1)。

## 核验边界

需要 (P) 以使用[单倍率控制][speed]，需要[不变测度稿][avg]的绝对可积与零积分。仅给一个任意不变的无穷测度，不足以推出 (1)。没有传递到正无限强度硬钉。

[balance]: balance.md
[avg]: ../../20261211-ising-c4-07-radial-comparison/orbit/average.md
[speed]: ../../20261211-ising-c4-07-radial-comparison/orbit/trace.md
[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[count]: ../../20261211-tangent-uniqueness/field/zero.md
