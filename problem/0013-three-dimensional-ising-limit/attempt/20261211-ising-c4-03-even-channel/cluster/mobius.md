# 真面 Möbius 导子的反对称积分

ising-c4-03，Lacia。收束交接稿，仅记录本轮的两项代数推导。固定同一枚实际磁切线，用 [逐槽修正 (1)–(4)](../../20261211-ising-kac-fold/generator/velocity.md)、[高斯窗 (1)–(5)](../../20261211-ising-kac-fold/generator/commutator.md)、[两端链式法则 (2)](../plane/chain.md)及[共面逐边公式 (1)–(4)](../../20261211-conformal-locality/choice/magnetic/planar.md)为候选前提。未证明 Comparator C。

## 六个导子的同一形式

设 $\xi$ 为真面磁场，$F,G$ 为光滑紧支面窗的多项式，$\partial_x F$ 表磁坐标形式微分，即 $\partial_x\xi(f)=f(x)$ 后按乘积律延拓。以下内积作双线性配对。对平面 Möbius 速度 $v$，置
$$
 \lambda_v=\operatorname{div}v/2,\qquad
 j_v(x,y)=v(x)\cdot(y-x)+\tfrac12\lambda_v(x)|y-x|^2 .
$$
写 $a\wedge b=a(x)b(y)-b(x)a(y)$，$q(x)=|x|^2$。平移 $e_i$、旋转 $(-x_2,x_1)$、伸缩 $x$ 及特殊共形 $2x_i x-|x|^2 e_i$ 分别给
$$
    1\wedge x_i,\qquad x_1\wedge x_2,\qquad
    \tfrac12\,1\wedge q,\qquad x_i\wedge q .
$$
故每个 $j_v$ 都反对称。用高斯窗稿的 $\delta_v\xi(f)=\xi(-\operatorname{div}(vf))+V(\lambda_v f)$，有
$$
 \boxed{\quad
 E[(\delta_v F)G]= E\iint j_v(x,y) k(x,y)
   [\partial_x F\,\partial_y G-\partial_y F\,\partial_x G]
                                 M_1(dx)M_1(dy) .
 \quad} \tag{1}
$$
$k,M_1$ 按两端稿已并入单位的版本。多项式导数在这里只需逐项作与 $G$ 的配对。

确实，对角外 $2E[k(x,y)M_1(dx)M_1(dy)\prod_i\xi(f_i)]$ 是相应分离核的双法向导数 $D_{xy} S$ 配其余各窗再乘 $d^2x\,d^2y$。由两端稿 (2) 的非负面源式乘回配分，在零源处逐项求导和极化得到。也可用两端稿 (1) 与[法向密度 (1)](../plane/score.md)核对。对非负窗由共面逐边上盖，密度至多 $K_0(x,y)$ 乘其余磁矩，$K_0=-K'(r)/r$，$K=g^2$。绝对矩的对应上盖由偶次矩与 Cauchy 得，实有号窗先拆成非负窗。括号与 $j_v$ 分别在对角有一次零点，$r^2K_0\lesssim K$ 在二维局部可积。

将各磁窗放进分离核，$\xi(-\operatorname{div}(vf))$ 对应位置微分，按共面逐边公式给第一项 $v(x)\cdot(y-x)$，$V$ 给第二项。先在全部点距大于 $\epsilon$ 的区域积分。分部积分的截断误差对两个被 $v$ 同时移动的槽用速度差，跨 $F,G$ 的两槽用交换其窗后的反对称差，均多得一次点距，按 Wick 上盖去掉截断。具体取对所有点置换不变的光滑截断 $\prod_{i<j}\chi(|z_i-z_j|/\epsilon)$，对每条被微分的边交换两端，其余截断和磁核皆不变。$F$ 内两槽因 $j_v$ 反对称抵消，跨槽项按 $x,y$ 交换平均，得到 (1)。没有将近对角的两份一阶奇性分别当作绝对可积。

## 两点上的同一复二次权

将真面认作复平面。取互异的 $x,y$，$a=(y-x)/2$，$b=(-a_2,a_1)$。在以下配对中先对独立变量的二点核求导后乘相应的系数，不对 $a,b$ 求导。令 $\nabla$ 表空间位置导数。设 $L=r\partial_r$，$T(y-x)=E[V(x)V(y)]$ 按高斯窗稿的分布约定。则
$$
 \boxed{\quad T(y-x)-\tfrac14 L^2K(r)=
 E\!\left[
  \big(V(x)+(-a+i b)\cdot\nabla\xi(x)\big)
  \big(V(y)+( a+i b)\cdot\nabla\xi(y)\big)
 \right] .
 \quad} \tag{2}
$$
右边是展开后读二点分布的简记，不取复共轭。交叉项为 $2a\cdot\nabla(-LK/2)=-L^2K/2$，两导数项为 $(a a^\top+b b^\top):\nabla^2 K=L^2K/4$。等式也在全平面分布意义下成立，因 $r^2K(r)\to0$ 且 $K$ 局部可积，对角不会在这些带齐次权的导数中另添项。

两槽各自在与普通磁多项式配对时使用的逐边权恰为同一多项式
$$
   \frac12\overline{(z-x)}(z-y)
   =\frac12|z-x|^2+(-a+i b)\cdot(z-x)
   =\frac12|z-y|^2+(a+i b)\cdot(z-y).
$$
这里的 $z$ 是与所测槽相配的另一面点。此句只说明单槽配对，不允许对 $V(y)$ 再套未经证明的磁柱链式法则。高斯窗稿所需的符号正是 (2) 与高斯自卷积配对非正。本式没有给出该符号。尤其双线性复配对没有范数正性。也尚未证明任一三次相容外响应在一张真面上为零。[单面检出](../order/single.md)给这一条件的用途。仅作候选交接记录，未复核全链或形式化。
