# 单跳恢复对三次外响应也能给出多三次的误差

用[差分三次恢复](contrast.md)的 $D,p_D$ 及候选前提。$H$ 是三次相容外泛函，消常数，对任意半径 $R$、任意球心和只读该球的读数 $F$，
$$
       |H(F)|\le C_H R^3 E|F|.
$$
使用[外代表][external]，即能取在半径 $2R$ 以外、上界 $C C_H R^3$ 的代表。独立噪声先平均。可以取[标量与法向应力的组合](height.md)或其中任一分量。

## 结果

在[单跳稿 (2)](contrast.md)中增加几个固定倍率，仍取三次估计 $Z_\epsilon$。写 $U_\epsilon=Z_\epsilon-X$。则对任意实光滑紧支窗 $f,g$，
$$
 \boxed{\begin{aligned}
     |H(U_\epsilon(f)U_\epsilon(g))|
        +|H(U_\epsilon(f)X(g))|
               &\le C C_H\epsilon^{D+p}\|f\|_2\|g\|_2,\\
     |H(Z_\epsilon(f)Z_\epsilon(g))-H(X(f)X(g))|
               &\le C C_H\epsilon^{D+p}\|f\|_2\|g\|_2,
 \end{aligned}}                                                       \tag{1}
$$
其中 $p=3-2\Delta$，即 $D+p=3+p_D$。常数无需依赖窗支撑多大。若第一行的两个窗支撑间距为 $d\ge\epsilon$，再增加有限几档，就可以在右端多乘 $(\epsilon/d)^m$，$m$ 为预定的任意正数。

## 直接消去到点磁态

把[单跳稿](contrast.md)中需要消掉的球面能级上限从 $D/2$ 提高到 $K>D+3+m$。首奇态保留。无需实际观测裸点。以 $x$ 为中心向半径 $l\ge C_0\epsilon$ 的球外预测时，$X(x)$ 的预测为 $l^{-\Delta}S$ 的同尺代表。加噪三次估计在积掉噪声后，首奇态的投影恰为此向量。其余在 $K$ 以下全消。故对每个这样的 $l$，
$$
      \big\|E[U_\epsilon(x)\mid\mathcal F(B_l(x)^c)]\big\|_2
                \le C\epsilon^{-\Delta}(\epsilon/l)^K .             \tag{2}
$$
裸点的条件投影可先用磨光窗，再在有正缓冲的球面二次空间取极限。[球面传递][sphere]给其范数及分离提取。普通均方误差仍适用原证明，将 $X$ 与同样各档平滑窗的加权和比较。

若 $s=|x-y|\ge 4 C_0\epsilon$，取半径 $s/3$ 的两个分离球。两处噪声独立，用一个更大球的共同外代表。给定两球的外部后分别预测两端，(2) 与 Cauchy 给出
$$
 \begin{aligned}
   |H(U_\epsilon(x) U_\epsilon(y))|&\le
                  C C_H s^3\epsilon^{-2\Delta}(\epsilon/s)^{2K},\\
   |H(U_\epsilon(x) X(y))|&\le
                  C C_H s^{3-\Delta}\epsilon^{-\Delta}(\epsilon/s)^K .
 \end{aligned}                                                        \tag{3}
$$
这两式只在分离处使用。由 $K$ 的选择，在 $D$ 维按距离大于 $d$ 的尾部作积分，均有 (1) 所需上盖及附加幂。

近距时，按边长 $\epsilon$ 的立方分解 $f,g$，保留相邻固定圈的**整对**小块，其余用 (3)。每对由半径 $C\epsilon$ 的共同球支付 $C C_H\epsilon^3$。对单个块 $Q$，
$$
     \|X(1_Q f)\|_2+\|Z_\epsilon(1_Q f)\|_2
                           \le C\epsilon^{D/2-\Delta}\|1_Q f\|_2 .
$$
第一项用可积二点，第二项用固定阶矩和 Cauchy。每块只配固定多次，求和得 $C C_H\epsilon^{3+D-2\Delta}\|f\|_2\|g\|_2$。这证明第一行，双线性展开给第二行。

## 一个边界

式 (1) 允许在任意大窗上估算这份**局部构造**的误差，尤其用一份单向差分报告可在有号意义上恢复 $c|x-y|^p$ 这个增长核。把 $Z_\epsilon$ 换成全空间后验均值时，普通均方误差虽只会下降，有号二次型却没有同样的最小性质。因此不能直接把 (1) 用在全报告的对数似然导数上。

[external]: ../../20261211-c4-06-exterior-response/information/primitive.md
[sphere]: ../../20261211-conformal-locality/radial/space.md
