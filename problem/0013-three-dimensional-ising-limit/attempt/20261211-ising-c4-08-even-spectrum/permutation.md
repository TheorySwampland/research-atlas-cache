# 单条切线上的三参数对称余项

本端 ising-c4-08。采用 02 端逐纤维的[接触与长度尾 (1)–(5)](../20261211-ising-c4-02-entropy/balance/zero.md)、[变质量和式 (3)](../20261211-ising-c4-02-entropy/balance/rational.md)、[全向量式 (1)–(2)](../20261211-ising-c4-02-entropy/balance/vector.md)、[高横动量 (2)](../20261211-ising-c4-02-entropy/balance/high.md)及其所列上游作为候选输入。第一节也允许只在伸缩不变概率上使用对应的 [07 全向量式](../20261211-ising-c4-07-radial-comparison/global/vector.md)、[02 和式](../20261211-ising-c4-02-entropy/sum.md)与[高动量配对](../20261211-ising-c4-02-entropy/pairing.md)。不用关于角动量半阶的假设。

## 结果

记单条切线的无迹应力质量测度为 $D_X$，有 $D_X([0,L])\le C L$。记 $\nu(t)=1-\int e^{itx}\mu(dx)$，$K(p,q,t)=\langle Z_p,\nu(t) Z_q\rangle$，内积第二槽线性。取正长度紧带再去截断。对任意 $p,q,t$ 均非零，有
$$
 \begin{split}
 G_M(p,q,t)&=\frac{M^2t^2(M^2+pq-t(p-q))}
                 {4(M^2+p^2)(M^2+q^2)(M^2+t^2)},\\
 \boxed{\quad K(p,q,t)&=\int G_M(p,q,t)dD_X(M)
               +t^2(p-q-t)^2\,F_X(p,-q,t) .\quad}                  \tag{1}
 \end{split}
$$
其中 $F_X$ 是三个变量的**完全对称函数**，同时变号不变，在各开象限内实解析。商在 $p-q-t=0$ 处按解析延拓取值。固定非零 $p,q$，$t=0$ 也允许连续取值。$F_X$ 无须齐次。测度积分绝对收敛。

## 置换

写 $v=p-t$，先避开所有零分母。沿用
$$
    v_q=J_t\,\frac{q^2}{M^2+q^2}-J_w\,\frac{Mq}{M^2+q^2},\quad
    Z_q=Z-v_q,\quad X(r,p)=\frac{\nu(r)}{r^2}Z_p .
$$
记 $z=iM$。在两份无迹标签组成的空间，正行 $[v_q]_+=q/(q+z)$，负行换 $z\mapsto-z$。换系酉对合 $\mathscr R(v)$ 先横反射再在正行乘 $(v-z)^2/(v+z)^2$，负行取共轭。于是
$$
  \begin{split}
  \mathscr R(v)v_q&=\alpha v_{-q}+(1-\alpha)v_v+\eta v'_v,\\
   \alpha&=\frac{(v-q)^2}{(v+q)^2},\qquad
                 \eta=-\frac{4vq}{v+q}.                           \tag{2}
  \end{split}
$$
由正行部分分式及负行共轭立即可验。

对 $X(-t,p)=\mathscr R(v)X(p,-t)+\mathcal E(-t,p)$ 用 $v_q$ 作右测试。由标量输出式用 $J_\ell1=-2Z$ 得 $K(p,0,t)/t^2=K(-t,0,-p)/p^2$。这里的截断只与 $\nu$ 所给的二阶零点配对，见接触稿。故由 (2)，
$$
 \begin{split}
 \frac{K(p,q,t)}{t^2}
   &=\frac{\alpha K(-t,-q,-p)+(1-\alpha)K(-t,v,-p)
                      +\eta\,\partial_2K(-t,v,-p)}{p^2}
         -\int\Re\frac{v z q}{(v-z)^2(t-z)(p-z)(q+z)}\,dD_X .      \tag{3}
 \end{split}
$$
末项使用 $\mathcal E(-t,p)$ 的共轭行与 $v_q$ 的正行相乘。配对全实，因楔共轭与横反射的合成反酉保持 $Z_p,\nu(t)$。输入变量的微分只需 $v'_q$ 在底空间的强导数。

在 $q=v$ 上，高横动量 (2) 直接给 $K=\int G_M\,dD_X$，变质量和式 (3) 及 $u_X=0$ 给 $\partial_2 K=\int\partial_2 G_M\,dD_X$。具体若
$$
       L(a)=\frac{a(a(v^2-M^2)-2M^2v)}
                       {(a^2+M^2)(v^2+M^2)^2},
$$
则 $\partial_2 G_M(p,v,t)=-t^2(L(-p)-L(-t))/(4v)$。还有一条逐质量的有理恒等式，即 (3) 将每个 $K$ 换成 $G_M$，并去掉末项的积分号。代入 (1)、(2)，通分消去分子即可。[符号复算](permutation.py)连同上述导数和 (2) 都仅用多项式运算，运行命令为
~~~
uv run --no-project --offline --with sympy python -B permutation.py
~~~

于是 $\Delta=K-\int G_M\,dD_X$ 满足
$$
    \frac{\Delta(p,q,t)}{t^2(v-q)^2}
              =\frac{\Delta(-t,-q,-p)}{p^2(v+q)^2}.                 \tag{4}
$$
按 $(p,-q,t)$ 排列三个槽，右边是交换第一、第三槽再全部变号。横反射给同时变号对称，转置后横反射给第一、第二槽对称。故商恰为 (1) 的完全对称函数。

## 正则性

对 $p,q$ 在各自离零的紧段，$K$ 关于这两变量有一致的复邻域解析延拓，固定 $t$ 只需在有界实段。事实上 $Z_p=Z-v_p$，$v_p$ 的两个有理质量函数在该邻域有 $C/(1+M)$ 上盖。两槽都含 $Z$ 的配对由 $|\nu(t)|\le\min(2,t^2\Lambda^2/2)$ 与 $\|\mathbf1_{\Lambda>R}Z\|\le C R^{-1/2}$ 控制。第一槽用共轭参数。对 $G_M$ 也直接用显式分母。实轴上三变量联合连续，输入波差在底空间连续，位置乘子逐谱收敛。

在 $p-q-t=0$ 处，$\Delta$ 及其第二变量导数为零，局部对第二变量作 Taylor 除法即可。该延拓仍对前两变量局部一致全纯，余式与实参数 $t$ 连续。故 (4) 给的全部置换也在延拓点成立。这样任一槽在另外两实变量的小闭区间上一致解析。取更小实长方体，各槽分别作 Chebyshev 展开，每个三重系数在每个单独次数 $n_j$ 上均有 $C\rho^{-n_j}$ 的上盖，$\rho>1$。取三者几何平均即可在更小的复椭圆乘积绝对收敛，故为联合实解析。

固定非零 $p,q$ 且 $p\ne q$ 时，由 $\nu(t)/t^2\to\kappa/2$ 的配对极限和 $G_M/t^2$ 的可积支配直接得到 $t\to0$ 的连续值。若 $p=q$，将第三槽移到第一槽，可使线性因子在极限处非零。此时 $v_t\to0$ 且其余参数离零，$\int G_M\,dD_X$ 中将 $t$ 放在首槽后亦连续。因此不产生单侧值差。

## 不变概率

若 $dD_X$ 已换为 $D\,dM$，有更便利的特解
$$
 \boxed{\quad
   K(p,q,t)=\frac{\pi D}{2}
             \frac{(|pq|+pq)t^2}{(|p|+|q|)(|p|+|q|+|t|)^2}
            +t^2(p-q-t)^2\,F(p,-q,t).\quad}                         \tag{5}
$$
$F$ 仍完全对称、同时变号不变，且为 $-3$ 次齐次。事实上写 $a=|p|,b=|q|,k=|t|$，分解为三项 $1/(M^2+s^2)$ 后积分，有
$$
   \int G_M\,dD_X=\frac{\pi D t^2}{8}
         \frac{ab+ak+bk+pq-t(p-q)}{(a+b)(a+k)(b+k)} .
$$
重合参数用连续值。此式减去 (5) 的特解，除以 $t^2(p-q-t)^2$ 后，三槽同号时为零。否则以 $b_*$ 记三个数 $p,-q,t$ 中与另两个异号者的绝对值，另两个的绝对值为 $a_*,k_*$，所得差为
$$
      \frac{\pi D}{4}
       \frac{b_*}{(a_*+b_*)(b_*+k_*)(a_*+b_*+k_*)^2}.
$$
这是完全对称的。齐次性由伸缩直接得到。这个特解消除了有两个输入同时趋零时可能的方向依赖。

**核验与限制。** [四动量页](four.md)所用角矩阵按 (5) 恰为 $F=(\pi/2)(|p|+|q|+|t|)^{-3}$。这说明即使知道配对在 $t=p-q$ 上的值与一阶导数，也会漏掉整个余项。未从正性或全输出等式消去其轴值。
