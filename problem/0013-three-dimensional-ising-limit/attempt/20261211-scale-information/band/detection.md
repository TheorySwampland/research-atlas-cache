# 薄球壳上的最佳平方亏损与磁矩判别

ising-04，Lacia。使用 [白化四点稿](four.md) 和 [耦合稿 (1)](relay.md) 的前提，先比较两条实际切线 $X,Y$。本页的下界只使用磁矩方面的上游，不依赖耦合稿的上界。

## 半径表

取 $\Omega=\{1\le |p|\le 2\}$，$I=[5/4,7/4]$，$0<\epsilon<1/8$。对 $\mathbf h\in I^N$ 写
$$
   E(\mathbf h,\epsilon)=\bigcup_{i=1}^N B(h_i,\epsilon),\qquad
   B(h,\epsilon)=\{p:\big||p|-h\big|<\epsilon\}.
$$
记 $\Pi(X,Y)$ 为保持两份完整边际的同时平移不变耦合。对 $E\subset\Omega$ 取
$$
 \begin{aligned}
      l(X,Y;E)&=\inf_{\pi\in\Pi(X,Y)}
                      \int_E (1-\Re r_\pi(p))\,dp_*,\\
      L_N(X,Y;\epsilon)&=\int_{I^N} l(X,Y;E(\mathbf h,\epsilon))\,d\mathbf h.
 \end{aligned}
$$
$dp_*=(2\pi)^{-3}dp$，$r$ 按二点谱的几何平均归一。允许各半径表单独选最佳耦合。因 $|r|\le1$，$l$ 对表中各坐标和带宽有统一 Lipschitz 界，故积分有定义。

[耦合稿 (1)](relay.md) 取 $g=m(E)$ 于 $E$，其余取 $m(\Omega)$，其中 $m(E)=\int_E dp_*$。因此对径向集有 $l(X,Y;E)\le C m(E)^2$，特别 $L_N\le C_N\epsilon^2$。下面给出相反方向。

**命题。** 若某个偶数 $4\le n\le N$ 满足 $H_X^{(n)}\ne H_Y^{(n)}$ 于正则区，则存在 $c_{X,Y,n,N}>0$，使
$$
        \boxed{\qquad
            L_N(X,Y;\epsilon)\ge c_{X,Y,n,N}\epsilon^n
                       \qquad(0<\epsilon<\epsilon_0).
               \qquad}                                            \tag{1}
$$
这里用的是积分亏损，除以球壳体积后相应幂为 $n-1$。

## 选择互相独立的半径

记 $\Delta=H_X^{(n)}-H_Y^{(n)}$。由 [动量正则区 (2)](../intertwine/momentum.md)，可取一枚总动量为零的正则构形，使各半径都在 $I$ 内部，动量不共线，且 $\Delta\ne0$。确实，有各半径在 $I$ 内部的不共线开集，例如对向成对的构形附近相对于总和超平面开，再避开有限个真部分和为零的子空间。非恒零实解析函数在其中不能恒零。

在所取点附近，约化变量到 $n$ 个半径的映射满秩。若半径微分的某个线性组合消灭所有总和为零的变分，则系数分别乘各动量单位方向，所得向量必须全相同。不共线即迫使全零。故可在各槽取固定的非负光滑窗 $a_i(p)$，支撑在所取点的小邻域，且在更小邻域等于一。在支撑相交的总和超平面上 $\Delta$ 定号且模有正下界。半径表可在某个固定的内直积盒 $J\subset I^n$ 中自由选取。令
$$
       \varphi_i(p)=a_i(p)\mathbf1_{B(h_i,\epsilon)}(p),\qquad
       x_i=\mathcal X(\varphi_i),\quad y_i=\mathcal Y(\varphi_i)
$$
采用 [耦合稿 (3) 前](relay.md) 的白化读数，复化取多线性矩。对所有 $\mathbf h\in J$ 和充分小 $\epsilon$，
$$
       \left| E\prod_{i=1}^n x_i-E\prod_{i=1}^n y_i\right|
                 \ge c\epsilon^n .                                 \tag{2}
$$
这是在局部坐标中把各半径分别限制到长度 $2\epsilon$ 的区间，其余坐标保留一个固定盒。雅可比有正下界。指示函数可由二次逼近用于该密度积分，见 [动量稿 (9)](../intertwine/momentum.md)。由实际方差下有号次高斯，所有 $x_i,y_i$ 的任一固定阶范数至多 $C\sqrt\epsilon$。

## 只保留一枚差的项

记 $P_i=\prod_{j\ne i}x_j$，$\Pi_{B}$ 是同时平移表示在对称频集 $B$ 上的谱投影。在 $X$ 边际自身的二次空间内，
$$
  \int_J \|\Pi_{B(h_i,\epsilon)}P_i\|_2^2 d\mathbf h
                                              \le C\epsilon^n.      \tag{3}
$$
固定其它 $n-1$ 个半径，$P_i$ 不依赖 $h_i$。因此每枚频率在 $h_i$ 积分中至多出现 $2\epsilon$ 的长度。再用 $\|P_i\|_2^2\le C\epsilon^{n-1}$ 即得。投影的测度只由 $P_i$ 的平移内积决定，保持 $X$ 边际的任一平稳耦合给出的值相同，哪怕耦合也依赖 $\mathbf h$。这里的平移谱也可直接按每份自相关的 Fourier 正测度理解，混合项用两向量谱测度矩阵的 Cauchy 不等式。$P_i$ 关于其它半径在二次范数中连续，故对移动频集的投影范数可测。

因此 $J$ 中有至少一半体积的表使所有 $n$ 项投影范数均至多 $C'\epsilon^{n/2}$。这部分表允许随 $\epsilon$ 改变。对其中任一表和任意平稳耦合，写
$$
      L=\int_{E(\mathbf h,\epsilon)}(1-\Re r)dp_*,
                     \qquad z_i=x_i-y_i .
$$
则 $\|z_i\|_2\le C\sqrt L$，且其平移谱支在 $B(h_i,\epsilon)$。故
$$
          |E z_i P_i|\le C \sqrt L\,\epsilon^{n/2}.                \tag{4}
$$
球壳对取负不变，故乘积配对无需另改频集。

把 $y_i=x_i-z_i$ 展开，含两枚或更多差的项，选其中两枚用
$$
        \|z_i\|_{12/5}\le \|z_i\|_2^{3/4}\|z_i\|_6^{1/4}
                                     \le C L^{3/8}\epsilon^{1/8}.
$$
其余 $n-2$ 枚用 $6(n-2)$ 次范数。因而 (2)、(4) 给
$$
       c\epsilon^n\le C\left(\sqrt L\,\epsilon^{n/2}
                            + L^{3/4}\epsilon^{n/2-3/4}\right).       \tag{5}
$$
若 $L\le\epsilon^n$，右边第二项为 $O(\epsilon^{(5n-3)/4})=o(\epsilon^n)$，故总有 $L\ge c'\epsilon^n$。对上述至少半数的表统一成立，取下确界和积分证明 (1) 于 $N=n$。额外半径只会增大频集，故 $N\ge n$ 同样成立。

## 只看预先给定的一个半径

另有不要求半径表的非定量版本。固定任一 $h\in I$。若两条实际切线不同，则有有限正整数 $M=M(X,Y,h)$ 及 $c>0$ 使
$$
       \boxed{\qquad l(X,Y;B(h,\epsilon))\ge c\epsilon^M
                               \qquad(0<\epsilon<\epsilon_0).\qquad} \tag{6}
$$
确实，若全部固定偶数阶的白化密度都相同，则 [四点稿](four.md) 及矩确定性给同律。因此有一个不等阶数 $n\ge4$。可在 $\mathcal O_n$ 中取全部半径等于 $h$ 的构形。先从一对相反动量开始，把一枚 $v$ 换成三枚等长动量，沿 $v$ 方向的投影都是 $v/3$，横分量成等边三角形的三条有向边。绕 $v$ 轴共同旋转时，任意非空真子组的横分量均非零，故只需避开有限个角度就不与旧点的子组抵消。不断重复得到所需构形。

以这枚构形为中心，$\Delta$ 的首个非零 Taylor 齐次项有某个有限次数 $j$。取固定的一组小扰动，和为零、每枚长度小于 $1/4$，使该齐次项不为零。在各动量加 $\epsilon$ 倍相应扰动，以所得位置为中心取半径 $c_0\epsilon$ 的小球。$c_0$ 固定充分小时，所选球组在总和超平面内使 $\Delta$ 定号、模至少为 $c_1\epsilon^j$，且各球均在本球壳内。用各球指标作窗，(2) 的下界变为 $c_2\epsilon^{3(n-1)+j}$。逐槽替换用 Cauchy 直接上盖于 $C\sqrt L\,\epsilon^{3(n-1)/2}$，其中 $L$ 是整个球壳的积分亏损。得到 (6)，可取 $M=3(n-1)+2j$。本式没有声称 $M$ 可对不同切线统一。

以上下界用 $1-\Re r$，不允许逐频任意改动相位。[可变频集 (2)](../intertwine/coherence.md) 的定性结果另允许相位。当前 $O(\epsilon^2)$ 的一般上界与以上判别下界仍有差距。
