# 单条扣除与极限的实解析性

Lacia，ising-02。沿用[三动量有限部分 (1)–(4)](triple.md)、[回归平衡与小幂 (1)–(6)](weight.md)的模型及候选前提。取后者的同一份 $m$。本页的单条扣除无需先对整轨道平均。与[三动量稿 (1)](triple.md)的总扣除相认时才用[光线配对连续性](continuity.md)和[平衡窗](balance.md)。

## 结果

对 $xyz\ne0$ 实，写 $t=|x|+|y|+|z|$，$u=t/3$，$f(X)=F_X(1,1,1)$。$F_X$ 是 08 [单条置换 (1)](../../20261211-ising-c4-08-even-spectrum/permutation.md)中的对称余项。$T,L,Q_X,Q^0$ 见[三动量稿 (1)–(2)](triple.md)。定义
$$
 \begin{aligned}
   \mathcal F_X(x,y,z)
     &=F_X(x,y,z)+a(X) T(x,y,z)-L(x,y,z)f(\sigma_{-\log u}X),\\
   \mathcal Q_X(x,y,z)
     &=Q_X(x,y,z)-a(X)Q^0(x,y,z)
             -y^2(x+z-y)^2L(x,y,z)f(\sigma_{-\log u}X).
 \end{aligned}
$$
则两函数关于三个参数在各开象限内实解析。任取其中的紧片 $K$、[小幂 (1)](weight.md)的 $r<\theta<1$，存在共同的复邻域，其中对 $m$ 几乎处处的 $X$ 有
$$
 \boxed{\qquad
   |\mathcal F_X|+|\mathcal Q_X|\le C_{K,\theta}W(X)^\theta,\qquad
   \int_S \mathcal F_X\,dm=F,\qquad
   \int_S \mathcal Q_X\,dm=y^2(x+z-y)^2 F .
 \qquad}                                                           \tag{1}
$$
这里 $W$ 为[小幂稿 (3)](weight.md)的包络，$F$ 为[三动量稿 (1)](triple.md)的有限部分，具有[零轴稿 (1)、(6)](axis.md)的连续边界值。两个积分在复邻域局部一致绝对收敛，可逐次微分。含模号的动量按每个开象限的符号单独作线性延拓。

此外，平衡窗列的
$$
 \boxed{\qquad
      F_h-C_h L\longrightarrow F,\qquad
      Q_h-A_h Q^0-C_h y^2(x+z-y)^2 L
                        \longrightarrow y^2(x+z-y)^2 F
 \qquad}                                                           \tag{2}
$$
在各开象限的小复邻域中局部一致全纯收敛。因此任意有限阶实导数也同样收敛。此处 $A_h,C_h,F_h$ 均取原三动量稿的定义，没有更换归一。

## 两个逐条估计

记 $G_M$ 为 08 置换稿的特解。把三动量稿的 (2) 逐条写成
$$
    Q_X-a(X)Q^0
       =d_X+y^2(x+z-y)^2\widehat F_X,\qquad
    \widehat F_X=F_X+a(X)T,
$$
其中
$$
      d_X=D_X[G_M(x,-z,y)]-\frac{4a(X)}\pi
                                    \int_0^\infty G_M(x,-z,y)dM .
$$
在每个实参数紧片的小复邻域，任取 $r<\gamma<1$，有
$$
       |d_X|\le C_\gamma W(X)^\gamma .                              \tag{3}
$$
确实对 $v$ 在正紧段，
$$
 D_X[(M^2+v^2)^{-1}]-\frac{2a(X)}v
            =\frac2v\big(a(\sigma_{-\log v}X)-a(X)\big).
$$
实段上由[小幂 (3)–(4)](weight.md)得 $C W(X)$ 上盖。由于左边在小复邻域全纯且一致有界，用该稿 (6) 的半盘估计得 $C_\gamma W(X)^\gamma$ 复上盖。再由 Cauchy 公式及[有理谱积分 (2)](kernel.md#纯剪切的质量参照)的单纯形平均即可。具体地，在较小复邻域，所有分母参数平方的凸组合都有正实部，其主平方根留在上述复邻域。未对接近重合的分母参数作分式拆分。

对[三动量稿 (3)](triple.md#固定两个绝对值之和)的 $I_X$，实 $y$ 固定时，关于其余参数的小复邻域有
$$
                    |I_X|\le C_\gamma W(X)^\gamma .                \tag{4}
$$
常数对 $y$ 的实紧片一致。这里仍保持 $|p|+|r|=|p'|+|r'|$ 的线性关系，首槽用共轭参数延拓。直接在该稿 (4) 中展开，两指数波同取的项仍精确消失。正长度谱测度的二幂段上，$t_p$ 的范数至多
$$
       C(1+L)e^{-c L} L^{-1/2}\langle L\rangle_\delta W(X)
                       \quad (L\le\Lambda<2L)
$$
由[小幂稿 (4)](weight.md)给出。两个 $t$ 相乘时短端多付 $C L^2$，因 $\delta<1/2$ 可和。若只有一枚 $t$，把 $\nu(y)$ 给它即可。带 $l$ 的项由[小幂稿 (6)](weight.md)和其余项的一致上盖处理。得 (4)。未按复 $y$ 延拓位置乘子本身。

## 每条切线的有限部分

先在实参数紧片证明 $|\mathcal F_X|\le C_\gamma W(X)^\gamma$。混号时按三动量稿的排列取 $x=p>0,z=-q<0$，$|y|<p+q=d$，$p'=(d+y)/2,\ q'=(d-y)/2$。则
$$
      \frac{y^2(p-q-y)^2}{pq}\widehat F_X(p,y,-q)
           = I_X+\frac{d_X(p',y,-q')}{p'q'}
                          -\frac{d_X(p,y,-q)}{pq}.
$$
右侧在固定 $d,y$ 时对 $p$ 有 (3)–(4) 的局部复上盖，故在 $p-q=y$ 附近按二阶零点除去，仍有同一上盖。这里采用 08 给出的单条解析性保证零点。任何混号三元组在置换及整体反号后都可取这样的严格余量。

同号时设 $x,y,z>0$。保持 $t,y$，对 $x,z$ 的两个分拆有
$$
  \frac{F_X(x,y,z)}{xyz}-\frac{F_X(x',y,z')}{x'yz'}
      =\frac{I_X-d_X(x,y,z)/(xz)+d_X(x',y,z')/(x'z')}
                    {y^3(t-2y)^2}.
$$
先将最小坐标放中槽，再把另两槽换成 $u,2u-y$。第二步将 $u$ 放中槽，把另两槽换成 $u,u$。两步均可用 (3)–(4)，故
$$
    \left|F_X(x,y,z)-\frac{xyz}{u^3}F_X(u,u,u)\right|
                              \le C_\gamma W(X)^\gamma .
$$
负象限用同时反号。伸缩换元给 $u^3F_X(u,u,u)=f(\sigma_{-\log u}X)$，而 $L=|xyz|/u^6$，故正是所称逐条估计。

08 [置换稿的正则性](../../20261211-ising-c4-08-even-spectrum/permutation.md#正则性)在每个实紧片给出 $F_X$ 的共同复邻域及一致上盖。其两输入的有理质量上盖和除去二阶零点均一致，三槽置换后用 Chebyshev 系数的几何平均，故这里不需要依赖 $X$ 的解析半径。$f(\sigma_{-\log u}X)$ 按上段的对角式延拓。于是 $\mathcal F_X$ 本身也有一致的复上盖。取 $\theta<\gamma<1$，逐变量应用半盘估计，每步取直径的调和测度大于 $(\theta/\gamma)^{1/3}$。第一步对另两实变量一致，第二步对首槽的缩小复邻域和第三实变量一致，最后一步得 (1) 的联合复上盖。$W$ 只需上有界，应用前可除以其上界。由
$$
             \mathcal Q_X=d_X+y^2(x+z-y)^2\mathcal F_X
$$
和 (3) 得另一上盖。因 $W^\theta\in L^1(m)$，两份绝对积分已可取。

## 与平衡窗相认

取 $H=h^2$。按[平衡窗 (1)](balance.md)和[光线配对 (1)](continuity.md)，
$$
    J_h(s)=\int H(X)\big(f(\sigma_{-s}X)-f(X)\big)dm(X)
                             \longrightarrow0                      \tag{5}
$$
对实 $s$ 在紧段一致。这里 $f$ 的连续性正是三动量稿同号扣除中已用的连续性。此收敛在实紧段的小复邻域也局部一致。事实上 $f(\sigma_{-s}X)=e^{3s}F_X(e^s,e^s,e^s)$ 对 $s$ 有一致的局部复上盖。对实 $s$ 换元求导得到
$$
               J'_h(s)=\int \dot H(X)f(\sigma_{-s}X)dm(X).
$$
两端关于 $s$ 单独延拓后仍全纯相同。右侧有与 $h$ 无关的上盖，因为[平衡窗](balance.md)给 $\|\dot H\|_1\le C$。于是 $J_h$ 本身也有一致复上盖，再由实轴收敛和全纯族的紧性即得结论。这里不必假设 $h$ 关于流实解析。

现在有
$$
 \begin{aligned}
      F_h-C_h L&=\int H\mathcal F_X dm+L J_h(\log u),\\
      Q_h-A_hQ^0-C_h y^2(x+z-y)^2 L
           &=\int H\mathcal Q_X dm
                        +y^2(x+z-y)^2L J_h(\log u).
 \end{aligned}
$$
在小复邻域按 (1) 的上盖和 (5) 取极限，实轴上由[三动量稿 (1)–(3)](triple.md)相认，得 (1)–(2)。特别 $\int d_Xdm=0$。若直接把 $\mathcal F_X,\mathcal Q_X$ 中的 $f(\sigma_{-\log u}X)$ 换为 $f(X)$，本证明没有给两份差的绝对积分。

**范围。** 未对 $xyz=0$ 给出解析性，也未证明 $C_h$ 有界。极限正性必须从另外的可积组合取得。
