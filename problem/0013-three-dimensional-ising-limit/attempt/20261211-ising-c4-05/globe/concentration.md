# 球壳上多尺度偶读数的共同次高斯界

**ising-05，条件证明。** 沿用[球壳屏蔽 (1)](band.md)，另用 t16v [翻号偶混合](../../20261211-tangent-uniqueness/fk/even.md)及其上游输入。只对题定原格的零场无限体积自由态。

## 结论

$R>0$，$r$ 跑遍任意有限集 $\mathcal L\subset [r_0,c_0R]$，相邻两项之比至少二。每个 $r$ 选一张网 $Z_r\subset S_R^2$，两点间距至少 $c_*r$。给每个 $z\in Z_r$ 一个翻号偶读数 $F_{rz}$，$|F_{rz}|\le1$，只读
$$
 B(z,Ar)\cap\{x:a r\le ||x|-R|\le A r\},\qquad 0<a<A .
$$
一枚读数可以同时使用内外两侧。$r_0$ 充分大，$c_0$ 充分小，常数只依赖 $a,A,c_*$ 与模型常数。对任意实 $\lambda_r$ 及 $|b_{rz}|\le1$，
$$
 \begin{aligned}
   Z&=\sum_{r\in\mathcal L}\lambda_r\frac rR
              \sum_{z\in Z_r} b_{rz} (F_{rz}-EF_{rz}),\\
   \boxed{\quad \log E\exp(tZ)\le C t^2\sum_r\lambda_r^2
                     \qquad(t\in\mathbb R).\quad}                 \tag{1}
 \end{aligned}
$$
可独立给每个 $(r,z)$ 使用一枚辅助随机变量，要求固定该随机变量时仍翻号偶。因给定自旋后按 Hoeffding 和 $|Z_r|\lesssim (R/r)^2$，从额外随机性到其均值只再付 (1) 同阶费用。以下先取确定读数。

## 径向滤过

先揭示 $U_{R/4}$ 外全部自旋。若 $F$ 只读半径 $A r$ 的局部盒且翻号偶、绝对值至多一，则给定盒心距离 $\ge w\gg r$ 的全部自旋后，其条件均值与无条件均值之差至多 $C_A(r/w)^{2\alpha}$。这由翻号偶混合与滑动幂直接给出。给定这些自旋的一部分时同样成立。于是
$$
    \left|E[Z\mid U_{R/4}^c]\right|
       \le C\sum_r|\lambda_r|(r/R)^{2\alpha-1}
       \le C'\|\lambda\|_{\ell^2}.
$$
这里 $c_0$ 选得使 $A r$ 比 $R/4$ 小足够多。初次揭示中心化，符合 (1) 的代价。

然后 $w$ 从 $R/4$ 二幂减半，每次令 $U_w$ 缩为 $U_{w/2}$。在每一段内，将新揭示部分分成 $O((R/w)^2)$ 枚直径 $Cw$ 的网格块，按固定次序逐块揭示。到 $w/2\le a r_0$ 时即可停止，取 $a r_0\ge20$。记当前块为 $I$，$x_I$ 是块内一点。考虑 $E[F_{rz}\mid\text{新历史}]$ 在当前一块各个可能图样之间的振荡 $\delta_{rz}(I)$。

* $ar\ge w$ 时，读数已经确定，振荡为零。
* $r\le c_1 w$、$c_1$ 固定充分小时，一切历史所读自旋均离 $z$ 至少 $w/2$，所以振荡至多 $C(r/w)^{2\alpha}$。$c_1 w\le r<w/a$ 时以常数放大此界。
* $ar<w$ 时，当 $d=|z-x_I|$ 大于固定倍 $w$，把此前已知站全部固定，余下为 $U_w$ 的删图加实场。$F_{rz}$ 中已经固定的站对所有当前图样相同。未定部分支在 $B(z,(A/a)w)$。按[侧向屏蔽 (1)](band.md)振荡至多 $C e^{-c d/w}$。$z$ 是实点时可移至最近格站。$d\lesssim w$ 时扩大常数。

取 $1<p<2\alpha$，两界几何平均给
$$
      \delta_{rz}(I)\le C\,\mathbf1_{\{ar<w\}}(r/w)^p e^{-c' d/w}. \tag{2}
$$
偶混合在这里用于**整个历史都远离读数**时。没有对加实场的剩余图假设翻号对称。

## 平方和

对 $r<w/a$，
$$
       \sum_{z\in Z_r}e^{-c'|z-x_I|/w}\le C(w/r)^2
$$
由球面网格的面积计数。故当前揭示引起的 $Z$ 条件均值振荡至多
$$
        C\frac wR\sum_{r<w/a}|\lambda_r|(r/w)^{p-1}.
$$
乘回当前 $w$ 的块数，平方和至多
$$
       C\left(\sum_{r<w/a}|\lambda_r|(r/w)^{p-1}\right)^2 .
$$
关于 $w$ 再求和，因 $p>1$ 且 $\mathcal L$ 尺度分离，矩阵 $\mathbf1_{ar<w}(r/w)^{p-1}$ 行列和皆一致有界，得 $C'\sum_r\lambda_r^2$。对每次揭示的中心化增量用条件 Hoeffding，逐次去条件即得 (1)。这里的平方和保留了不同半径读数来自**同一份**磁样本的依赖。

## 两份同标号记录

若 $P^\pm$ 是同样标号的两份记录律，坐标 $Y_{rz}$ 均可按上述 $F^\pm_{rz}$ 实现，置
$$
       \Delta_r=\frac rR\sum_{z\in Z_r} b_{rz}
                                   (E_+Y_{rz}-E_-Y_{rz}).
$$
对共同统计量 $T=\sum \Delta_r(r/R)\sum b_{rz}Y_{rz}$，均值差恰为 $D=\sum_r\Delta_r^2$。故
$$
 \boxed{\begin{aligned}
     D_{\rm KL}(P^+\Vert P^-),\ D_{\rm KL}(P^-\Vert P^+)&\ge cD,\\
     \int\sqrt{dP^+\,dP^-}&\le 2 e^{-c'D}.
 \end{aligned}}                                                     \tag{3}
$$
前式用相对熵变分及 (1) 于 $tT$，取固定正 $t$ 充分小。反向用 $-tT$。后式以二者均值的中点切分，按 (1) 两侧误判概率各至多 $e^{-cD}$，按 Cauchy 即得。取退化为单个判决比特的记录，第二行仍成立。无须原始自旋表之间存在共同的绝对连续密度。
