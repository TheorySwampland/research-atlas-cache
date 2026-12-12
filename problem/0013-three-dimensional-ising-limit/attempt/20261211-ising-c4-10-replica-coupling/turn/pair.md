# 双圆盘内任一点的刚性和同时比较

ising-max-10，Lacia。题定三维最近邻单位耦合、精确临界、零场无限体积自由态。使用[单方向复偏心 (1)–(5)](pole.md)（627143a4）、12 [两变量延拓](../../20261212-ising-12-scale-flow/spin.md#两变量延拓)（Git blob f710d71f）、[变步长 (1)–(3)](small.md)（a4856abb）及其上游候选。以下是同一条实际切线 $X$ 内的真实物理半径，$K_X(1)=1$。采用增广盘。

## 双变量

在半径 $R$ 的零时圆盘，以圆心为零，写
$$
     x=R\left(\frac{p+q}2,i\frac{p-q}2\right),\qquad |p|,|q|<1 .
$$
$b_R(p,q)$ 为盘模四分之一次幂磁点向量的全纯延拓。记 $\alpha=pq,\ c=\sqrt{(1-|p|^2)(1-|q|^2)}$。则
$$
 \boxed{\begin{aligned}
      \|b_R(p,q)\|^2&\le
            B_R(p,q)=\exp\int_0^{2\pi}
               \log K_X\!\left(Rc\left|\frac{1-e^{it}}{1-\alpha e^{it}}
                                     \right|\right)\frac{dt}{2\pi},\\
      \|b_R(p,q)\|^2=B_R(p,q)&\quad\Longleftrightarrow\quad
                                    X\text{ 整场伸缩固定}.
 \end{aligned}}                                                     \tag{1}
$$
只取一枚 $R$ 及一对 $p,q$。不须两参数实、互为共轭或模相同。上盖是 12 的两变量条带论证。

事实上先换单位到 $R=1$。用 12 的边值记号 $V_{p,q}(s)$，另一边是 $J V_{\bar q,\bar p}$，两侧均先作用 $e^{-isH_D}$。这些边值都全纯依赖 $(p,q)$，第二边用到反线性。第一边范数平方为
$$
     K_X\!\left(2c\sin\theta/|1-pq e^{2i\theta}|\right)
$$
其中 $z(s)=e^{i\theta}$ 如[复偏心稿](pole.md)。另一边的角可用 $-\theta$。由中点 Poisson 测度便有 (1) 的上盖。设在 $(p,q)$ 取等，则条带内的插值除以外函数 $O$ 是常向量。

对 $\lambda\ne0$ 使 $|\lambda p|,|q/\lambda|<1$，令 $W_\lambda(y)$ 为参数 $(\lambda p,q/\lambda)$ 的条带插值。$|\lambda|=1$ 时就是普通空间旋转，保持两边模，交换模酉群及模共轭。故
$$
                 W_\lambda(y)/O(y)=W_\lambda(-i\pi/2)/O(-i\pi/2)
$$
在整个单位圆成立。固定内部 $y$，同一式全纯依赖 $\lambda$，所以在所列连通环域成立。此处 $O$ 保持原来的一个函数，未把任一依赖参数模的权继续全纯化。若 $pq\ne0$，选 $w^2=pq,\ \lambda=w/p$，即得 $(w,w)$。此时两侧边值模只是原 $|O|$ 乘同一个正常数，故中心仍取等。由单方向稿 (1) 即固定。若一项为零，则让另一项趋于零，同一结论落到盘心，接 02 [盘心 (1)](../../20261211-ising-c4-02-entropy/front/middle.md)。两项本已为零时直接用该稿。

反向，若固定，$K_X(r)=r^{-2d}$，真实盘上两枚实点四分之一次幂波的配对在单位复坐标 $p,p'$ 中为 $|1-\bar p p'|^{-2d}$，由 12 [固定点段](../../20261212-ising-12-scale-flow/orbit.md#固定点)的盘自同构把第一点移到零，接 02 中心荷与内点配对为一。双槽各自延拓给范数平方 $(Rc)^{-2d}$，与 (1) 的上盖相同。

## 允许观察场后再选两个坐标

若完整 Comparator C 失败，则有一枚非固定切线，使
$$
        \boxed{\qquad
       \|b_{1/c}(p,q)\|^2<B_{1/c}(p,q)\le1
                         \qquad(|p|,|q|<1).
                 \qquad}                                           \tag{2}
$$
该见证还可与[相反荷的远端读数 (1)–(2)](axis.md)、[未来锥全分数次 (1)](power.md)的见证取为同一枚，因为使用同一个 $s+\log K_X(e^s)$。各盘须按这里的有效距离 $Rc=1$ 对准。没有由开双圆盘内逐点严格断言到任意边界的统一差。

确实令 $\zeta$ 在单位圆均匀，$v=\log|(1-\zeta)/(1-\alpha\zeta)|$。$E v=0$，由两份对数的圆均值。置 $h=|1-\alpha|$。当 $l\ge\log 2$，
$$
          \Pr(|v|>l)\le C h e^{-l},\qquad E v^2\ge c_0 h .
$$
负尾中 $|1-\zeta|\le 2h e^{-l}$，正尾中 $|1-\alpha\zeta|\le2h e^{-l}$，用单位圆上短弧长上盖。第二个短弧当 $|\alpha|<1/2$ 时要么为空，要么右端已有固定正下盖。下界只取 $|1-\zeta|<h/8$。所以全部复 $\alpha$ 符合变步长稿 (1)，可与物理竖线所用概率和算术平均稿的居中族合并。按 (1) 便得 (2)。
