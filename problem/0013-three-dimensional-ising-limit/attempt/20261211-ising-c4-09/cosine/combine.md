# 两枚延展正窗的首根由一条边控制

采用[任意实场差窗模比较](difference.md)、[首根凸性](../angle.md) 及零点传递。结论适用于任意有限零场铁磁图与任一实际磁切线。$X$ 是相应的磁读数，$Z(z)=E e^{X(z)}$，$M(v)=Z(\mathrm i v)$，$F(v)$ 是首根倒数。有限图的站窗或切线的光滑紧支窗均取非负非零。以下为候选推导。

## 一条边的精确常数

先按各自首根把 $x,y$ 定标成 $F(x)=F(y)=1$，定义
$$
        G=E[X(x) X(y)],\qquad \rho=\min(1,4G/\pi^2).
$$
对 $0<a,b<1$，
$$
  \boxed{\quad F(ax+by)\ge1\quad\Longrightarrow\quad
                 \cot(\pi a/2)\cot(\pi b/2)\le\rho .\quad}         \tag{1}
$$

等价地，令 $\tau_1,\tau_2$ 为两个公平自旋，$E\tau_1\tau_2=\rho$。对任意非负 $s,t$，$F(sx+ty)$ 至多为 $\tfrac\pi2(s\tau_1+t\tau_2)$ 的首根倒数。确实双站特征函数为 $\cos(\pi s/2)\cos(\pi t/2)-\rho\sin(\pi s/2)\sin(\pi t/2)$，取径向首根以前的任意一点用 (1)，再取极限；若某个权为零则直接相等。此上盖只看两枚单窗的首根和一个交叉二点，不要求支撑分离。每个 $0\le\rho\le1$ 都有取等例，即测试本身为双站的两枚单站窗，$\rho=1$ 时取同站。一般没有断言两窗的边缘联合律是 Ising 双站。

## 根在条带中占用的相位

固定 $0<b<1$，令 $a_j$ 为 $a\mapsto M(ax+by)$ 在 $(0,1)$ 的全部根，按重数计。则
$$
    \boxed{\quad
     \frac\pi2\sum_j
         \frac{\sin(\pi a_j)}{\cosh(\pi s)-\cos(\pi a_j)}
       \le \Im E_{s x+\mathrm i b y}X(x)
       \le \frac2\pi\tan(\pi b/2)\operatorname{Cov}_{s x}(X(x),X(y)).
     \quad}                                                         \tag{2}
$$
这里 $E_z$ 是以复指数倾斜再除以 $Z(z)$。

在 $0<\Im z<1$ 取
$$
               f(z)=\frac{Z(z x+\mathrm i b y)}{Z(z x-\mathrm i b y)} .
$$
由[差窗模比较](difference.md)，此函数全纯且模至多一，实轴上连续解析且模一。每个 $\mathrm i a_j$ 是相应阶数的零点。用 $w=\exp(\pi z)$ 到上半平面。逐个除去
$$
              \frac{w-\exp(\mathrm i\pi a_j)}
                   {w-\exp(-\mathrm i\pi a_j)}
$$
之后模仍至多一，由圆盘 Schwarz 引理转到上半平面即得。剩余因子在实 $z$ 轴的辐角导数非负，因为向条带内的对数模导数非正。原函数的实轴辐角导数为 $2\Im E_{s x+\mathrm i b y} X(x)$，每个被除因子的导数是 $\pi\sin(\pi a_j)/(\cosh(\pi s)-\cos(\pi a_j))$。得到 (2) 左边。

右边可用 [01 端的条带混合](../../20261211-c4-01-dilation-order/gauge/strip.md)；这里给另一短证。固定 $s$，函数 $v\mapsto\Im E_{s x+v y} X(x)$ 在 $0<\Im v<1$ 非负调和，在实轴为零。非负性由[正虚窗稿 (2)](../tube.md) 及极限，任一较窄闭条带上有界也由该式。对宽 $d\in(b,1)$ 的条带用 [Poisson 核比较 (2)](modulus.md) 的一变量论证，得虚高 $b$ 的函数值至多
$$
         \frac{2d}{\pi}\tan\left(\frac{\pi b}{2d}\right)
                \operatorname{Cov}_{s x}(X(x),X(y)).
$$
送 $d\uparrow1$ 即得右界。特别取 $s=0$，
$$
                \sum_j\cot(\pi a_j/2)\le
                          \frac{4G}{\pi^2}\tan(\pi b/2).             \tag{3}
$$

若 $F(ax+by)\ge1$，由 $F(by)=b<1$ 和连续性，至少一根 $a_j\le a$。用 (3) 及 $a+b\ge1$，后者来自首根凸性，推出 (1)。

## 条带边缘的法向和实正钉

在 $x$ 的首根简单时，取 $a_1(b)$ 为从 $1$ 出发的首根，有 $a_1(b)=1-b DF(x)[y]+o(b)$。若 $DF(x)[y]>0$，则 (2) 左边保留这枚根并除以 $b$ 令 $b\downarrow0$，得
$$
  \frac{\pi^2}4 DF(x)[y]\operatorname{sech}^2(\pi s/2)
       \le \operatorname{Cov}_{s x}(X(x),X(y)).                     \tag{4}
$$
导数为零时由 FKG 即得。这个边缘项也能从 [01 端的原子公式](../../20261211-c4-01-dilation-order/gauge/strip.md) 看出。特别地在一般未定标的窗上，
$$
              DF(x)[y]\le
                \frac{4 E[X(x)X(y)]}{\pi^2 F(x)} .
$$
因此 $4 E X(x)^2/\pi^2-F(x)^2$ 随非负窗逐点增大而非减。此单调性在不连通图也成立，因为首根倒数是各连通分量首根倒数的最大值，单向右导数取活动分量右导数的最大值，交叉二点非负。

再考虑有限图。记 $D=\{i:x_i>0\}$，$m_D(y)$ 为全部钉正 $D$ 后的 $X(y)$ 均值，$\phi_D(by)$ 为该钉正状态的特征函数在 $by$ 处的相位，沿 $[0,by]$ 连续提升。由[正虚窗稿 (1)](../tube.md)，在整段上无零。积分 (2) 于 $s\ge0$，每个因子的辐角增量为 $\pi(1-a_j)$，所以
$$
        \frac\pi2\sum_j(1-a_j)\le\phi_D(by)
                         \le \frac2\pi\tan(\pi b/2)\,m_D(y).       \tag{5}
$$
相位的极限由 $s\to+\infty$ 的归一实场分布收敛，且在整段上一致。实轴积分也给 $DF(x)[y]\le 2 m_D(y)/\pi$。该式中的 $x$ 取任意正倍数都不改变导数。

(5) 还给一枚集合的接线比较。将 $D$ 并为一个站 $o$，保留与外部的合并键及外部原键，把 $y$ 在其中的权加到 $o$，所得窗记 $\hat y$。记该图首根倒数为 $\hat F$。有
$$
            F(sx+ty)\le\hat F\big((\pi s/2)e_o+t\hat y\big)
                         \qquad(s,t\ge0).                          \tag{6}
$$
确实只须考察右边小于一的情形，此时 $s<1$，且 $t<1$ 由接线增加首根倒数。条件于 $o=+$ 后用 (5) 的相位，接线图首根前等价于沿径向总相位没有越过 $\pi/2$，特别 $\pi s/2+\phi_D(ty)<\pi/2$。若左边不小于一，(5) 首项即给矛盾。这里不能再照搬原来 $F(y)=1$ 的定标把 $y$ 独立接线，因为首次接线已经改变了图。(1) 不存在这一问题。

上述量均在同一张图或同一条实际切线上取得。精确的两窗上盖还没有提供不同格距之间的双向接近。
