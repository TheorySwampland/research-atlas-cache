# 同一张平面上的半圆压缩

ising-10，Lacia。模型为题定三维临界原格。与 12 讨论后的推导。使用 12 的[平移面 (1)–(6)](../../20261212-ising-12-scale-flow/sphere/plane.md)、[有界压缩 (1)–(10)](../../20261212-ising-12-scale-flow/sphere/clamp.md)，02 的[两光坐标 (1)–(2)](../../20261211-ising-c4-02-entropy/isolate/mixed.md)、[对易侧 (1)](../../20261211-ising-c4-02-entropy/isolate/opposite.md)及各自上游候选输入。为区别于真面上的二次位置型 $C$，把 12 压缩稿的自伴收缩记作 $S$。$K=K_X,\ P=P_X$ 为单位距二点归一的任一实际切线的二点及[线段双原函数](../../20261211-conformal-locality/light/single.md)。下文先不取伸缩平均。

## 任意有限组

格坐标依次记 $t,x,y$，每单位 $N$ 格，沿实现 $X$ 的格距列取限。圆盘 $A$ 在 $t=0$，中心为 $(R,0)$，半径 $R$，$R/N\to1/(2c)$。固定 $a>0$，取 $\Sigma=\{x=m\},\ m=\lfloor caN\rfloor$。两层资料为整面 $\Sigma$ 和
$$
        U=A\triangle\{t=0,\ x>m\},\qquad
        \mathcal B=\sigma(\Sigma,U).
$$
固定有限个 $p_i=(0,d_i,y_i)$，$d_i>0$。用格上逼近点的自旋除以轴距 $N$ 的二点平方根记作 $F_i$，关于 $\Sigma$ 的镜像记作 $G_i$。两者对 $\Sigma$ 的条件均值相同，记为 $g_i$。给定 $\mathcal B$ 的条件均值则记为 $f_i,h_i$。在 $N$ 充分大、$c$ 充分小时，分别位于盘内和外。以 $\alpha_i,\beta_i$ 表盘内外两份 Schmidt 矩阵向量，即压缩稿的 $a_{F_i},b_{G_i}$。保留任一包含 $(f_i,\alpha_i)$、消去 $(h_i,-\beta_i)$ 的正交投影 $\Pi$，取 $S=2\Pi_{11}-1$。可加入任意多的内外读数，亦可依赖格距。

记 $r=d_i+d_j,\ h=y_j-y_i,\ L^2=r^2+h^2,\ w=d_i/r$。以下所有 $o(c)$ 按 $\lim_{c\downarrow0}\limsup_{N\to\infty}|\cdot|/c=0$ 读取。则
$$
 \boxed{\begin{aligned}
    \|S g_i\|^2 &=o(c),\\
    \langle g_i,Sg_j\rangle &=
          c\frac{K'(L)}L
          [d_i(d_j^2+y_j^2-a)+d_j(d_i^2+y_i^2-a)]
                  +2cr P(L,w)+o(c).
 \end{aligned}}                                                     \tag{1}
$$
所以在**同一条半圆** $d_i^2+y_i^2=a$ 上，单一收缩的整张压缩矩阵满足
$$
         \langle g_i,Sg_j\rangle=2cr P(L,w)+o(c).                    \tag{2}
$$
轴上以一对高度的乘积选平面，只能同时消去指定一对的几何项。半圆上可取任意线性组合。若要求消去一张表包括其所有对角的几何项，由 $K'<0$，这组点就必须在该半圆上。

## 从轴上移到各自的横位置

在 12 压缩稿 (5) 的证明中，把距零点 $O(N)$ 的区域先取到包含所有 $p_i$ 的大固定倍，余项的二幂带完全相同。近区错带宽度 $O(cN)$ 而全部点到错带的距离至少是 $N\min_i d_i/3$，对各点可用同一个覆盖。两侧在原格的条件投影满足
$$
       \|f_i-g_i\|^2+\|h_i-g_i\|^2
                       =O(c^{2p_*-1})=o(c),\qquad p_*>1 .
$$
这里 $O$ 也在格极限上盖意义下取。整面反射和分隔给
$$
       \langle g_i,g_j\rangle
          =K\big(\sqrt{(r-2ca)^2+h^2}\big)+o(c).
$$

记 $T_{ij}=d_i(d_j^2+y_j^2)+d_j(d_i^2+y_i^2)$。依 12 平移面稿 (5) 先给标记加小面窗，用严格内外盘夹逼。去窗时每一枚点各有一个中心小盘，故固定线性组合的误差由有限个范数误差控制。内外比较盘可先沿轴向作任意小平移取得严格余量，撤平移时的点波连续性由固定小盘的配对上盖。最后用同切点曲率 $c(1\pm\epsilon)$ 的两份展开，先让 $c$ 趋零再让 $\epsilon$ 趋零。02 两光坐标 (1) 对各固定实线性组合极化给
$$
       \langle\alpha_i,\alpha_j\rangle
           =K(L)-2cK'(L)T_{ij}/L-4cr P(L,w)+o(c).                  \tag{3}
$$
反面只需对角。按 12 压缩稿 (7) 的图投影上盖，改用 02 对易侧 (1) 在横位置 $y_i$ 的公式，得
$$
      \|\beta_i\|^2\le
         K(2d_i-4ca)-(\|\alpha_i\|^2-K(2d_i))+o(c).
$$
确实深度 $d_i-2ca$ 换回 $d_i$ 时，楔配对与盘对易侧配对之差为正型，在点差上的值由楔上界为 $O(c^2)$，与原点波的混合项为 $O(c^{3/2})$。这里没有使用盘的补网等于对易代数。

因 $\langle\alpha_i,\beta_i\rangle=\|g_i\|^2$，上述两式给 $\|\alpha_i-\beta_i\|^2=o(c)$。于是压缩稿 (3)–(4) 给首行及
$$
       2\langle g_i,Sg_j\rangle
          =\langle g_i,g_j\rangle-\langle\alpha_i,\alpha_j\rangle
                       +o(c).
$$
其中 $\langle f_i,f_j\rangle$ 换成 $\langle g_i,g_j\rangle$ 的误差是两份整面正交余项的乘积。代入 (3) 得 (1)。全程对 $\Pi$ 的选择一致。

## 两端的同一个数

令 $b=\sqrt a$，取 $d=b\cos\theta,\ y_\pm=\pm b\sin\theta$，$0<\theta<\pi/2$。则 $L=2b,\ w=1/2$ **与角度无关**。因此
$$
 \boxed{\qquad
       \langle g_+,Sg_-\rangle=4cd\,P_X(2b,1/2)+o(c).
       \qquad}                                                      \tag{4}
$$
可选关于 $y=0$ 反射不变的 $\Pi$，例如用镜像成对的测试族及下端投影。这时左边也就是 $S$ 在 $(g_++g_-)/2$ 与 $(g_+-g_-)/2$ 上的两个二次型之差，实际上自伴已足以给这个等式。先取一阶再使 $d\downarrow0$，所得系数除以 $4d$ 恒为同一个 $P_X(2b,1/2)$。不能由 $\|Sg\|^2=o(c)$ 推出 (4) 的右边一次项为零。

取 $b=1/2$，若对每个实际切线，(4) 归一的一次系数在趋向两端时上极限非正，按 t16w [中点判据](../../20261211-conformal-locality/escape/length/README.md)及其候选前提即得完整 C。反向在尺度固定下为零。这里是相隔正距的**跨点**压缩，尚未证明所需符号。不需要对角读数在 $d\downarrow0$ 时有界，也尚未交换 $c$ 与 $d$ 的极限。

## 以真面能量校准

在连续切线的真面上，使用[斜切稿 (2)](section.md)、[薄片稿 (1)](thin.md)的记号，磁预测记 $u_{d_i}^{y_i}$。面内坐标为 $(t,y)$，两个磁点的 $t$ 坐标都是零。令 $A_0$ 为真面传递生成元，$C$ 为相对于原点的二次位置型，$Q_+,Q_-$ 是将磁波按 02 两光坐标稿推进到虚时间后所用的两份光荷。于是
$$
 \boxed{\begin{aligned}
   (aA_0-Q_+-Q_-)_{ij}&=2rP_X(L,w),\\
   (C-aA_0)_{ij}&=B_X(d_i,d_j;h),\\
   (C-Q_+-Q_-)_{ij}&=G_X(d_i,d_j;h).
 \end{aligned}}                                                     \tag{5}
$$
下标取半圆上任意两预测间的型。第一行由 (3) 的一次系数等于两倍的光荷之和，且 $(A_0)_{ij}=-rK'(L)/L$。第二行用 07 [重心 (1)](../../20261211-ising-c4-07-radial-comparison/shell/bridge.md)，因
$$
   (y_i+y_j)\frac{d_j y_i+d_i y_j}{r}-y_i y_j+d_i d_j
       =\frac{d_j(y_i^2+d_i^2)+d_i(y_j^2+d_j^2)}r=a .
$$
第三行相加即得。前两行各有不同的来源，不能把真面位置型直接当成两份光荷之和。
