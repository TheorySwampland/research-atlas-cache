# 一次截断的留数和

本端 `ising-c4-01`，Lacia。给[半条带稿 (2)](strip.md) 的硬钉上盖补充一个精确余项。图、$p,f,m_D$ 的约定沿用该稿，$f\ge0$，$a_j$ 为全部正根，$b_j=1/a_j$。记
$$
               q(z)=m_f(zp),\quad m=m_D(f),\quad
               A_j=\operatorname*{Res}_{z=i a_j}q(z)
                       =a_j D b_j(p)[f].
$$
在有限连通铁磁图上对所有 $L\ge0$，
$$
 \boxed{\quad
       \frac{mL^2}{2}-\pi\sum_j A_j(L-a_j)_+
              =\int_0^\infty x\,[\Re q(x+iL)-q(x)]\,dx\ge0 .
                 \quad}                                            \tag{1}
$$
这里 $(t)_+=\max(t,0)$。因此
$$
      \sum_{a_j<L}\frac{4 a_j(L-a_j)}{L^2}\,D b_j(p)[f]
                     \le\frac2\pi m_D(f)\qquad (L>0).              \tag{2}
$$
$L=2a_k$ 时第 $k$ 项的系数为一。若 $k>1$ 且 $f\ne0$，更早的项均严格正，故这一排名单独使用硬钉上盖时严格不等。$f=p$ 给 $\pi\sum_j (L-a_j)_+\le L^2\sum_i p_i/2$，无需对角度作整数化。上式不声称用 $F(f)$ 代替 $2m_D(f)/\pi$。

**证明。** 写 $u(x,y)=\Re q(x+i y)$。有限和与 $p\ge0$ 表明 $q$ 在 $x\to\infty$ 指数快趋于 $m$，任意阶导数相应衰减，$y$ 在任何紧段上一致。令
$$
               B_\epsilon(y)=\int_\epsilon^\infty
                       (x-\epsilon)[u(x,y)-u(x,0)]\,dx .
$$
实轴上 $q$ 为实，故 $B_\epsilon(0)=B'_\epsilon(0)=0$。由调和性与分部积分，
$$
                 B''_\epsilon(y)=m-u(\epsilon,y) .
$$
在任一实紧段的内部，$u(\epsilon,y)\,dy$ 模糊收敛到 $\pi\sum_j A_j(\delta_{a_j}+\delta_{-a_j})$。因为非极点处虚轴值纯虚，而各极点单纯，极点贡献正好是 $A_j\epsilon/(\epsilon^2+(y\mp a_j)^2)$。把 $B''_\epsilon$ 乘 $L-y$ 在 $[0,L]$ 积分，左侧得 $B_\epsilon(L)$。$0$ 非根，$L$ 若是根则权在该处为零，故极限给 (1) 的左侧。右侧积分用[实部下盖 (1)](../../20261211-ising-c4-09/coefficient/minimum.md) 和单调收敛。特别 $L$ 本身碰根时也不需主值解释。

## 条带内的共同下界

在[半条带证明](strip.md#半条带引理)中保留整个条带，对任意 $a_j$ 及 $b=\pi/(2a_j)$ 有
$$
      \Re q(x+i y)\ge A_j b
          \frac{\sinh(2b x)}{\cosh(2b x)+\cos(2b y)}
          \qquad (x>0,\ |y|\le2a_j).                             \tag{3}
$$
特别 $|y|\le2a_j$ 且 $M(yp)\ne0$ 时，令 $x\downarrow0$ 读一次项，
$$
       \Gamma_{iyp}(f,p)\ge A_j b^2\sec^2(b y),
$$
其中 $\Gamma$ 表对应复倾斜下的协方差。任意早于或晚于 $a_j$ 的固定非根 $y$ 均可用，只须位于表示的条带。一般不能将所有 (3) 的右侧直接相加。

## 留数加权的角前缀

若 $f\ne0$，则 $m>0$。在 (1) 使用
$\sum_j A_j(L-a_j)_+\ge L\sum_j t_j A_j-\sum_j t_j A_j a_j$，其中 $0\le t_j\le1$ 有限支撑。取 $L=\pi\sum_j t_j A_j/m$，得
$$
         \boxed{\qquad
              \sum_j t_j A_j a_j\ge
                     \frac\pi{2m}\left(\sum_j t_j A_j\right)^2 .
                    \qquad}                                      \tag{4}
$$
对 $t_j=\mathbf1_{j\le k}$ 已足以给出所有线性截断界，因为 $L$ 给定时使右侧线性表达式最大的选择恰为一枚前缀。$f=p$ 时 $A_j=1$，$m=\sum_i p_i$，故前 $k$ 枚角度之和不小于把全部读数并为同一自旋后的前 $k$ 枚角度之和 $\pi k^2/(2m)$。

## 任意实背景下与全接线的比较

后一个非加权角前缀结论允许任意实场 $h$，不必同号。这里的角度 $a_j(h)$ 指 $z\mapsto Z(h+z p)$ 在开上半平面内各根的虚部，按重数及非降顺序列出。置 $m=\sum_i p_i$，则
$$
 \boxed{\quad
   m L^2-2\pi\sum_j (L-a_j(h))_+
      =\int_{\mathbb R}\log\frac{Z(h+x p)}
                                  {|Z(h+(x+i L)p)|}\,dx\ge0 .
         \quad}                                                    \tag{5}
$$
此处只要 $Z$ 是有限正权的实指数和，且沿 $p$ 的最大与最小指数分别为 $m,-m$ 即可。

证明令 $u(x,y)=\log|Z(h+(x+i y)p)|$。两端主指数项给 $u(x,0)-u(x,y)$ 在无穷远一致指数衰减，$\partial_x u$ 在两端趋于 $\pm m$，任意有界 $y$ 段上只有有限多个零点。由复平面对数的分布 Laplace 公式，$\Delta u$ 是每个根上 $2\pi$ 倍重数的点质量。在 $x$ 上积分，(5) 右侧作为 $L$ 的函数的二阶分布导数正好是 $2m-2\pi\sum_j\delta_{a_j(h)}$，这里限于 $L>0$。靠近零时函数与一阶导数在零均消失，因为实轴无零且 $u(x,y)$ 关于 $y$ 偶。对数奇点沿水平线积分后仍连续，故两次积分给 (5) 的等式。三角不等式给非负。于是
$$
                    \sum_{j\le k}a_j(h)\ge\pi k^2/(2m).
$$
当 $L=\pi k/m$ 且存在 $i$ 满足 $L p_i\notin\pi\mathbb Z$ 时，有限耦合图全部构型的权正，三角不等式严格，所以上式严格。

这给任意背景与**全接线**的比较。若要将全接线改成同图零背景，即 [09 端角前缀 (1)](../../20261211-ising-c4-09/coefficient/prefix.md)，对整数权时仍需证明 (5) 右侧在 $h=0$ 取最小。两者等价，因为一个周期的角度和由共轭性固定，所有周期的前缀比较与所有一次截断的比较互相推出。仅有逐点三角不等式不够。
