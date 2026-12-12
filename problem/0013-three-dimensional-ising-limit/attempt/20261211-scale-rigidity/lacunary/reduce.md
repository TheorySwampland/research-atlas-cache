# 一次自由变分取等和单磁空间的约化

采用[正长度密度 (1)–(4)](density.md)、[局部调和与径向质量型 (1)–(5)](ims.md)及其候选输入。$Wg=g(\Lambda)C$，$d\nu=w(S)dS$，$w,w^{-1}$ 均局部可积到零端。$\mathcal D_w$ 是前稿的完整径向一阶图。$I$ 为单磁等距嵌入，其像约化质量 $M$。本页不输入 $w$ 连续、可微或齐次。

## 条件和结论

若在任一 $t>0$ 有
$$
      \boxed{\qquad D_w(t)=\kappa^2t^2/n_X(t) ,\qquad}             \tag{1}
$$
则
$$
 \boxed{\begin{aligned}
      &\operatorname{Ran}W=\operatorname{Ran}I,\qquad
       W\mathcal D_w=\operatorname{Ran}W\cap\operatorname{Dom}M,\\
      &\|M W g\|^2=\int |g'|^2w\,dS\quad(g\in\mathcal D_w),\\
      &D_w(u)=\kappa^2u^2/n_X(u)\quad(0<u<\infty).
 \end{aligned}}                                                     \tag{2}
$$
特别地，单磁空间约化 $\Lambda$ 的全部谱投影，真实长度表示中 $M^2$ 为一维型 $-w^{-1}(w\partial_S)'$，含自然零端条件。只需 $V_t\in W\mathcal D_w$ 即有 (1)，因为 $V_t=I[t^2/(m^2+t^2)]$ 是[磁端变分](ims.md#磁端的最小能量)的全空间极小元乘 $n_X(t)/\kappa$。没有先把 $V_t\in\operatorname{Ran}W$ 当成 $V_t\in W\mathcal D_w$。

## 先定义径向一阶配对

对 $h\in\operatorname{Dom}M$，令 $a=W^*h\in L^2(w\,dS)$。存在唯一的 $j_h\in L^2(w\,dS)$ 使得
$$
       \mathfrak m(Wg,h)=\int\overline{g'}\,j_h w\,dS,\qquad
                \|j_h\|_{L^2(w)}\le\|M h\| ,
                            \qquad g\in\mathcal D_w .                \tag{3}
$$
这里 $\mathfrak m(u,v)=\langle Mu,Mv\rangle$。确实右端对 $g'$ 的连续性由[径向质量型](ims.md#径向质量型)即得，所有支在正开轴内的光滑紧支函数都是某个 $g'$，从无穷端取原函数即可。因此测试导数稠密。

对紧长度支撑的 $h$，以及实光滑紧支且支在正半轴内部的 $\chi$，有
$$
               j_{\chi(\Lambda)h}=\chi\,j_h+\chi' a .              \tag{4}
$$
为证，取 $g$ 光滑紧支、近零常数，令 $g_1'=\chi g'$ 且 $g_1$ 在大端消失。写 $R=\Lambda^2$。在[径向交换子 (3)](ims.md)中代入这些长度乘子，得
$$
           \chi(\Lambda)[M^2,g(\Lambda)]
                =[M^2,g_1(\Lambda)]+(\chi' g')(\Lambda) .
$$
最后一项的系数为一，因为将 $4R$ 乘两份对长度平方的导数即为两份长度导数之积。用覆盖所有支撑的[局部调和 (1)](ims.md)向量 $v$ 及 $h$ 配对，$M^2v$ 项为零，得到
$$
       \mathfrak m(Wg,\chi(\Lambda)h)
              =\mathfrak m(Wg_1,h)+\langle W(\chi' g'),h\rangle .
$$
由 (3) 得 (4)。这一步没有把任意 $h$ 的长度投影视作径向图中的元素。

## 用一个正通量作除数

取 (1) 的参数及[变分稿 (4)](density.md)的极小元 $g_t$，有 $Wg_t=\kappa V_t/n_X(t)$。对于上述 $h,\chi$，因磁端 $I1$ 消去长度支撑离零的测试，取 $\chi(\Lambda)h$ 代入 $Wg_t$ 的质量方程得
$$
           \int\big[g_t'(\chi j_h+\chi'a)
                                  +t^2g_t\chi a\big]w\,dS=0.
$$
令 $z_t=-w g_t'$，则在正开轴有
$$
                       (z_t a)'=z_t j_h-t^2 w g_t a                \tag{5}
$$
作为分布。$a,j_h$ 在普通长度测度下局部一次可积，由 $w^{-1}$ 局部可积。右侧同样局部一次可积，因为 $z_t,g_t$ 局部有界且 $w a$ 局部一次可积。故 $z_t a$ 局部绝对连续。$z_t$ 在每个正紧段严格离零且绝对连续，$z_t'=-t^2 w g_t$，于是 (5) 给
$$
                 a'=j_h,\qquad W^*h\in\mathcal D_w .               \tag{6}
$$
到零端用 $j_h$ 的普通一次可积性。一般 $h\in\operatorname{Dom}M$ 可用有限长度支撑的向量按质量图逼近，按[单半径稿 (5)](bessel.md#长度变量的局部方程)末段的有限传播证明，先用窄 Fourier 支撑质量窗再截其输入。由 (3) 及图完备性，(6) 仍成立。

令 $\Pi=WW^*$。所以 $\Pi$ 保持质量型域，且对任意 $g\in\mathcal D_w$ 有
$\mathfrak m(Wg,h-\Pi h)=0$，由 (3)、(6) 和径向型公式。由预解变分可知 $\Pi$ 与 $M^2$ 的预解式对易，因而与 $M$ 的谱投影对易。$W\mathcal D_w$ 是该部分的整个型域。又因 $V_t$ 在该部分中，$V_u$ 也在其中，由
$$
               V_u=\frac{u^2}{t^2}\frac{t^2+M^2}{u^2+M^2}V_t .
$$
由 Stieltjes 唯一性，$V_u$ 的张成在 $\operatorname{Ran}I$ 稠密，故 $\operatorname{Ran}I\subset\operatorname{Ran}W$。再用[磁端值 (4)](ims.md)得 (2) 末行。

## 零端的谱唯一性

$\mathcal E=\operatorname{Ran}W\ominus\operatorname{Ran}I$ 约化 $M$。固定 $N<\infty$，取 $h\in\mathcal E$ 支在 $M\le N$，记 $a_j=W^* M^{2j}h$。按 (6) 及零端公式，
$$
  a_j\in\mathcal D_w,\qquad
  \kappa a_j(0)=\langle I1,M^{2j}h\rangle=0,\qquad
   \|a_j\|_{\mathcal D_w}\le(1+N)N^{2j}\|h\| .
$$
由质量型约化，$-(w a_j')'=w a_{j+1}$，且 $(w a_j')(0)=0$，后者由以在零附近为一的光滑测试作分部得出。两个原函数给
$$
       a_j(S)=-\int_0^S\frac{dx}{w(x)}
                                \int_0^x w(y)a_{j+1}(y)\,dy .
$$
在 $[0,L]$ 上，$a_j$ 上确界由共同图的点值估计控制。迭代 $k$ 次，仅保留外积分变量的次序，得
$$
   |a_0(S)|\le C_L(1+N)\|h\|\frac1{k!}
             \left[N^2\int_0^L w(x)^{-1}dx\int_0^L w(y)dy\right]^k .
$$
令 $k\to\infty$，有 $a_0=0$，故 $h=0$。穷尽有限谱段给 $\mathcal E=0$，证 (2)。

此结论给可变密度的约化。若另知 $w$ 正比于 $S^{2\delta-1}$，$0<\delta<1/4$，则按[单半径稿](bessel.md)的 (3) 及截断分部，$f_t$ 就是自由极小元，取等给单切线的全律尺度固定。后续[整锥证明](saturation.md)在其余所列输入下从 (1) 恢复纯幂，尚未证明一般实际切线满足 (1)。
