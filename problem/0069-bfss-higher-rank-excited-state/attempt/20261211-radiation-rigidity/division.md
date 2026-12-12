# 交叉处首项有核时的二次检验

[入口](ATTEMPT.md) · Lacia · atlas-69

下面是一条局部解析引理。它给出[三阶顶点有核](vertex.md)时，如何在**同一个场**上取下一阶检验。先消去传输，再除去与两主符号之差成比例的耦合。若只把未经此处理的四阶顶点投到核和余核，所得量一般不是所需检验。

## 约定和结论

使用[交面](passage.md)或[复角片](lift.md)上的有限系统，先在 FBI 正则变换之前用左符号。取两个主符号
$$
q_P=q,\qquad q_T=q+\delta(x),\qquad
k=H_{q_T}\delta=H_q\delta\ne0
$$
于基点 $q=\delta=0$，$H_a=\partial_\xi a\cdot\partial_x-\partial_x a\cdot\partial_\xi$。令 $\Sigma=\{\delta=0\}$，$\Sigma$ 上先不约束协变量。方程为
$$
\begin{aligned}
P_T f&=h^3 B g,\quad P_T=\operatorname{Op}(q_T)+h A+O(h^2),\\
P_P g&=h^3 C f,\quad P_P=\operatorname{Op}(q)+h D+O(h^2),\\
C&=C_0(x)+h C_1(x,hD_x)+O(h^2).
\end{aligned}
\tag{1}
$$
矩阵 $A,D,B$ 的符号全纯一致有界，各误差均为真实解析算子乘相应 $h$ 幂，方程另允许自然权下指数小误差。$C_0$ 作为位置乘子在整个小片独立于动量，且在 $\Sigma$ 上有恒秩。假设在 $\Sigma$ 上可选一致解析的秩标准形，即下文的 $U_0,V_0$ 连同其逆在固定复片有界。尤其非零奇异值有一致正下界。下文还要求 $|k|$ 在基点有一致正下界，所选 $\pi$ 范数一致有界。以下用 $K$ 表示基点的核，$\pi$ 表示在目标上杀掉像的任一线性映射。记 $\dot C_0=H_{q_T}C_0,\ \ddot C_0=H_{q_T}^2 C_0$。

定义 $K$ 至所选目标的检验
$$
\begin{split}
\mathcal J=\pi\Bigg[
 C_1+\frac1{2ik}\Big(
 \ddot C_0-\frac{H_{q_T} k}{k}\dot C_0
  +2i D\dot C_0-2i\dot C_0 A+2D C_0 A
 \Big)\Bigg]\Big|_K .
\end{split}
\tag{2}
$$
各项只在基点取值，$A,D,C_1$ 取首值，允许一致 $O(h)$ 修正。若 $\mathcal J$ 具有一致正的最小奇异值，在[交面证明](passage.md)的同一权及两端增益条件下，仍有原点零动量的解析微支撑空邻域。这里不对 $C_1$ 的其余块作任何非退化假设。

## 消去两个对角输运

在 $\Sigma$ 取全纯可逆 $U_0,V_0$，使 $V_0^{-1}C_0 U_0=C_*$ 是一个常值秩标准矩阵，后若干列为零。取矩阵主符号 $U,V$ 由
$$
H_{q_T}U=-i A U,\qquad H_q V=-i D V
$$
从 $U_0,V_0$ 延伸，后两者只依赖位置。两个 Cauchy 问题在统一复片中非特征。令 $f=\operatorname{Op}(U)f_1,\ g=\operatorname{Op}(V)g_1$ 并用局部解析逆相乘。一般解析矩阵主符号的求逆在[递推 (3)](analytic.md)中允许 $|\alpha|$ 取至当前阶，因 $\partial_\xi^\alpha p/\alpha!$ 在固定小片一致有指数型常数，位置微分才消耗嵌套层，截到小常数乘 $h^{-1}$ 仍得指数小误差。故两对角变为
$$
P_{T,1}=\operatorname{Op}(q_T)+O(h^2),\qquad
P_{P,1}=\operatorname{Op}(q)+O(h^2).
$$
新 $C$ 主部是 $F=V^{-1}C_0 U$，次项记为 $F_1$。在 $\Sigma$ 上
$$
 F=C_*,\qquad F_1=V_0^{-1}C_1 U_0 .
\tag{3}
$$
确实 $U,V$ 在整个 $\Sigma$ 上与协变量无关，$\partial_\xi V^{-1}$ 在那里为零，逆符号的一级修正也为零。$C_0$ 是位置乘子，故左乘法的全部一级导数项消失。

## 去掉零阶法向变化

写 $F=C_*+\delta R$，$R$ 在片中一致全纯。令
$g_2=g_1+h^3\operatorname{Op}(R)f_1$。
代回两个方程，新增对角项只有 $O(h^6)$，反向行仍有 $h^3$。正向符号要加
$$
P_{P,1}\operatorname{Op}(R)-\operatorname{Op}(R)P_{T,1}
 =\operatorname{Op}\big(-\delta R+(h/i)H_{q_T}R\big)+O(h^2).
$$
这是左合成式，因 $\partial_\xi q=\partial_\xi q_T$。故新正向符号在整个片上是
$$
C_*+h\big(F_1+(1/i)H_{q_T}R\big)+O(h^2).
\tag{4}
$$
在基点上对 $F=C_*+\delta R$ 沿 $H_{q_T}$ 微分两次，得
$$
H_{q_T}R=\frac1{2k}
\left(H_{q_T}^2F-\frac{H_{q_T}k}{k} H_{q_T}F\right).
$$
由 $H_{q_T}V^{-1}=iV^{-1}D$ 在 $\Sigma$ 成立（$H_{q_T}-H_q$ 纯协变量方向），对 $F$ 的二次微分中，两次全打到左端或全打到右端的项被核和余核消去。其余逐项展开并用 (3)，恰给 (2)，两侧只差基的可逆变换。特别是 $D C_0 A$ 的系数非零；这一项同时看见两张面的内部输运。

## 伸缩核列

按 $C_*$ 的非零列与零列分解 $f_1=(f_b,f_d)$。令 $f_2=(f_b,h f_d)$，把第一方程左乘同一常值对角伸缩。标量主部不变，$O(h^2)$ 在这次非酉共轭后至多为 $O(h)$。反向项仍为 $h^3$ 乘有界符号。由 (4)，正向项变为 $h^3$ 乘一致有界解析矩阵，基点上其前列为 $C_*$ 的非零列加 $O(h)$，后列向余核的投影就是 (2) 加 $O(h)$ 的等价矩阵。因此它有一致的最小奇异值下界。可直接使用[交面估计 (5)–(14)](passage.md)。

以上解析变换只需固定小复相片，缩小前后两端在原片的开增益区内；解析算子不会在已有增益处生成微支撑。所有有限幂的伸缩及逆伸缩均保持局部亚指数界和指数增益。取回 $f,g$ 得结论。引理也说明，当 (2) 仍有核时，不能由三阶顶点的逐点核维数直接推断封闭或泄漏。

## 规范及精度检查

识别 $C_1$ 时，[真实增广列的比较](analytic.md)必须实际做到 $O(h^5)$ 余项，即将固定列及对应有效块再保留一级。$C_1$ 取权和复角拉回**之后**、适配 FBI 变换之前的完整左符号。公式 (2) 也可作以下独立检验。先令 $g\mapsto g+h^3\operatorname{Op}(R_0)f$，则
$$
 C_0\mapsto C_0-\delta R_0,\qquad
 C_1\mapsto C_1+(1/i)H_{q_T}R_0+D R_0-R_0A .
$$
相应的 $\dot C_0,\ddot C_0$ 在基点的增量为 $-kR_0$ 及 $-(H_{q_T}k)R_0-2k H_{q_T}R_0$，代入 (2) 正好全部抵消。故只要在 $\Sigma$ 上对所有动量的 $C_0$ 独立于动量，也可将其余部分用上述除法去掉。若直接用 (2)，必须保留 $C_0$ 在交面以外的完整导数。该放宽同样可从 (3) 验证，因 $\partial_\xi C_0=0$ 在 $\Sigma$ 成立。
