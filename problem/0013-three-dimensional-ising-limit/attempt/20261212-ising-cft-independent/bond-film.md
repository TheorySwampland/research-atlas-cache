# 同列临界薄膜的键均值与热一点

采用[真实膜](signed-film.md)的全部输入，仍是精确临界、零场、原格最近邻，自旋磁列与[热单位 (3)](input.md)相同。$m_R/R\to T>0$，短边 $m_R$ 的标记为 $\eta=\pm1$。将一枚任意位置、任意取向的键 $b$ 提升到全格图表，记两端自旋乘积为 $A_b$；若跨越定义负号的那排边须带相应符号。则
$$
 \boxed{\qquad
   \lambda_R(E_{m_R,\eta}A_b-q_1)
               \longrightarrow B_X^\eta(T)
      =\lim_{h\downarrow0} E_{\nu_X^\eta(T)} V_h(0).
                         \qquad}
 \tag{1}
$$
这里 $V_h$ 是[磁平方 (1)](square.md)，分子的减项和分母均指同一全格临界真空，保持原热单位。两侧相差的极限余项为 $O_T(h^\gamma)$，$\gamma>0$。特别
$$
      |B_X^\eta(T)|\lesssim 1/L_X(T),\qquad
        B_X^\eta(T)=\frac{B_{X^{[T]}}^\eta(1)}{L_X(T)}
 \tag{2}
$$
在[同列换尺 (5)](limit.md)的方差约定下成立。若同一切线有 D，则右端为 $T^{-e}B_X^\eta(1)$，其中 $e$ 为热维数。

取 $r=\min(1,T)/8$，沿举定的键起点平移原点。格盒 $Q_{rR}$ 严格在提升图表内。给出其壁和外部，内部所有相互作用均为临界值。壁上的每一种有限记录在全格原律下都有正概率。因此[格平方投影 (5)](square.md)给
$$
 \left|E_{m_R,\eta}\big[V_{R,h}(0)-\lambda_R(A_b-q_1)\big]\right|
    \le C(h/r)^\gamma p_{rR}/p_R,\qquad
 \left|\lambda_R(E_{m_R,\eta} A_b-q_1)\right|\le C p_{rR}/p_R .
 \tag{3}
$$
在 $hR$ 充分大、$h$ 充分小时一致。方向可由全格对称换掉，或对换向后的键再用[热秩一 (1)](../20261211-tangent-uniqueness/thermal/rank.md)。固定 $h$ 时，由[局部矩收敛](signed-film.md#格距极限)和[全格热荷 (2)](../20261211-tangent-uniqueness/thermal/charge.md)，第一项中的 $V_{R,h}$ 均值有唯一极限。令 $h\downarrow0$，即得 (1)。将物理单位从 $R$ 换到 $TR$ 后，$\lambda_{TR}/\lambda_R\to L_X(T)$，短周在新单位中趋于一。由 (3) 在 $T=1$ 的一致上盖即得 (2)。未在实际有号图上施加任何铁磁有序差分。

## 另有同一磁切线的 E 时

再用[真空热初级 (1)–(3)](primary.md)、[球上代表 (1)–(3)](state.md)及[闭圈局部极限 (1)](flat.md)。在原约定下 $\epsilon$ 的二点系数为 $p^2>0$，$\epsilon_1=\epsilon/p$。则
$$
       B_X^\eta(1)=p\,b_{\epsilon_1}^\eta,\qquad
       b_{\epsilon_1}^\eta
        :=\lim_{t\downarrow0} t^e
           \frac{\operatorname{Tr}(e^{-tD}C_\eta\epsilon_1(n))}
                {\operatorname{Tr}(e^{-tD}C_\eta)} .
 \tag{4}
$$
$n$ 为单位球面上一点，$C_-$ 为磁翻号，$C_+=1$。[轻场 (1)](light.md)中的 $b_{\epsilon_1}$ 对应 $\eta=+$。当 $\eta=-$ 时只作有号迹的比，不作正的 Hilbert 空间态。

为使 (4) 不依赖热插入接触处的解释，在半径 $1/t$ 的球上选一点为原点，沿[展开坐标](flat.md)保留固定小球 $B$，免于碰到闭合缝。两端留下间隔有正下界的展开段，整圈相对于该段临界真空的密度只读两端，归一并为正。对每个充分小的固定 $t$，外端有界测试均可与真空中 $V_h(0)$ 的投影配对，投影的极限就是球上 $\epsilon(0)$ 的代表。误差在上确界下为 $C_B h^\gamma$。确实在 (3) 的原格条件式中先让两枚 $h,h'$ 的平方分别减去同一枚键，测试任一外部有界磁柱，传到 $X$ 后误差至多 $C_B(h^\gamma+(h')^\gamma)$ 乘测试的一次范数。给定较小同心球外的全部磁记录即可延拓到外部可测测试，极限按[热初级的径向态](primary.md#径向谱中的位置)与[态代表](state.md)识别。端面磁迹也属此域。因整圈端点密度一次范数为一，这个余项对 $t$ 一致。现在固定 $h$ 传到平膜，再令 $h$ 趋零，用 (1) 即得 (4)。不需热协方差在原点可积。
