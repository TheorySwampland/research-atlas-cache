# 两窗合并的硬接线最优上盖

采用[四角实压稿 (1)–(5)](area.md)与[双条带稿](strip.md)。有限图输入还包括[任意实背景的模比较](difference.md)。向实际切线使用时，沿用四角实压稿所列候选前提。下文为新增推导，待独立审读。

## 陈述

归一非负非零窗 $x,y$，使 $F(x)=F(y)=1$。写
$$
       Z(z,w)=E e^{z X(x)+w X(y)},\quad P(s,t)=\log Z(s,t),\quad
       \Omega=\iint_{\mathbb R^2}P_{st}(s,t)\,ds\,dt ,
       \qquad d=\tanh(\Omega/4).
$$
当 $\Omega=\infty$ 取 $d=1$。有限图两支撑不交时，$d$ 正是把两组支撑分别接为一站后的零场二点。实际切线上 $\Omega$ 按实参数积分定义，有限性例如由有充分间距时的相对密度界保证。

则对 $0<a,b<1$，

$$
        \boxed{\quad F(ax+by)\ge1\quad\Longrightarrow\quad
              \cot(\pi a/2)\cot(\pi b/2)\le d .\quad}              \tag{1}
$$

等价地，$F(sx+ty)$ 至多为 $\pi(s\tau_1+t\tau_2)/2$ 的首根倒数，其中 $\tau_1,\tau_2$ 是相关 $d$ 的公平自旋，$s,t\ge0$。在有限图上，只给定两窗的各自首根和两组支撑硬接线后的二点，这个上盖对每个 $d$ 都能取到。与[交叉二点上盖](combine.md)可以同时用，取 $d$ 和 $4E[X(x)X(y)]/\pi^2$ 的较小者。

记 $E(a,b)$ 为[四角实压稿](area.md)中定义的凸函数，$E_d(a,b)$ 为同一函数在上述双站模型中的值。核心比较是
$$
                   0\le E(a,b)\le E_d(a,b)
                          \qquad(0<a,b<1,\ 0<\Omega<\infty).       \tag{2}
$$
$\Omega=0$ 时由 $0\le E\le2ab\Omega$ 和[四角实压稿 (2)](area.md) 得 $F(ax+by)\le1$，同时略微增大两个系数即知严格小于一。$\Omega=\infty$ 时 (1) 由正窗首根凸性直接成立。以下设 $0<\Omega<\infty$。

## 正区每点上方有复零点

设 $E(a,b)>0$。在实平面上必能找到 $s,t$ 使
$$
                         Z(s+\mathrm i a,t+\mathrm i b)=0 .        \tag{3}
$$
为说明零点不从无穷处逃走，先写 $c=P_{st}\ge0$。由[双条带正混合 (1)](strip.md)，取例如两宽都为 $1/4$，有
$$
           |\partial_s c|+|\partial_t c|\le C c.
$$
确实每个 $\operatorname{sech}^2$ 核的对数导数一致有界。故
$$
   P_{ss}(s,t)\le P_{ss}(s,0)+ C\int_\mathbb R c(s,v)\,dv.
$$
右边沿 $s\to+\infty,-\infty$ 各有趋零子列。第二项可积，第一项在 $[-R,R]$ 的积分为 $o(R)$，见 [四角实压稿 (5) 的证明](area.md)。交换变量得 $P_{tt}(s,t)$ 关于 $s$ 的统一小值序列。

于是可取很大的 $S_+,S_-,T>0$，使 $s=S_+$ 和 $s=-S_-$ 两线上 $X(x)$ 在所有实背景 $sx+ty$ 下方差足够小，在 $t=T$ 线上 $X(y)$ 方差足够小。两侧线上对任意 $0\le u\le a$ 有
$$
  \frac{|Z(s+\mathrm i u,t+\mathrm i b)|}{Z(s,t)}
           \ge M(by)-u\sqrt{P_{ss}(s,t)}>0 .
$$
这是将虚相位的 $X(x)$ 换成实背景下均值，误差由 Lipschitz 和 Cauchy 控制，再用 [正虚窗模下盖](../tube.md)。同理在 $t=T$ 用 $\min_{0\le u\le a}M(ux)>0$。底边 $u=0$ 永远无零。

因 $F(ax+by)>1$，$Z(z,\mathrm i b)$ 在 $0<\Im z<a$ 内有一枚纯虚根。将第二参数从 $\mathrm i b$ 变至 $T+\mathrm i b$。若 (3) 不成立，则第一参数矩形 $[-S_-,S_+]+\mathrm i[0,a]$ 的整个边界一直无零，零点数不会改变。终点整个闭矩形无零，矛盾。

## 零点投影给出的二阶下界

以下在 $E>0$ 的开区内证明，对每个常实对称正定二阶矩阵 $B$，
$$
      \boxed{\qquad \operatorname{tr}(B D^2 E)
                \ge 8\pi\sqrt{\det B} \qquad\text{按分布}.\qquad}  \tag{4}
$$
$D^2$ 对 $(a,b)$ 求导。若存在经典 Hessian，这相当于半正定且行列式至少 $16\pi^2$。

先对任意实数 $p,q$ 表示方向二阶导数。以 $P_+=\log|Z(s+\mathrm i a,t+\mathrm i b)|$，定义非负分布
$$
  \nu_{p,q}=\left[(p\partial_a+q\partial_b)^2+
                           (p\partial_s+q\partial_t)^2\right]P_+ .
$$
它就是沿复直线的对数模 Laplace 算子。由 [四角实压稿联合凸性段](area.md) 的同一截断，将其中丢去的 $\nu_{p,q}$ 保留，有
$$
     (p\partial_a+q\partial_b)^2 E
               =\int_{\mathbb R^2}\nu_{p,q}\,ds\,dt .             \tag{5}
$$
右边意指将非负测度投到 $(a,b)$，先乘 $\chi_R(s)\chi_R(t)$ 再单调取极限。$P_-$ 没有零点，$4pq\Omega$ 与 $2ab\Omega$ 的方向二阶导正好消去，截断误差仍趋于零。

在普通零点邻域，记 $z=s+\mathrm i a,w=t+\mathrm i b$，写作
$$
              Z(z,w)=(z-f(w))^m A(z,w),\qquad A\ne0 .
$$
$f$ 全纯，重数 $m\ge1$。有
$$
   \nu_{p,q}=2\pi m |p-q f'(w)|^2
         \delta(s-\Re f(w))\delta(a-\Im f(w)) .
$$
这是 $\Delta\log|z|=2\pi\delta_0$ 的换元。也可先改用 $\tfrac12\log(|z-f(w)|^2+\epsilon)$，其方向 Laplace 为 $2\epsilon |p-q f'(w)|^2/(|z-f(w)|^2+\epsilon)^2$，再以 $s,a$ 作积分变量。若 $\Im f'(w)\ne0$，由 $t\mapsto\Im f(t+\mathrm i b)$ 的 Jacobian，(5) 中这张局部反图在 $(a,b)$ 的密度所给 Hessian 矩阵是
$$
      C_f=\frac{2\pi m}{|\Im f'|}
          \begin{pmatrix}1&-\Re f'\\-\Re f'&|f'|^2\end{pmatrix},
                          \qquad \det C_f=(2\pi m)^2 .             \tag{6}
$$

这里只需说明几乎所有 $(a,b)$ 有至少两张这样的局部反图。对每个零点，固定 $w$ 后 $Z(\cdot,w)$ 不恒零，因为实 $z$ 下只有一枚正虚窗且 $b<1$。按零点对 $z$ 的消失阶 $m$ 分层。局部用隐函数定理将 $\partial_z^{m-1} Z=0$ 写成 $z=f(w)$；对每个阶数取可数张这样的图覆盖该层。更低阶 $z$ 导数代入后若不全恒零，该层在这张图上的 $w$ 只能取离散集；否则由 Taylor 展开有上述局部分解。每张图中 $\Im f'=0$ 的部分投到 $(a,b)$ 为零测集。确实固定 $b$ 后，$t\mapsto\Im f(t+\mathrm i b)$ 为实解析函数，导数零点的像至多可数；用紧子图穷尽后 Fubini 即可。故普通且投影正则的情形覆盖正区几乎每一点。

由实系数和整体翻号，零点在 $(z,w)\mapsto(-\bar z,-\bar w)$ 下成对。固定点 $s=t=0$ 在上述普通情形下不可能投影正则，因为该局部唯一零点图满足 $f(-\bar w)=-\overline{f(w)}$，故 $f'(\mathrm i b)$ 实。于是由 (3)，几乎每点至少有两张互不相交的正则局部反图。对每张，$\operatorname{tr}(B C_f)\ge 2\sqrt{\det B\det C_f}\ge4\pi\sqrt{\det B}$。在两张反图均存在的邻域使用 (5) 及正性相加，$B$ 可按正系数秩一矩阵分解。其余投影只增加非负测度；取可数邻域覆盖至零测集即得 (4)。

## 双站解

在 $0<d<1$ 的双站模型中，
$$
        Z_d(z,w)=\cosh(\pi z/2)\cosh(\pi w/2)
                        +d\sinh(\pi z/2)\sinh(\pi w/2).
$$
取 $U=e^{\pi z},V=e^{\pi w},\delta=(1-d)/(1+d)\in(0,1)$。零点方程化为
$$
 U=-\frac{1+\delta V}{\delta+V},\qquad
 \cot(\pi a)=-\frac{2\delta\cosh(\pi t)+(1+\delta^2)\cos(\pi b)}
                         {(1-\delta^2)\sin(\pi b)} .               \tag{7}
$$
第一式右端在上半平面；第二式的右端随 $|t|$ 严格下降。记对应唯一 $a\in(0,1)$ 为 $A(t,b)$。它在 $t=0$ 最小，记 $A_0(b)=A(0,b)$。该点对应 $s=0$，即 $\cot(\pi A_0/2)\cot(\pi b/2)=d$。当 $a>A_0(b)$ 时恰有两张正则反图，零点简单。由 [面积式 (1)](area.md)，
$$
              E_d(a,b)=2\pi\int_{\mathbb R}(a-A(t,b))_+\,dt .
$$
故 $E_d$ 在开方形为 $C^1$，在零区梯度为零，在正区光滑。具体地，紧子方形上积分范围有界，水平集仅有至多两点，可在积分号下对两参数各求一次导数；在正区两个积分端点随参数光滑变化。两张图中 $f'$ 互为共轭，因此 (6) 的两份矩阵相同。由 (5) 这两份就是全部贡献，故
$$
                  \det D^2 E_d=16\pi^2\quad(E_d>0).                \tag{8}
$$

轴上 $E_d$ 的连续边值为零，$a=1$ 或 $b=1$ 的边值为 $2ab\Omega$。为证后一项，固定 $0<b<1$。由单调收敛，
$$
         E_d(1-,b)=2\pi\int_{\mathbb R}(1-A(t,b))\,dt.
$$
在 $0<\Im w<1$ 写
$$
 f(w)=\frac1\pi\operatorname{Log}
      \left(-\frac{1+\delta e^{\pi w}}{\delta+e^{\pi w}}\right),
                  \qquad A(t,v)=\Im f(t+\mathrm i v).
$$
对数对上半平面取辐角在 $(0,\pi)$ 的支。函数局部延至实边，$A(t,0+)=1$。由 Cauchy–Riemann，
$\partial_v(1-A)=-\partial_t\Re f$。先在 $[-R,R]\times[0,b]$ 积分，
$$
 \int_{-R}^R (1-A(t,b))\,dt
      =\int_0^b[\Re f(-R+\mathrm i v)-\Re f(R+\mathrm i v)]\,dv .
$$
两端实部在 $0\le v\le b$ 上分别一致趋于 $-\log\delta/\pi$ 与 $\log\delta/\pi$，故 $E_d(1-,b)=-4b\log\delta=2b\Omega$。另一边对称。由坐标单调性、连续边值及 $0\le E_d\le2ab\Omega$，得到闭方形上的连续性，包括角点。

此处已按本端独立核查意见改正。旧版直接以 $e^{\pi(|s|+|t|)/2}$ 统一下盖分母时遗漏了钉死一站的极限。$a=1$、$t\to+\infty$ 时，第一站条件配分在 $s=\log\delta/\pi$ 消失。以上积分不使用该下盖。

## 比较

反设有点上 $E>E_d$。取 $0<\epsilon<1$ 充分小，使
$$
                  W=E-(1-\epsilon)E_d
$$
在该点的值大于 $2\epsilon\Omega$。因 $E\le2ab\Omega$ 和 $E_d$ 的边界值，$W$ 在开方形内部有最大点 $z_0$，且 $E(z_0)>0$。若 $E_d(z_0)=0$，则 $E$ 有梯度为零的光滑一阶上支撑。由凸性 $z_0$ 是全局最小点，与 $E$ 在原点附近为零矛盾。

故 $E_d(z_0)>0$，取常矩阵 $B=(D^2 E_d(z_0))^{-1}$。由 (4)、(8)，在该点附近
$$
      \operatorname{tr}(B D^2 W)\ge
         2-(1-\epsilon)\operatorname{tr}(B D^2 E_d)>0
$$
按分布成立，最后可缩邻域使下界为正常数。这不容许内部最大值。具体以固定线性换元化为 Laplace，卷积光滑后减小正倍数的距离平方，取小球面平均并让卷积半径趋零，得中心值严格小于球面平均。矛盾证明 (2)。

若 $\cot(\pi a/2)\cot(\pi b/2)>d$，由 (7) 在小邻域上都有 $E_d=0$。比较给 $E=0$，再由[四角实压稿 (2)](area.md)及稍增两系数得 $F(ax+by)<1$。这就完成 (1)。结论不假设对实际切线的硬钉可交换格极限，只用实轴积分定义 $d$。
