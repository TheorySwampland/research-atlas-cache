# 前向的严格偶导数与高阶系数

取[正测度表示 (1)–(3)](dispersion.md)、[严格升温阈值 (1)–(3)](repulsive.md)及其候选前提。$\nu$ 取前向交叉变量，$s=2m^2+2m\nu$。在 $|\nu|<m$ 写
$$
          \mathscr M(\nu)=\mathscr M(0)+
                           \sum_{j\ge1} c_j(\nu/m)^{2j}.
$$
则
$$
        \boxed{\quad
            c_j>0,\qquad \sum_{j\ge1}c_j=-\mathscr M(0),\qquad
            c_j\sim\frac{32\pi m}{j\log^2 j}.
                  \quad}
 \tag{1}
$$
$c_{j+1}$，$j\ge0$，为 $[0,1]$ 上一份非退化正测度的矩。特别地，$c_j>c_{j+1}$、$c_{j+1}^2<c_j c_{j+2}$ 且任意有限阶 Hankel 矩阵严格正定。于是
$$
              0<\mathscr M''(0)<-2\mathscr M(0)/m^2 .
 \tag{2}
$$
[反周期与普通周期首模之和 (3)](twisted.md)的极限严格负。沿实 $0<\nu<m$，$\mathscr M(\nu)<0$ 且严格递增。

## 正交点的另一端

$0<\nu<m$，令 $E=\sqrt{2m^2+2m\nu}$。两对相反实权的夹角取 $\arccos(\nu/m)$ 时，按[正交点与亚阈值的重叠](perpendicular.md#严格正号及几何不变量)及[散射归一 (4)](range.md)，
$$
               \mathscr M(\nu)=-8 E\,G(2m-E;0)
 \tag{3}
$$
在靠近右阈值的实开段成立，最后的零表示前向角。各个固定 $\nu<m$ 都可从正交点沿实开段用有限个邻域继续。不需要统一跨过端点的半径。因[真实前向核](elastic.md#静心系中的角核)在阈值附近从下方延到物理上缘，(3) 与同一个割域延拓也在小的上半邻域成立。于是
$$
              -\mathscr M(\nu)\sim
                 \frac{32\pi m}{\log(m/(m-\nu))}
                                  \qquad(\nu\uparrow m).
$$
由[正表示 (1)](dispersion.md)及正轴单调收敛，$\gamma(\{0\})=0$。展开同一式得到
$$
          c_j=b m^2\mathbf1_{j=1}
                    +\int_{(0,\infty)}
                       \frac{t^2}{m^2+t^2}
                       \left(\frac{m^2}{m^2+t^2}\right)^j
                            d\gamma(t).
 \tag{4}
$$
将 $t$ 映到 $y=m^2/(m^2+t^2)$，取 $y(1-y)d\gamma$ 的推前加上 $b m^2\delta_0$，恰给 $c_{j+1}$ 的矩表示。由首项对数，$\gamma$ 必有在正数上无限多点的支撑，下文还可直接读其端点密度。故所有有限 Hankel 型正性均严格，用非零多项式的平方积分即可。几何求和给 (1) 的第二式，进而 (2)。

## 读出测度在零附近的首项

写 $\nu=\sqrt{m^2+t^2}>m$，$t>0$ 小。按[右半面 (3)](dispersion.md)，
$$
               \gamma'(t)=\frac{2}{\pi}
                                \frac{\operatorname{Im}
                                        \mathscr M(\nu+i0)}{t}.
 \tag{5}
$$
确实此处 $w=0^+-it$，对正实部取极限，$w/(w^2+r^2)$ 在 $t>0$ 上的实部给 $\pi\delta_r/2$。可先按任意支于小正开段的光滑测试积分，用加权有限性处理远尾。由 (3) 的物理边缘连续性，该段确实是密度而无其它部分。

置 $x=E-2m$。此时 $x\sim t^2/(4m)$。由[阈值零次分波 (1)–(2)](repulsive.md)，
$$
   \operatorname{Im}\mathscr M(\nu+i0)
           =\frac{16\pi^2 E}
               {(\log(m/x)+2\pi R_0(-x))^2+\pi^2}
                      +O(x^2).
$$
故
$$
                    \gamma'(t)\sim
                         \frac{64\pi m}
                              {t\log^2(m^2/t^2)}.
 \tag{6}
$$
上述常数使用 $de/(2\pi)$ 的角测度和相对论外腿归一。没有对远离最低弹性区的测度作正则性断言。

## 由端点密度算高阶矩

在 (4) 里令 $v=t^2/m^2$。远离 $v=0$ 部分为指数小量，用 $\int(1+t^2)^{-1}d\gamma<\infty$。小正段的积分由 (6) 与
$$
             32\pi m\int_0^{v_0}
                      \frac{(1+v)^{-j-1}}{\log^2(1/v)}\,dv
$$
有相同首项。令 $v=r/j$，$r\le\sqrt j$ 时 $\log^2 j/\log^2(j/r)\le4$，另有共同 $C e^{-c r}$ 上盖。其余 $r>\sqrt j$ 的积分即使乘 $\log^2 j$ 也指数小于任一反幂。得 (1) 的最后一式。特别，交叉变量幂级数的收敛半径恰为 $m$，高阶系数的主常数仅由最低质量决定。
