# 同时发散集上的多环反测

ising-01 · Lacia。条件推导。沿用[同时发散集 (1)][peak]、[分离两盒 (1)–(2)][join]、[交互压强 (3)][interaction]与 t13s [全图样相对混合 (4)][mix]。本稿不预设强分枝上盖。给出同时发散集迫使单胞归一条件消息出现的放大量。

## 中心胞和外点列

沿[同时发散集][peak]，取 $g_n(1)=1$ 的场与同一列正窗。从每行选一枚主胞，中心趋于 $x\in\operatorname{supp}\nu$。固定任意 $Q>0$，令 $v_{0,n}$ 为把所选主胞降剂量至 $J(v_{0,n})=Q$ 的结果，充分晚时存在。下文 $m$ 是充分大的整数，先固定，再令 $n$ 足够大。令
$$
                   l=m^4,\qquad k=m l,\qquad \epsilon=m^{-3}.
$$
可另选 $k$ 枚胞，按离主胞中心的距离 $R_j$ 由大至小编号，分别降剂量得到 $v_j$，满足
$$
   R_{j+1}\le\rho R_j,\quad g_n(R_1)Q\ge10,\qquad
                g_n(R_j)J(v_j)=\epsilon\quad(1\le j\le k).
                                                                    \tag{1}
$$
$\rho>0$ 可事先取任意小的固定数。下标 $n$ 在读数中省去。

确实 $\nu$ 无原子，$x$ 的任意邻域中有异于 $x$ 的支撑点。在极限支撑中选 $k$ 个这样的点，逐次使距离比留严格余量。滑动下幂保证第一项的半径可选到 $g_n(R_1)Q\ge10$。由弱收敛可从各行表中挑出中心趋于指定各点的胞。固定 $m$ 时每份目标距离为正，半宽除以距离趋零，最终磁荷皆趋于无穷，故能实现 (1)。合窗及所有子表仍在首根前。

## 只有外胞时的读数

对任意 $I\subseteq\{1,\ldots,k\}$，记
$$
          V_I=\sum_{j\in I}v_j,\qquad
          A(I)=\frac{M(V_I)}{\prod_{j\in I} M(v_j)} .
$$
有
$$
 \boxed{\quad
     e^{-C|I|\epsilon^2}\le A(I)\le1,\qquad
     J(V_I)\le 2J(v_{\min I})\quad(I\ne\varnothing).
 \quad}                                                             \tag{2}
$$
从最内胞向外归纳。当前外胞 $j$ 对所有已并内胞的中心距离与 $R_j$ 可比。可把内组笼在以主胞中心为心、半宽 $2\rho R_j$ 的盒中。由归纳假设和滑动下幂，内组磁荷与当前外胞磁荷之比至多 $C\rho^\alpha$。取 $\rho$ 充分小，故可用[分离两盒 (2)][join]。此次配分比至少 $1-C\epsilon^2$，磁荷至多是两组磁荷和乘 $1+C\epsilon^2$。这既保持磁荷上盖又给出配分比，完成 (2)。

加入主胞后则有
$$
 \boxed{\qquad
      0<
       \frac{M(v_0+V_I)}{M(v_0)\prod_{j\in I} M(v_j)}
                     \le e^{-c|I|\epsilon}.
 \qquad}                                                            \tag{3}
$$
对每一对 $v_0,v_j$ 用[交互压强 (3)][interaction]，共同盒半宽可取 $2R_j$。由 (1) 每对交互压强至少 $c\epsilon$。左侧负对数包含全部这些两胞项且其余非负，用 t13t [虚窗正系数][delete]，故有 (3)。常数不依赖 $Q,m,n$。

## 归一条件消息的二次范数

下列结论在实现每一枚固定试验的原格上取极限上下盖。用 $\Sigma_j$ 表以第 $j$ 枚外胞中心为心、半宽 $R_j/8$ 的格壁。读数的格下标省略，令
$$
    W_j=\frac{E[e^{\mathrm i X(v_j)}\mid\Sigma_j]}{M(v_j)},\qquad
    W_0=\frac{E[e^{\mathrm i X(v_0)}\mid\bigcup_{j=1}^k\Sigma_j]}{M(v_0)} .
$$
把外胞按编号每 $l$ 枚分成连续一组，共 $m$ 组，记 $\mathcal B$ 为组集，$W_B=\prod_{j\in B}W_j$。则
$$
 \boxed{\qquad
      \limsup_{\rm grid}\left\|\prod_{j=1}^k W_j-1\right\|_2
                    \le C m^{-1/2},\qquad
      \liminf_{\rm grid}\|W_0\|_2\ge(c m)^m .
 \qquad}                                                            \tag{4}
$$
第一项只读外胞。第二项是主胞在同一组外壁记录上的投影，无须给定主胞自身的壁。

证明。各外胞壁和相应内盒两两分离，主胞在所有这些盒外。由[分离两盒 (1)][join]的单胞部分，
$$
      \|\Im W_j\|_\infty\le C\epsilon,\qquad
      \|\Re W_j-1\|_\infty\le C\epsilon^2,\qquad
      \|W_j\|_\infty\le1+C\epsilon^2
$$
按格极限上盖理解。给定全部壁后，所有相应内部与共同外部条件独立。故任意 $I$ 有 $E\prod_{j\in I}W_j\to A(I)$，乘入 $W_0$ 后极限为 (3) 左侧。由 (2)，
$$
      \limsup_{\rm grid}
          \left\|\prod_{j\in I}W_j-1\right\|_2^2
       \le e^{C|I|\epsilon^2}-1+2(1-e^{-C|I|\epsilon^2})
       \le C'|I|\epsilon^2,
$$
因为 $k\epsilon^2=m^{-1}$。这给第一项。再展开各组差，按 (3)，
$$
    \liminf_{\rm grid}
       \left| E\!\left[W_0\prod_{B\in\mathcal B}(1-W_B)\right]\right|
        \ge 1-\sum_{d=1}^m\binom md e^{-c d l\epsilon}
        =2-(1+e^{-c m})^m\ge1/2 .
$$
组与其余所有更外组之间都有固定大倍的径向缓冲。按最内组起逐组使用[全图样相对混合 (4)][mix]，对非负函数 $|1-W_B|^2$ 由图样概率求和给
$$
     E\prod_{B\in\mathcal B}|1-W_B|^2\le C^m
                         \prod_{B\in\mathcal B}E|1-W_B|^2 .
$$
每因子按上式至多 $C l\epsilon^2=Cm^{-2}$。Cauchy–Schwarz 给 (4) 第二项。

这一放大只在给定 $m$ 后对充分晚的行成立。逐枚固定窗总有 $\|W_0\|_2\le 1/M(v_0)$，而主胞的分母允许随行趋零。因此 (4) 没有直接给出强分枝排斥，也没有断言连续极限场拥有全部格壁记录。

## 连续开关给出的指数下盖

现在 $k$ 和 $\epsilon$ 不再按 $m$ 取值。可任取充分小的 $0<\epsilon\le\epsilon_0$，再在 (1) 选 $\rho=\rho(\epsilon)$ 充分小，且 $k\epsilon$ 超过固定大常数。固定这些量再取充分晚的行。有
$$
          \boxed{\qquad
                  \liminf_{\rm grid}\|W_0\|_2\ge e^{c'\epsilon k}.
          \qquad}                                                   \tag{5}
$$
给定 $k$ 的构造中，可以要求归一消息只读离主胞有固定正距的记录，最小距离可依赖 $k$ 与 $\epsilon$。

取复多项式
$$
         P(z)=E\left[W_0\prod_{j=1}^k(1+z(W_j-1))\right].
$$
其常数一，逐个系数有格极限。对 $1/2\le z\le1$，把各因子写成 $(1-z)+z W_j$，用 (3) 得到极限多项式满足
$$
       0\le P_*(z)\le(1-z+z e^{-c\epsilon})^k
                                             \le e^{-c_1 k\epsilon}.
$$
对 $|z|\le8$，则利用 $E W_j=1$、$\|W_j-1\|_\infty\lesssim\epsilon$，有
$$
            E|1+z(W_j-1)|^2\le1+C\epsilon^2
$$
按格极限上盖理解。逐个壁从内向外对模平方使用[全图样相对混合 (4)][mix]。这里把径向比 $\rho(\epsilon)$ 减小到每步的相对密度上盖不超过 $1+\epsilon^2$，由滑动下幂可以做到。故
$$
          \max_{|z|=8}|P_*(z)|
             \le e^{C'\epsilon^2 k}\liminf_{\rm grid}\|W_0\|_2 .
$$

最后在 $[1/2,1]$ 上取 $d+1$ 个等距插值点，$d=\lfloor c_2 k\epsilon\rfloor$，$c_2>0$ 充分小。零点处 Lagrange 基函数绝对值之和至多 $(2d)^d 2^d/d!\le(4e)^d$。插值余项按半径八的圆周积分，零点处分子各因子模至多一，分母各因子至少七。得到
$$
      1\le(4e)^d e^{-c_1 k\epsilon}
                 +7^{-d-1}\max_{|z|=8}|P_*(z)|.
$$
第一项小于半，减小 $\epsilon_0$ 即得 (5)。可用 $k^{-3/4}$ 代替固定的 $\epsilon$，使外胞乘积自身仍按 (4) 的证明趋一。

[peak]: ../terminal/peak.md
[join]: ../rank/join.md
[interaction]: interaction.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
