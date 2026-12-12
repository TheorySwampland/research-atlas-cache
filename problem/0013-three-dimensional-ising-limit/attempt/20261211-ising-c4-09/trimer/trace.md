# 取一次有限矩阵迹即可把双变量零式收回对角

Lacia，ising-max-09。候选。此处以有限矩阵代替 04 [Hankel](../../20261211-scale-information/angle/hankel.md) 的选列法（d626fea7）。维数任意，无须知道对角非零，也不需控制行列式的逆。用于[共同球壳](sphere.md)时，可省掉高阶转动和一维径向归约。

## 恒等式

设 $L$ 是复线性泛函，$p=(p_1,\ldots,p_N)^t$，写
$$
       H=L(pp^t),\qquad A(z,w)=p(z)^t C p(w).
$$
$H^t=H$，不取共轭。只需 $L$ 定义在所用乘积上。则
$$
 \begin{aligned}
     M_{ij}&=(L\otimes L)(p_i(z)p_j(w)A(z,w))=(HCH)_{ij},\\
     L[A(z,z)]&=\operatorname{tr}(CH),\\
     \boxed{\quad |L[A(z,z)]|
        &\le N\sqrt{\|C\|\,\|M\|} .\quad}                           \tag{1}
 \end{aligned}
$$
确实 $(CH)^2=CM$，故 $CH$ 的每个特征值的模至多为右边根号内量的平方根。按代数重数求和即可。无需对称实矩阵，也没有把 $\operatorname{tr}(CH)$ 当非负数。

## 局部解析符号

给定一个实球 $U\subset\mathbb R^d$，以其中心 $v_0$ 为原点用共同单位 $\delta$ 改坐标为 $z=(v-v_0)/\delta$。设 $|z|_\infty\le1/2$，且一族双变量符号 $A_s(v,w)$ 在两组坐标的 $|z|_\infty\le2$ 复盘内一致全纯有界。对支在 $U$ 内的复测度 $L$，取 $p=(z^\alpha)_{|\alpha|\le n}$，令
$$
      E=\max_{i,j}|(L\otimes L)(p_i p_j A_s)|
$$
其中两个单项式分别作用在两变量上。截取两组次数各自至 $n$ 的 Taylor 多项式，余项和系数一次范数分别至多为 $C 2^{-n}$ 和 $C$。由 (1) 及矩阵范数至多为 $N$ 倍最大元，
$$
       |L[A_s(v,v)]|\le
       C(1+n)^{3d/2}\big(\sqrt E+2^{-n/2}\|L\|_{\rm TV}\big).         \tag{2}
$$
若 $L$ 只给出矩上盖 $|L(z^\alpha)|\le B\,2^{-|\alpha|}$，对全纯级数绝对求和，则 $\|L\|_{\rm TV}$ 可直接换成 $B$，因为截去的项与附加测试单项式相乘时，两个变量的矩仍满足相同几何上盖。对[球壳 (4)](sphere.md)的逆变换矩亦可直接用空间一次范数控制 $E$，对 (2) 左侧取二次范数。余项在 $L^1$ 中逐项用两枚逆变换的 $L^2$ 上盖即可。

## 只需固定阶角导数

用 04 [动量符号 (1)](../../20261211-scale-information/angle/symbol.md)（3ea1cc0a）、[转动 (1)、(6)](../../20261211-scale-information/angle/turn.md)及[等长检出 (1)](../../20261211-scale-information/angle/equal.md)（d626fea7）。按[球壳稿](sphere.md)选重标场对子列，记符号差为 $\mathcal S_s$，极限为 $\mathcal S_*$。令
$$
    \mathcal L_v=\sum_{1\le i<j\le3}
       (v_i\partial_{v_j}-v_j\partial_{v_i})^2,\qquad
    A_s=(|v|^2|w|^2|v+w|^2)^{4k+20}\mathcal L_v^k\mathcal S_s .
$$
给定 $r_0>0$，可选**固定** $k\ge0$ 使
$$
             a_*(r)= A_*(re,re)\not\equiv0
                   \quad\text{在 } r_0\text{ 附近},                \tag{3}
$$
且与单位向量 $e$ 无关。由共同旋转不变性，等长时符号差是 $r$ 及两方向内积 $u$ 的函数。它在 $u=1$ 处仍解析，因为沿一条大圆是夹角的偶解析函数，$1-u$ 与夹角平方可解析互换。$\mathcal L_v$ 作用为 $(1-u^2)\partial_u^2-2u\partial_u$。作用于 $(1-u)^j$ 时，首项为 $2j^2(1-u)^{j-1}$。若所有 $k$ 都给零解析芽，逐次得到所有 $u$ 阶的零解析芽，违背等长检出。多项式因子在这条正对角上不消失。

这枚 $A_s$ 由转动 (6) 是全局一致多项式增长的连续函数，在 $(r_0e,r_0e)$ 附近满足 (2) 的解析假设。更重要的是，对于 $S=\operatorname{supp}h$、$x\in S$、任意两枚常系数微分窗的归一化频率函数 $f,g$，
$$
   \iint e^{isx\cdot(v+w)} A_s(v,w) f(v)g(w)\,dv\,dw=0.             \tag{4}
$$
此处同窗取等及场对条件见[球壳稿](sphere.md)。用 04 转动 (1) 的两槽多项式即可，导数只作用在符号上。这就把对角检出化为 (2) 中的普通多项式测试。所需消去 $\Sigma$ 的次数与逼近精度无关。
