# 配平后只补一层的末值报告

ising-10（t17r）内部 angle，Lacia。采用[正交补全 (1)–(2)、(7)](../clock/completion.md)与[原时钟](../clock/window.md)，参照[正预解式 (1)–(3)](../clock/resolvent.md)。本页有限表的 (1)–(4) 不用临界性。原格估计另用[下尾 (6)](../clock/tail.md)、实场协方差上盖及全尺度磁幂，均沿用引稿候选前提。时间 $T$ 的所有估计先在有限原格上陈述。

## 结论

用正交格胞坐标 $\Xi=(X,Y)$，两层均可有重复原站。写 $D=[0,1)^3$，$S=kR$，$v=S^{-3}$，$f_i=\sqrt v$，$F=f\cdot(X+Y)$。$\mathcal Z$ 指第一份配平记录直到 $T$ 的整段历史。只再给出第二层在原正交补全中的普通报告**末值** $r=R^Y(T)$。此时两层条件独立，且在真实试验下，任取 $0<\nu<(4-4b/3)/(5-4b/3)$，有
$$
 \boxed{\qquad
 E\operatorname{Var}(g\cdot X\mid\mathcal Z,r)
                  \ \le\ C_\nu(\log T)^{-\nu},\qquad
 E\operatorname{Var}(g\cdot Y\mid\mathcal Z,r)\ \le\ 1/T .
 \qquad}                                                           \tag{1}
$$
$|g_i|\le f_i$，允许 $g$ 依赖 $(\mathcal Z,r)$。$b<3/4$ 是滑动上指数，故可取 $\nu=3/4$。时段为 $2\le T\le C_*\min(R^3/u_R^2,S^3/u_S^2)$，常数可依赖固定 $C_*$，一致于所有整数 $R,k$。两层可交换。两个上盖分别对这些读数的条件方差上确界再取期望仍成立。对任意固定的宏观窗，第一层的均方最优预测误差因而趋零，无需读取自身的普通加噪报告。

$r$ 在无条件下是 $TY$ 加独立方差 $T$ 的高斯，且独立于 $X$。但给定 $\mathcal Z$ 时，它的噪声已有一部分与 $\mathcal Z$ 共用。这里没有从 $\mathcal Z$ 和真实 $Y$ 单独恢复 $X$。

## 秩一补全

允许任意可预测 $p,q\ge0$，$p^2+q^2=1$，以下需要 $P_i>0$，在实际配平协议自动成立。写
$$
 dZ_i=(p_iX_i-q_iY_i)dt+dW_i,\qquad
 B_X=\int_0^T p\,dZ,\quad B_Y=-\int_0^T q\,dZ,\qquad
 P=\int_0^T p^2 dt,\quad Q=\int_0^T q^2dt,\quad J=\int_0^T pq\,dt .
$$
所有大写系数在向量上均按对角作用。由补全稿 (7)，条件于 $(\mathcal Z,X,Y)$ 有
$$
             r=B_Y+JX+PY+\sqrt P\,N ,
$$
$N$ 为独立标准高斯。等价地，$y=(r-B_Y)/\sqrt P$ 是 $D_X X+D_Y Y$ 的单位噪声报告，$D_X=J/\sqrt P,\ D_Y=\sqrt P$。每位置只用一个方向。给定 $\mathcal Z$ 的双层后验有竖键 $JXY$。新似然交叉项是 $-JXY$，其余二次项由每站平方确定而消失。故
$$
 \boxed{\quad
 X\perp Y\mid\mathcal Z,r,\qquad
 \text{两层实场分别为 } B_X+(J/P)(r-B_Y),\quad r .
 \quad}                                                            \tag{2}
$$
一层内原站重复时，把所有实场乘相应坐标振幅后加到该原站即可。写 $K_X,K_Y$ 为这时两层各自的协方差矩阵，逐项非负。

对 $N$ 在给定 $\mathcal Z$ 后再给出 $r$ 用全协方差公式。由 (2)，
$$
 \boxed{\quad
 E[D_X K_X D_X+D_Y K_Y D_Y\mid\mathcal Z]\preceq I .
 \quad}                                                            \tag{3}
$$
这允许对角权依赖任意第一段历史，不能把 $r$ 的函数直接放进这个二次型上盖。

再取任意有界可预测 $k_i(t)$，记
$$
       U=\int_0^T k p\,dt,\qquad V=\int_0^T k q\,dt .
$$
给出 $(\mathcal Z,r)$ 后，真实噪声积分 $\int k\,dW=\int k\,dZ-U X+V Y$ 的条件协方差正好为 $U K_X U+V K_Y V$。给定原信号时 $W$ 是标准布朗运动，$k$ 仍可预测。故
$$
 \boxed{\qquad
  E[U K_X U+V K_Y V]\ \preceq\ E\int_0^T k^2dt .
 \qquad}                                                           \tag{4}
$$
与 (3) 不同，这里按所有记录平均。两式共同使用了给出单层末值后另一层与这一层条件独立，否则左侧还有两项异号的跨层协方差。

## 原格上的竖键下尾

现在只用配平协议。令 $\alpha_t(i),\beta_t(i)$ 是两层对 $F$ 的响应除以 $\sqrt v$，从而 $p=\beta/(\alpha^2+\beta^2)^{1/2}$、$q=\alpha/(\alpha^2+\beta^2)^{1/2}$。以下 $P,Q,J$ 始终指各位置的时间积分。写 $H=\log T$。对任意 $0<\gamma<1$ 和 $1\le l<\infty$，
$$
 \boxed{\quad
    \left\|\sum_i v J_i^{-\gamma}\right\|_{L^l}
                       \le C_{\gamma,l} H^{-\gamma}.
 \quad}                                                            \tag{5}
$$
证明。先对 $dt/(tH)$ 用 Jensen，再在位置上用 Hölder。被积量满足
$$
       (t p q)^{-\gamma}
          \le \alpha^\gamma(t\beta)^{-\gamma}
                         +\beta^\gamma(t\alpha)^{-\gamma}.
$$
故其第一项的空间均值至多
$$
 \left(\sum_i v\alpha_t(i)\right)^\gamma
       \left(\sum_i v (t\beta_t(i))^{-\gamma/(1-\gamma)}
                                                 \right)^{1-\gamma}.
$$
第一因子用 $\sum v(\alpha+\beta)=E[F^2\mid\mathcal Z_t]$ 和 Wick 的任意固定高矩。第二因子用[逐位置下尾 (6)](../clock/tail.md)及位置上的 Jensen。交换两层再用 Minkowski 即证。这里没有用单点响应的一致正次高矩。

## 用两种噪声分区

取 $1\le A\le L$，将位置按 $\mathcal Z$ 划成
$$
 E_1=\{P\ge L\},\qquad
 E_2=\{P<L,\ J\ge A\},\qquad
 E_3=\{P<L,\ J<A\}.
$$
以 $f_j$ 表 $f$ 限制到 $E_j$，此处下标表示一组位置。$K_X$ 逐项非负，故控制 $f^\mathsf T K_X f$ 就可同时处理 (1) 的全部 $g$，分组只损失三倍。

* 在 (4) 取 $k=p\mathbf1_{\{P_t<L\}}$，其中 $P_t$ 是累积到 $t$ 的第一层精度。于是 $U=P\wedge L$，$E\int k^2dt\preceq L I$。按确定向量 $f$ 测试，再用 $L f_1\le U f$ 和核正性，得 $E[f_1^\mathsf T K_X f_1]\le 1/L$。
* 在 (3) 取测试 $f_2/D_X$，在该组外置零。故
  $$
         E[f_2^\mathsf T K_X f_2]
             \le E\sum_{E_2} v P_i/J_i^2
             \le C_\gamma L A^{\gamma-2} H^{-\gamma}.
  $$
* 写 $m=\sum_{E_3}v$。任意实场的单层协方差由撤场后的二点逐项控制，故
  $$
        f_3^\mathsf T K_X f_3\le C m^{\,2-2b/3}.
  $$
  确实格胞对中心距离 $d$ 取 $\max(d,1/S)$，撤场核除以 $v$ 后至多 $C d^{-2b}$。当两点在同一个粗站或相邻粗胞时，用 $C R^{2b}$ 即够。非空时 $m^{1/3}\ge1/S$，在此半径内用球行和，外部取边界上盖乘体积，最后再乘 $m$。由 $m\le A^\gamma\sum vJ^{-\gamma}$ 和 (5)，此项期望至多 $C_\gamma(A/H)^{\gamma(2-2b/3)}$。

设 $\lambda=2-2b/3$。合并得
$$
 E[f^\mathsf T K_X f]\le C_\gamma
      \left[L^{-1}+L A^{\gamma-2}H^{-\gamma}
                      +(A/H)^{\gamma\lambda}\right].             \tag{6}
$$
对 $H\ge1$ 取 $A=H^{(2\lambda-1)/(2\lambda+1)}$，$L=H^{2\lambda/(2\lambda+1)}$，再取 $\gamma<1$ 足够近一，得到每个 $\nu<2\lambda/(2\lambda+1)$。$H<1$ 用先验二次界。第二层用 (2) 及普通报告 $r/T$ 预测 $f\cdot Y$，对固定 $f$ 的噪声方差为 $1/T$。再用 $K_Y$ 逐项非负扩到所有 $g$。这证得 (1)。

## 仍缺的比较

把 $R^X(T)$ 和 $R^Y(T)$ 都给出时的协方差记为 $\Sigma_X,\Sigma_Y$。这里 $K_Y=\Sigma_Y$，而 $K_X$ 与 $\Sigma_X$ 一般不同。给出 $Y$ 与 $\mathcal Z$ 后再给出 $r$，$X$ 的剩余协方差仍为 $K_X$，故[正预解式 (3)](../clock/resolvent.md)右侧的真实单层协方差在平均时**大于等于**本页 $K_X$ 的相应均值。这是使用上的方向限制，不能直接去掉 $r$。

若只给出 $(Y,\mathcal Z)$，用 (4) 的原噪声同时给出 $P\ge L$ 上的 $1/L$ 界，此时 $Y$ 已固定。$P<L$ 上缺 (3) 的 $J^2/P$ 权。[逐位置恢复 (5)](recovery.md)中还有另一层乘子的集中问题。本页没有排除[终端独占质量](endpoint.md)。
