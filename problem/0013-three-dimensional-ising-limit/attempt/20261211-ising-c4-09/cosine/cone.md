# 任意有限铁磁图和实际切线的正窗余弦锥

本端 ising-c4-09，cosine 子任务。使用[差窗模比较 (1)](difference.md)，故依赖[正虚窗无零域](../tube.md)和[逐键删图](../../20261211-conformal-locality/choice/magnetic/delete.md)。按这些输入的候选推导，解决 [t13w 森林稿 (2)](../../20261211-scale-rigidity/mirror/acute.md) 的符号问题。森林稿中全阶形式级数逐项非负的更强陈述尚未推出。

## 有限图

沿用差窗稿的 $M(x)=E\cos(\sigma\cdot x)$，$\mathcal D$ 为非负窗首根前的区域，$\overline{\mathcal D}$ 包含各首根端点。在 $\mathcal D$ 上写
$$
     A(x)=\frac{\cos(\sigma\cdot x)}{M(x)},\qquad
     S(x)=\frac{\sin(\sigma\cdot x)}{M(x)}.
$$
任意 $x,y\in\overline{\mathcal D}$ 都有
$$
    \boxed{\quad
      \operatorname{Cov}(\cos(\sigma\cdot x),\cos(\sigma\cdot y))\ge0,
        \qquad E[\sin(\sigma\cdot x)\sin(\sigma\cdot y)]\ge0 .
       \quad}                                                      \tag{1}
$$
首根前还有对所有站 $i,j$ 的结论
$$
  \boxed{\qquad E[\partial_i A(x)\partial_j A(y)]\ge0,
             \qquad E[\partial_i S(x)\partial_j S(y)]\ge0 .\qquad} \tag{2}
$$

先考虑没有减均值的配对。差窗稿 (1) 在 $h=0$ 给
$$
                          M(x-y)\ge |M(x+y)|.
$$
这里 $M(x-y)$ 的正号由首根前的径向连续性及端点极限给出。两侧相加或相减再除以二，即得任意两余弦和任意两正弦的原始配对非负。特别是任一窗恰在首根时，余弦配对已是协方差。

现在取 $x\in\mathcal D$，置
$$
        q_i(x)=-\partial_i\log M(x),\qquad
                 r_i=\frac\pi2-\arctan q_i(x).
$$
由[坐标角 (1)](../angle.md)，$x+r_i e_i$ 恰在首根。确实 $q_i(sx)\le q_i(x)$ 对 $0\le s\le1$，而
$$
 M(sx+sr_i e_i)=M(sx)\,[\cos(sr_i)-q_i(sx)\sin(sr_i)] .
$$
于是 $0\le s<1$ 时右边严格正，在 $s=1$ 为零。由单站平方为一，
$$
     \partial_i A(x)=
       \frac{\cos(\sigma\cdot(x+r_i e_i))}{M(x)\sin r_i},\qquad
     \partial_i S(x)=
       \frac{\sin(\sigma\cdot(x+r_i e_i))}{M(x)\sin r_i}.            \tag{3}
$$
两个分母都严格正，代入原始配对得 (2)。沿 $[0,x]$、$[0,y]$ 各积分一次，用 $A(0)=1$ 及 $EA(x)=1$ 得 $E[(A(x)-1)(A(y)-1)]\ge0$。乘回两正均值，连续到端点即得 (1)。式 (3) 对任意 $i$ 成立，包括 $x_i=0$。

## 慢变量与实际切线

按题定三维单位最近邻、精确临界、零场自由态，先固定有限支撑磁窗自由耗尽，再按任一归一实际磁切线取极限。上式中的有限维非负向量由非负磁窗的原格权给出，式 (2) 允许把两端分别乘非负方向权求和。固定紧支窗在极限场上严格位于首根前，意味着径向闭段有正下界，故由局部一致特征函数收敛，在充分晚的近似中也严格位于首根前。沿序列用二阶以上矩传递和有界三角函数即可传 (1)–(2)，再由连续性传 (1) 至各自端点。非负 Schwartz 窗可先作非负光滑紧支截断。差窗稿的任意实背景版 (1) 亦可用固定实指数矩传递。

于是对于任意实际切线 $X$，在[局部稠密稿](../../20261211-scale-rigidity/mirror/span.md)末节的记号下，
$$
                           \boxed{\mathcal C\subset\mathcal C^*.}    \tag{4}
$$
只须正窗首根余弦内积非负，再取非负有限和与二次闭包即可。这里不需要使用该稿的稠密性。归一余弦任意非负方向导数之间、归一正弦任意非负方向导数之间的内积也都非负。一次导数与同类未求导配对亦非负，后者可由一个变量作径向积分取得。

(4) 给内积符号，未给扣去热方向后的二倍收缩或[互信息判据](information.md)所需的衰减幂，尚未得到 Comparator C。
