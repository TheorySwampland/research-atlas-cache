# 用虚磁化的切平面检验任意排名

本端 `ising-c4-01`，Lacia。固定同一张有限零场铁磁图，正键支撑连通，耦合有限。下文给[排名法向稿 (1)](../rank/normal.md) 的等价式和一个复场充分条件。等价式本身未证明一般图上的全排名结论。

## 相位与磁化

沿用原稿的特征函数 $M$、首根倒数 $F$ 和正法向 $n$。记
$$
 D=\{v\ge0:F(v)<1\},\qquad
 q_i(w)=-\frac{\partial_i M(w)}{M(w)},\qquad
 C_i(w)=Dq_i(w).
$$
$q_i$ 是虚场磁化的虚部，仅在 $M(w)\ne0$ 时使用。用
$$
           M(w)-i\partial_iM(w)=A_i(w)\exp(i\theta_i(w)),
           \qquad A_i(w)>0,\quad \theta_i(0)=0
$$
定义连续提升。左侧等于给定 $\sigma_i=+1$ 的条件特征函数，不消失用[两端式](../angle/tube.md#关于正图的基本事实)。条件配分给
$$
 \begin{aligned}
             \theta_i(w)&=w_i+U_i(w_{\hat i}),\\
          D\theta_i(w)&=(1,D U_i(w_{\hat i})),\\
         q_i(w)&=\tan\theta_i(w),\qquad
           C_i(w)=(1+q_i(w)^2)D\theta_i(w).
 \end{aligned}                                                     \tag{1}
$$
第二行把 $i$ 站列在首位。$D\theta_i$ 各项严格正。事实上将第 $i$ 角调到任一实根后该梯度不变，且正是将法向第 $i$ 项归一为一。故对 $v\ge0$，$v\in D$ 等价于 $\theta_i(v)<\pi/2$，首根等价于 $\theta_i(v)=\pi/2$。

## 等价式

以下三项等价。

* 每个非负实根 $w$ 与每个 $v\ge0,F(v)=1$ 满足 $n(w)\cdot v\le n(w)\cdot w$。
* 对每个 $i$、$v\in D$、$w\ge0$，以 $T_i(w)$ 表 $\theta_i(w)$ 模 $\pi$ 在 $(-\pi/2,\pi/2]$ 中的代表，则
$$
           T_i(w)+D\theta_i(w)[v-w]\le \theta_i(v).               \tag{2}
$$
* 对每个 $i$、$v\in D$、$w\ge0$ 且 $M(w)\ne0,q_i(w)\ge0$，有
$$
        \boxed{\quad q_i(w)+ C_i(w)[v-w]\le q_i(v).\quad}           \tag{3}
$$

第一项推 (2)。将 $w_i$ 增大 $\pi/2-T_i(w)$，将 $v_i$ 增大 $\pi/2-\theta_i(v)$，便分别得到一枚根和一枚首根。两处变化均非负，前者的正法向由 (1) 给出。直接代入首项即得 (2)。

由 (2)，若 $q_i(w)\ge0$ 且有定义，则 $T_i(w)\in[0,\pi/2)$。在该角对正切函数用凸性，配合 (1) 得到 (3)。最后设 $M(w)=0,w\ge0$，在 (3) 中以 $s w$ 代 $w$ 并令 $s\uparrow1$。因为 $\theta_i$ 沿射线严格增加，根的左侧 $q_i(s w)\to+\infty$。除以 $1+q_i(s w)^2$ 后得到 $D\theta_i(w)[v-w]\le0$。令 $v$ 从内侧趋首根，便是第一项。

在 $w\in D$ 时，(3) 是已知的[首根凸性推论](../../20261211-ising-c4-09/angle.md#四个等价条件)。若 $v=0$，则 (3) 对所有非负 $w$ 自动成立。由[两源核式 (2)](../covariance/row.md#证明)，令两端为 $iw,0$ 并用 Cauchy，得到
$$
        |q_i(w)|\le \sum_j |w_j|\sqrt{G_{ij}C_{ij}(w)}
                      \le C_i(w)[|w|].                            \tag{4}
$$
第二步用[全虚部 Rayleigh 下界](../../20261211-ising-c4-09/coefficient/minimum.md#全虚部的-rayleigh-下界)。任意有号 $w$ 同样适用 (4)。

## 有号加强

三项同时按下述方式改写，仍等价。第一项把 $w$ 放到任意实根，右边换为 $n(w)\cdot|w|$。其余两项换为
$$
 \begin{aligned}
    \operatorname{dist}(\theta_i(w),\pi\mathbb Z)
               + D\theta_i(w)[v-|w|]&\le \theta_i(v),\\
                      |q_i(w)|+C_i(w)[v-|w|]&\le q_i(v).          \tag{5}
 \end{aligned}
$$
$w$ 可任意有号，第二行只排除 $M(w)=0$。为证明第一行，取 $w_i=0$ 时，沿正负两向中较近者将 $i$ 站改到根，仅需改变 $\pi/2-\operatorname{dist}(U_i(w_{\hat i}),\pi\mathbb Z)$。再用圆上距离的三角不等式加回原来的 $w_i$。其余步骤如上，逆向在任意实根附近沿 $-\mathbf1$ 逼近即可。右端 $|w|$ 还可换成每个坐标到 $\pi\mathbb Z$ 的距离，因增减 $\pi$ 不改变磁化和导数。

## 复场充分条件

设 $Z(z)=E e^{z\cdot\sigma}$。以下命题若对这张图成立，则有号加强成立。
$$
 \boxed{\quad
    v\in D,\quad r>0,\quad h\ge r(|w|-v)
                     \quad\Longrightarrow\quad Z(h+i w)\ne0 .
        \quad}                                                     \tag{6}
$$
只需任意趋零的一列 $r$。若只对 $w\ge0$ 成立，则可得无符号版本。它把[实部任意的无零管](../angle/tube.md)与实部全正的 Lee–Yang 区域联系起来，但没有由这两项直接推出。

证明用反设。若 $M(w)=0$ 且 $n(w)\cdot |w|<n(w)\cdot v$，可把首根 $v$ 略缩使 $v\in D$，并略加各坐标使 $v$ 处处正，仍保留严格不等式。选定 $w_j\ne0$。取 $d=|w|-v+\eta\mathbf1$，使 $n(w)\cdot d=0$ 且 $\eta>0$。由隐函数定理有复数 $a(r)=O(r^2)$ 使
$$
                Z(iw+r d+a(r)e_j)=0.
$$
确实 $\partial_{z_j} Z(iw)\ne0$，一次项由切向条件为零。实部 $r d+\Re a(r)e_j$ 逐项严格大于 $r(|w+\Im a(r)e_j|-v)$。这与 (6) 矛盾。若 $w$ 原非负，则扰动后的虚部仍非负。

## 树上的复场条件

树上 (6) 对所有 $r>0$ 成立。先证单边。设 $0<\tau=\tanh J<1$，$f(z)=\tfrac12\log(\cosh(z+J)/\cosh(z-J))$ 局部取分支，$T(s)=\arctan(\tau\tan s)$，$0\le b<\pi/2$。若 $x\ge r(|y|-b)$，则
$$
          \operatorname{dist}(\Im f(x+i y),\pi\mathbb Z)
                 -\Re f(x+i y)/r\le T(b).                          \tag{7}
$$
当 $\cosh(z-J)=0$ 时以下将输出视为硬钉正。

由复共轭和 $i\pi$ 周期，令 $0\le y\le\pi/2$，原约束仍成立。在 $0<y<\pi/2$，输出相位取 $(0,\pi/2)$，因为
$$
 \cosh(z+J)\overline{\cosh(z-J)}
   =\tfrac12\big(\cosh(2x)+\cosh(2J)\cos(2y)
                           + i\sinh(2J)\sin(2y)\big).              \tag{8}
$$
在 $x\ge r(y-b)$、$0\le y\le\pi/2$ 上对调和量 $L=\Im f-\Re f/r$ 用最大原理。仅需检查边界。

* 斜边 $x=r(y-b)$ 上，由
    $$
       f'(z)=\frac{\sinh(2J)}{\cosh(2z)+\cosh(2J)},\qquad
       \frac{dL}{dy}=(r+1/r)\Im f'(z)
    $$
    可知导数与 $-x$ 同号，因此 $L$ 至多为 $y=b$ 时的值 $T(b)$。
* 在 $y=0$ 上 $L=-f(x)/r$ 随 $x$ 递减，故用斜边的端点即可。在 $x\to+\infty$ 时 $L\to-J/r$ 一致成立。
* 在 $y=\pi/2$ 上 $x\ge r(\pi/2-b)>0$。若 $x<J$，输出相位 $\pi/2$，$\Re f$ 随 $x$ 递增，故仍以斜边为上界。若 $x>J$，输出相位为零，实部正。$x=J$ 附近 $L\to-\infty$，用去掉小半圆的区域取极限即可。

归纳时，在 $v$ 上按[树图相位公式](../rank/normal.md#树图) 计算各站收到下方消息后的参考角 $b$，全部严格小于 $\pi/2$，因为根严格在首根前，且 $T(\pi/2)=\pi/2$。在实际复场上，选择每条向上消息的虚角在 $[-\pi/2,\pi/2]$ 内。(7) 给该消息的实部至少为 $r$ 乘以其虚角绝对值减参考输出角。加上本站场并逐项相加，用三角不等式得到本站总场仍满足 (7) 的输入条件。根站总场不可能是 $\cosh$ 的零点，因为实部为零时虚角绝对值至多为其参考角。

唯一须单独解释的是某条向上消息的分母消失。该处给定父自旋为负的贡献为零，为正的贡献非零，故父站被钉正。分子消失对应 $x=-J$ 且 $y=\pi/2$ 模 $\pi$，为约束所排除。所有这样的钉正相容，已钉正站向上贡献正实场 $J$，也服从消息界。由此 (6) 在树图上得证。联合支撑在不超过三站时用[三叶星](../walk/normal.md#任意图中的三个观测站)，实部、虚部、参考窗须同时只读这三站。

(7) 在一般图的条件消息上尚未取得。这里没有用复数试算代替证明，也未把同图读数控制转成两条切线的比较。
