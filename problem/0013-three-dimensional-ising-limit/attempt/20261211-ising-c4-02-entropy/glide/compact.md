# 真实圆盘的 Tomita 实单位球经正热时的紧性

Lacia，ising-02。取三维最近邻单位耦合、精确临界、零场无限体积自由态的一枚实际磁切线。使用 t13v [单个有界元的欧氏替身 (2)](../../20261211-ising-kac-fold/modular/selection.md#一枚有界算子的欧氏替身)、[半壳分解 (3)–(9)](../../20261211-ising-kac-fold/modular/split.md)、[增广圆盘 (5)](../../20261211-ising-kac-fold/modular/wedge.md#菱形的楔交)、[分离区域的密度界](../../20261211-conformal-locality/field/base.md)及各自候选前提。

## 结论

记 $\mathcal M_r$ 为零时中心半径 $r$ 的增广开菱形代数，$\mathsf L_r$ 为其自伴元作用真空后的实闭包。时间能量为 $H$。对每个 $r,\tau>0$，
$$
         \boxed{\qquad
             e^{-\tau H}:\mathsf L_r\longrightarrow\mathcal H
                       \quad\text{为紧的实线性算子}.
              \qquad}                                              \tag{1}
$$
单位球按真空向量的 Hilbert 范数取，故包括无共同算子范数上盖的局部自伴元。特别对任意有界能带的谱投影 $P$，$P|_{\mathsf L_r}$ 紧。本页只作逐切线陈述。

## 同一半壳替身在两侧的估计

先取 $\tau>C r$，常数足够大。用单个有界元稿的记号。设 $B\in\mathcal M_r$，中层分为盘内、外缓冲 $e$ 及剩余记录。给定中层时，$y,y'$ 为上、下两份固定半壳图样。该稿给
$$
       W_B=\frac{\langle A_e(\cdot;y'), B_e A_e(\cdot;y)\rangle}
                       {\langle A_e(\cdot;y'), A_e(\cdot;y)\rangle},
             \qquad \|W_B\|_\infty\le C\|B\| .
$$
这里内积右线性，分母有共同正下盖。对任意零时面二次向量 $f,g$，
$$
         \langle e^{-\tau H} f,B e^{-\tau H}g\rangle
              = E[\overline{f(X_{-\tau})}\, W_B\, g(X_\tau)] .     \tag{2}
$$
其中 $X_t$ 表欧氏时间 $t$ 的整面记录。确实按该稿证明，给定中层及上壳后 $g(X_\tau)$ 的条件均值仅依赖缓冲、盘外和上壳。反射后 $f$ 的负侧也同样成立。给定整层上下独立。将 $e^{-\tau H}f$ 和 $e^{-\tau H}g$ 在平方根密度变换的纤维中分别展开，半壳核带有上述各自的条件均值因子。两向量作矩阵元时，分母还原为给定缓冲、盘外的两壳联合密度，按上下条件独立即得到 (2)。先对有界柱函数作此计算，再用两端二次逼近和 $W_B$ 有界。

若 $P\in\mathcal M_r$ 为投影，令
$$
          \sigma(B)=E\langle A_e(\cdot;y),B_e A_e(\cdot;y)\rangle .
$$
这是 $\mathcal M_r$ 上有限的正规正泛函。具体在可测纤维基中，给定 $e$ 后对 $y$ 积分是一份正迹类密度，迹由半壳向量的范数平方控制，关于 $e$ 可积。可将其在更大的纤维作用空间上按盘外条件的常单位向量扩成正规泛函，再限制到 $\mathcal M_r$。由 Cauchy 和两壳同分布，
$$
               E|W_P|\le C\sigma(P).
$$
又 $W_P$ 只读中心固定球内资料，和两张远面的并有固定正间距。故它们的联合律对两组边际之积有共同密度上盖。两张远面可先只在有界区域读取，常数不依赖区域，再穷尽。取 (2) 的 $f=g$，绝对值后先用该密度上盖，再在两远面的联合律中用 Cauchy，得
$$
        \boxed{\qquad
         \|P e^{-\tau H}\|^2=\|e^{-\tau H} P\|^2\le C\sigma(P).
           \qquad}                                                \tag{3}
$$
左侧是算子范数。

## 截断后去掉算子范数

先对 $\|B\|\le N$，$\{e^{-\tau H}B\Omega\}$ 相对紧。用 (2) 取 $g=1$，它们是同一球内的有界读数 $W_B$ 条件到一张远面后的向量。该条件期望从球内资料的二次空间到远面二次空间是 Hilbert–Schmidt 算子，因为相对密度有界。

对于局部投影有
$$
            \lim_{\epsilon\downarrow0}
             \sup_{\|P\Omega\|\le\epsilon}\sigma(P)=0 .             \tag{4}
$$
若 $P_j\Omega\to0$，则 $P_j B'\Omega=B'P_j\Omega\to0$ 对全部 $B'\in\mathcal M_r'$ 成立。由真空分离及投影压缩，$P_j\to0$ 强收敛。于是正规性给 $\sigma(P_j)\to0$，证得 (4)。

现在取任意自伴 $B\in\mathcal M_r$ 且 $\|B\Omega\|\le1$，令 $P=\mathbf1_{\{|B|>N\}}$。有 $\|P\Omega\|\le1/N$，故
$$
       \|e^{-\tau H}P B\Omega\|
            \le C\sqrt{\sigma(P)}\longrightarrow0
$$
一致于 $B$。截后 $(1-P)B$ 的算子范数至多 $N$。由相对紧集的一致逼近得大热时的结论，取实闭包不变。若 $0<t<\tau$，用谱积分
$$
        \|e^{-tH}u\|\le
                \|e^{-\tau H}u\|^{t/\tau}\|u\|^{1-t/\tau}
$$
作用于向量差，便得全部热时的 (1)。

因此在任一固定圆盘中，不能有一列分属两两不交质量带的实单位向量，且其在某个有界能带上的范数都不小于同一正数。每份波经热时后仍互相正交，这将直接违反 (1)。
