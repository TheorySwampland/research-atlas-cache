# 以空环内的单点响应检验缩点近似

本端 ising-09，Lacia。候选条件推论。接[逐片一次矩 (1)、(4)](reveal.md)、05 [外壁经过一层 (1)–(3)][drop]及 01 [远投影 (4)][outside]。不需要知道一个小球内的首根余量，亦不要求知道极细分枝。代价是要在空环中控制真实虚磁化。以下保留上游的全尺度严格幂、临界原格和各自的极限传递条件。

## 在固定切线上读单点

$U$ 是题定磁切线的正倍数，$g$ 为二点根，$v$ 为非负有界体窗，支在 $Q_r$，$F(v)<1$。对 $x$ 在支撑有正距的开补集中写
$$
    q(x;v)=\frac{E[X(x)\sin X(v)]}{M(v)} .
$$
这按测试分布有连续密度，且非负。确实在任意固定实现列上，格距 $1/N$，磁乘子 $U_N$，则
$$
            U_N q^{\rm lat}_{\lfloor N x\rfloor}(v_N)
                  \longrightarrow q(x;v)
                       \quad\text{在补集的紧部一致}.             \tag{1}
$$
这里 $v_N$ 用格胞积分乘 $U_N$，左边用原格角。固定 $v$ 后分母严格正。先在离支撑正距的固定小盒内把单站换成给壁预测，按全正臂上盖取得共同有界性。两站物理距离 $h$ 很小时，在含两站的半径 $2(h+2/N)$ 的小盒上作同一替换，两份预测的原格远腿同为一，再投到前述固定小盒壁，有号投影消去主项，得 $O((h+2/N)^\eta)$ 的模。与[分离点的传递][point]相同。常数可含 $1/M(v)$。再对光滑窗积分，用磁矩收敛，确定每个极限，得 (1)。由原格正系数，所有 $0\le w\le v$ 均有 $q(x;w)\le q(x;v)$。

取 $t\ge 8r$，$\Omega_t=Q_{3t}\setminus Q_{t/2}$。取固定 $p>2/\alpha$，$\alpha>1/2$ 为滑动下幂。置
$$
        E_p(t;v)=
        \left(t^{-3}\int_{\Omega_t}
                       [q(x;v)/g(t)]^p\,dx\right)^{1/p}.
$$
$A_v(L)$ 表示格上归一指数的条件消息在半宽 $L$ 壁上的上确界范数的格极限上盖，仍以同一张原格计算分子与无条件分母。由 (1)，[逐片一次矩 (4)](reveal.md#由单点虚磁化控制整壁)可在 $\lfloor Nt\rfloor$ 的环带上直接使用，再由[同稿 (3)](reveal.md#传到外壁)得到
$$
        \boxed{\quad
          \log A_w(4t)\le C_p(1+ E_p(t;v)^{2/\alpha})
                                      \qquad(0\le w\le v).
        \quad}                                                     \tag{2}
$$
每一行的格极限先作，积分中的格点函数须先乘相同的 $U_N$，格二点根也乘 $U_N$。没有要求 (1) 的模在 $v$ 改变时一致。

## 允许的缓慢发散

取一列实际磁切线及窗口，$L/t\to\infty$，$r,t$ 可变。若有固定有限 $C_0$ 使
$$
                 E_p(t;v)^{2/\alpha}\le C_0\log(L/t) ,             \tag{3}
$$
则对包住 $Q_r$ 的半宽 $L$ 的立方壁 $\Sigma$，给任意 $0\le w\le v$ 写 $q=J(w)$，$B_o$ 表中心格磁点给壁的预测，归一消息写为 $1+B^{\rm e}+\mathrm i B^{\rm o}$，各有
$$
 \boxed{\qquad
      \|B^{\rm o}-q B_o\|_\infty+\|B^{\rm e}\|_\infty
                      \le C(t/L)^\gamma\, g(L)q .
        \qquad}                                                     \tag{4}
$$
指数 $\gamma>0$ 只须模型给出的固定小值，常数可含 $C_0,p$。格上传递仍如前。这里不假设 $g(L)q$ 小。

取 $s=\sqrt{tL}$。由 (2) 有 $A_w(4t)\le C(L/t)^K$，$K$ 固定。05 [衰减 (3)][drop]可取任意预定次幂 $m$，所得
$$
    A_w(s)\le C_m[(t/s)^m(L/t)^K+1+g(s)q]\le C'(1+g(s)q)
$$
只需 $m>2K$。当 $g(s)q$ 有固定正下盖时，居中偶部和奇部在这里都可用 $C g(s)q$。当它充分小时，改用 05 [清环 (1)–(2)][clean]得同一奇部上盖和更小的 $C g(s)^2 q^2$ 偶部上盖。两种情形中，奇部的磁系数等于 $q$，居中偶部磁系数为零。在 $s,L$ 间投影，按 t13s [有号投影 (2)][signed]和[偶融合 (1)][even]，余项至多为 $C(s/L)^{2\gamma}g(L)q$，得到 (4)。

因而在[多点插入 (2)](mark.md#局部前提)里可以只在宏观单位选出 $t_n\to0$、$t_n\ge8r_n$，满足 $E_p(t_n;u_n)^{2/\alpha}=O(\log(1/t_n))$。取 $L$ 为各次使用的固定正半径即可。两场各自可选不同的 $t_n$。在[退步稿 (2)](retreat.md#以首根单位为准)中按原坐标使用这一充分条件，须有 $t_n/S_n\to0$，对数相应为 $\log(S_n/t_n)$。

## 没有反向速度假设的限制

若远投影相对误差在某条 $L/r\to\infty$ 列上始终有正下盖，则在任何 $8r\le t=o(L)$ 上对每个固定 $p>2/\alpha$ 均有
$$
                 \frac{E_p(t;v)}{[\log(L/t)]^{\alpha/2}}
                                   \longrightarrow\infty .         \tag{5}
$$
否则沿有界比值子列用 (4)。这反测的是整个能选区间，不只是一张指定壁。它仍不能由单腿正分式排除。该分式在空环只直接给 $q(x;v)\lesssim g(t)^2|v|/(1-F(v))$，当 $1-F(v)$ 极小时不足以验证 (3)。这里没有把条件 (3) 写成无条件的点态结论。

[drop]: ../../20261211-ising-c4-05/zero/drop.md
[outside]: ../../20261211-c4-01-dilation-order/rank/exterior.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
[clean]: ../../20261211-ising-c4-05/zero/barrier.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/fk/fusion.md
