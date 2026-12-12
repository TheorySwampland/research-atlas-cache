# 同场有号相位序的精确有限倍率

Lacia，ising-01。新候选。使用 09 端的[实部最小值与增键算子][minimum]及[单站参数][site]。这是[圆周速度稿 (3)–(6)](circle.md)的有限倍率加强。有限图部分直接证明，不用速度稿。最后才用[远端传递][charge]读三维切线。本稿不主张不同切线在最优比时已有相同的角域。

## 结论

对有限零场二体铁磁图、正磁化标的虚磁化，以及三维实际切线的远端磁荷，用[相位的等价式 (2)][phase]。令
$$
       \Psi(q)=\sup_{x>0}
          \frac{\pi/2+\arctan(qx)}{\pi/2+\arctan x}
                 \qquad(q\ge1).
$$
则**同一场**上，$u,v$ 分别任取非负，$z=u-v,\ w=qu-v/p$，在非根点有
$$
 \boxed{\begin{aligned}
      & k(z)\le k(w),\\
      & k(z)=k(w)\quad\Longrightarrow\quad
         J(w)\ge \max\{q J(z),J(z)/p\}
 \end{aligned}}                                                  \tag{1}
$$
的全图最佳参数范围为
$$
 \boxed{\qquad p,q\ge1,\qquad p\ge\Psi(q),\qquad q\ge\Psi(p).\qquad} \tag{2}
$$
允许 $p=\infty$、$\Psi(\infty)=2$，先取有限参数再用连续相位传递。无限参数只按[相位稿][phase]的约定书写。有限图按连通图及非零非负磁标理解，断开图可在非根端点以连通逼近。全图必要性由一枚自旋给出，不把单站的必要条件自动施加到固定的一条连续切线。

## 圆周的折线与曲线

先取 $q>1,\ p=\Psi(q)$。则 $1<p<\min(q,2)$。由[单站稿][site]及[负值稿 (2)](negative.md)，存在唯一
$$
 \pi/2<x<x_*<y<\pi,\qquad y=px,\qquad
     \frac{\sin(2x)}{2x}=\frac{\sin(2y)}{2y},\qquad
     q=\frac{\tan x}{\tan y}.
$$
其中 $x_*$ 是 $-\sin(2r)/(2r)$ 在正半轴的最大点。设 $b=\pi-y$，$T_a(s)=\arg(\cos s+i a\sin s)$ 从零连续提升。定义 $H(s+\pi)=H(s)+\pi$，在一周期上取
$$
     H(s)=\begin{cases}
         T_q(s),&0\le s\le b,\\
         \pi-(\pi-s)/p,& b\le s\le\pi .
       \end{cases}                                               \tag{3}
$$
两段在 $b$ 处相切，因 $T_q(b)=\pi-x$ 且 $T'_q(b)=\sin(2x)/\sin(2y)=1/p$。$T_q$ 在 $[0,\pi/2]$ 凹，故 $H(s)-s$ 在 $[0,\pi]$ 非负、凹且仅在两端为零。它的周期延拓次可加，角和不超过 $\pi$ 时直接用凹性，超过时用 $\pi-s$ 的反向区间。因此
$$
       H(s+t)\le H(s)+H(t),\qquad
       s\le H(s),\qquad 1/p\le H'\le q
$$
斜率在分段端点用单侧值。尤其 $H(u-v)\le qu-v/p$ 对 $u,v\ge0$ 成立。

另有
$$
            T_a(H(s))\ge H(T_a(s))\qquad(0<a\le1).                \tag{4}
$$
确实 $T_{e^{-t}}$ 是速度 $-\sin(2s)/2$ 的流。由常微分比较，只需 $H'(s)\sin(2s)\ge\sin(2H(s))$。在第一段直接相等。在第二段置 $r=\pi-s\le y$，条件为 $\sin(2r/p)\ge\sin(2r)/p$。$r\le\pi/2$ 由正弦商递减；$r/p\le\pi/2<r$ 由符号；余下 $\pi/2<r/p\le x$，而 $r\le y$，由上述两根之间正弦商的谷形及两端值相等得到。角在周期界时流不动。

## 有实场相位的比较

取有限正键连通图，非负实场 $h$ 至少一站严格正，$w$ 任意实角表。令 $\Phi(h,w)=\arg Z(h+iw)$ 从零角连续提升，$Z$ 用未归一配分。将 $H$ 逐站作用于输入。主式为
$$
           \boxed{\qquad
             \Phi(h,H(w))\ge H(\Phi(h,w)).
                  \qquad}                                      \tag{5}
$$
由多变量 Lee–Yang 非零性与[实部下界][minimum]，$\Phi$ 沿各角严格增加。角度每加一枚 $\pi$，相位也恰加 $\pi$，可直接对该站用两项指数式和正实部，或从全正实场连续变化至全钉正计算。故 (5) 的差关于每枚角以 $\pi$ 为周期。

对站数归纳，同站数再按正实场的站数归纳。钉正一站时，原相位为本站角加上删除此站后、各邻站加实场的余图相位。每个余分量有一枚正场，归纳及 $H$ 次可加给出 (5)。若正实场只在一站 $j$，其相位是 $T_{\tanh h_j}$ 作用于钉正相位，两种符号的条件配分互为共轭即证。故 (4) 给出 (5)，这也包括一站的初始情形。

下面固定正实场站集 $I$，$|I|\ge2$。允许 $I$ 内各对的键从原值增大，$I$ 中实场任取正数，角在整张环面上任选。写
$$
        \phi=\Phi(h,w),\quad \phi'=\Phi(h,H(w)),\quad
                     D=\phi'-H(\phi).
$$
撇表示第二份输入。由 $H(w)\ge w$ 已有 $\phi'\ge\phi$。反设某处有 $D<0$。则任一固定负闭下水平集都在紧参数范围内，远离 $I$ 中实场为零、实场或可变键无穷的边界。如下核对。

* 沿逼近边界的序列取参量极限，角表选有界代表。无限键合并端点，实场和角度各自相加。由次可加性，合并后的第二表仍至少为第一表逐点作用 $H$。实场无穷钉正相应的组。若有钉正或剩余实场非零，极限图各自由分量都受正场。去掉各键和实场的正指数因子后，配分沿从零角到所用角的紧路径一致收敛到非零极限，故连续提升传递。用小图、钉正或更小实场支撑的归纳结论即可。
* 若实场全趋零，记极限角为 $w_0$，$\delta=H(w_0)-w_0\ge0$。在合并后的极限图上可选 $0\le t\le1$ 使 $w_0+t\delta$ 合并后为非根。若 $\delta=0$，各角在 $\pi\mathbb Z$ 内。否则合并方向非负非零，零面严格正法向排除整段是根，见[实根稿][tube]。在原序列上取同一比例的中间角，记其相位为 $\psi$。因极限配分实且非零，$H(\psi)-\psi\to0$，不必给 $\psi$ 选固定的圈数。$\phi\le\psi\le\phi'$ 和 $H$ 递增给 $D\ge\psi-H(\psi)$，也排除负下水平集。

下文先考察未扰动的负最小点。它必有 $\phi\notin\pi\mathbb Z$，故 $H$ 在 $\phi$ 处可微。置
$$
    x_j+i y_j=\partial_{h_j}\log Z(h+iw),\qquad
    x'_j+i y'_j=\partial_{h_j}\log Z(h+iH(w)).
$$
实部均严格正。

## 恰两站正场的两种情形

首先排除 $\phi\bmod\pi\in(0,b]$ 时的违例，以下只在两站正场的情形。记两站为 $j,k$，置 $u=\tanh h_j,\ v=\tanh h_k$，固定 $c=uv$。配分除去双曲余弦等正常数后为
$$
                  X+iY=M+cP+i(u H_j+v H_k).
$$
右侧四系数为角表及图的实函数。故 $X,X'$ 各自固定，$Y,Y'$ 分别为 $u,v$ 的线性函数。若违例，则 $\phi,\phi'$ 都落在某个 $(n\pi,n\pi+\pi/2)$，因为 $\phi\le\phi'<H(\phi)\le n\pi+\pi-x$。所以 $X,X'$ 非零。在固定 $c$ 的整条弧上，两相位各写成 $n\pi+\arctan z,n\pi+\arctan z'$，其中 $z=Y/X,z'=Y'/X'$，同一个 $n$ 不会改变。

令 $z_c>0$ 满足 $H(\arctan z_c)=\pi/2$。则
$$
              B(z)=\tan H(\arctan z)\qquad(-\infty<z<z_c)
$$
凸且 $B(0)=0$。负段是 $\tan((\arctan z)/p)$，中段是 $qz$，其余为正角线性支的正切。在两段角线性支上，
$$
        B''(z)=\frac{2 B'(z)}{1+z^2}\big(B(z)/p-z\big)\ge0.
$$
负段 $B(z)\ge z$，正段 $B(z)\ge q z$ 由切线在 $T_q$ 之上，且 $q>p$。零点处斜率由 $1/p$ 跳至 $q$，另一拼接点相切。

弧两端 $(1,c),(c,1)$ 由钉正归纳满足 $z<z_c,\ z'\ge B(z)$。原点也满足。$(u,v)$ 是这三点的凸组合，前两个权为 $(u-cv)/(1-c^2),(v-cu)/(1-c^2)$，其和不超过一。$z,z'$ 关于 $u,v$ 线性，故原点只用于代数插值。由凸性得整弧都满足 (5)，矛盾。

余下的负最小点满足 $\phi\bmod\pi\in(b,\pi)$。记 $a=1/p\in(0,1)$。在这段 $H$ 正是斜率 $a$ 的直线。对 $j\in I$ 取实场的一阶与二阶条件，再对角 $w_j$ 取左侧一阶条件，有
$$
   y'_j=a y_j,\qquad
   2a y_j(x_j-x'_j)\ge0,\qquad
        x'_j H'_-(w_j)\le a x_j .
$$
第二式用 $\partial_{h_j}(x_j+i y_j)=1-(x_j+i y_j)^2$。因此 $x'_j\le x_j$。若 $y_j<0$，则 $x'_j=x_j$，二阶导数为零，三阶导数应为零。但
$$
           \partial_{h_j}^3 D=-2(a^3-a)y_j^3\ne0
$$
由同一双曲导数直接算出。若 $y_j=0$，则 $y'_j=0$，两相位沿 $h_j$ 各自为常数。确实在该处变化 $r\ge0$ 时配分所乘因子为 $\cosh r+(x_j+i y_j)\sinh r$，是正实数。送此站至钉正矛盾。因此两站的 $y_j,y_k$ 都严格正。

## 增键极值

取负值的一半作闭下水平集的阈值。在这个紧集上取 $\psi(h)=\exp(K\sum_{j\in I}h_j^2)$，$K$ 足够大，$\epsilon>0$ 充分小。$D-\epsilon\psi$ 的最小点避开人为阈值。若 $|I|=2$，未扰动的所有负最小点有 $y_j,y_k>0$，紧性保证小扰动后的最小点仍然如此。若 $|I|\ge3$，则有一枚 $y_j=0$ 或两枚同号。总可取欧氏单位向量 $V$ 仅支在 $I$ 内一站或两站，$V\cdot y=0$，两站时 $V_j V_k<0$。令
$$
        \mathscr P=-V_jV_k\partial_{J_{jk}}
                      +\tfrac12\partial_{V,h}^2 ,
$$
单站时去掉第一项。微分时固定 $V$。由自旋平方为一直接得
$$
       \mathscr P\log Z=\tfrac12-\tfrac12(V\cdot(x+i y))^2 .
$$
在所选点，$\partial_{V,h}\phi=0$ 且 $\mathscr P\phi=0$，所以 $\mathscr P H(\phi)=0$，即使在相切点也只需第一次可微。于是
$$
          (\mathscr P+(V\cdot x')\partial_{V,h})D=0.
$$
同一算子作用于 $\psi$ 后再除以 $\psi$，结果至少 $K-(V\cdot x')^2/2>0$。因此该算子作用于 $D-\epsilon\psi$ 为负，与最小点二阶条件、键可向上增加矛盾。这证明 (5)。

## 传到磁荷及精确范围

对 $w=u-v$ 用 (5) 及 $H(u-v)\le q u-v/p$。设原角及目标角均非根。取 $h=s e_o$，$s\downarrow0$，此时相位分别等于各自的整数乘 $\pi$ 加上 $\arctan(\tanh s\,J_o)$，$J_o$ 为以 $\sigma_o$ 为标的虚磁化。整数有序直接由输入逐点有序。若整数相同，(5) 按 $H$ 在零点两边的斜率给
$$
              J_o(qu-v/p)\ge\max(q J_o(u-v),J_o(u-v)/p).
$$
逐标正加权后两条各自保留。非根点上的 $k,J$ 可按[有号相位稿][lift]与[远端传递][charge]取热力学极限、格距极限及远端标。由此得 (1) 于 $p=\Psi(q)$。相位等价式再用连续性涵盖根点。

当 $\Psi(q)\le p\le q$，取 $1\le Q\le q$ 使 $p=q\Psi(Q)/Q$，只用连续性和端点值。先用 $(\Psi(Q),Q)$，再用两端都乘 $q/Q$ 的[同倍率放宽 (5)][phase]，即可取到 $(p,q)$。对同场翻号并交换输入得到其余 $p\ge q$。$p=q=1$ 时是同一输入；$p=\infty,q\ge2$ 由有限参数取极限。

反向测试一枚独立自旋。正向和负向的单独输入给 $p,q\ge1$。取 $1<p<2$，令 $u=0,\ v=p x$，$\pi/2<x<\pi/p$。两侧有号整数均为负一，(1) 迫 $q\le\tan x/\tan(px)$，即 $q\le R(p)$，等价于 $p\ge\Psi(q)$。$p=1$ 时取同一输入的负正切支即有 $q\le1$。交换角色给 $q\ge\Psi(p)$。这证明 (2)。

## 跨场使用

若 $(p,q)$ 原来在两场间满足完整连续相位序，则对任意 $(P,Q)$ 满足 (2)，$(pP,qQ)$ 也有该序，按[相位复合](extrapolate.md#作为比较参数)即得。特别当 $p,q$ 有限，可用 $Q\ge2$ 及 $P\to\infty$ 在比较中完全去掉第二场的负输入。反向不能因此说明跨场最小参数满足 (2)，同场常数也不能当作异场的最优比。

[minimum]: ../../20261211-ising-c4-09/coefficient/minimum.md
[site]: site.md
[phase]: phase.md
[tube]: ../angle/tube.md
[lift]: ../../20261211-scale-rigidity/zero/phase.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
