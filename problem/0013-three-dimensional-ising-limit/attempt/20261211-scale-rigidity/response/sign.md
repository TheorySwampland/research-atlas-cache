# 远端热量的单一符号判据

采用[乘积构造](cubic.md)和[绝对精度下的加法](addition.md)的输入。令 $\mathcal K_+,\mathcal K_-$ 为实际切线紧集 $\mathcal K$ 中任意两个不交紧子集。给定 $j\ge0$、$\epsilon>0$、$M>0$，存在**一枚**实光滑紧支有号源 $h$，使
$$
          \int h=0,\qquad \|h\|_{C^j}<\epsilon,\qquad
       B_X(h)> M\quad(X\in\mathcal K_+),\qquad
       B_X(h)<-M\quad(X\in\mathcal K_-).                            \tag{1}
$$
它可在所有切线上同时满足 $Q_X(h)>0$。若只要求 (1)，也可要求 $h$ 对有号坐标置换不变，见下文。

## 非对称的两枚盒

由[磁荷分离 (1)](cubic.md)先在整个 $\mathcal K$ 上取一枚磁荷有正下界的小源 $g$ 和一枚按 $\mathcal K_\pm$ 分开符号的小源 $f$，二者积分为零。利用许多分离平移副本，能把 $g$ 的磁荷下界做成大于 $1+\sup_X |Q_X(f)|$，仍保持小源。把这样选定的 $g$ 与 $f$ 再隔开距离 $D$，取 $h=f+\tau_{De_1}g$。由[多盒公式 (4)](addition.md)，
$$
 B_X(h)=B_X(f)+B_X(g)+A_X(D e_1)Q_X(f)Q_X(g)+O(D^{-\eta}).
$$
单盒项在 $\mathcal K$ 上一致有界，而 $A_X(D e_1)\gtrsim D^\zeta$，从而得 (1)。磁荷一致正由同稿的磁量加法。这一步保留了[中性限制](neutral.md)的前提差异，有正热响应的源不可能恰好中性。

## 立方对称的布置

对称条件下可以用一枚中心源 $g$ 及六枚等距的 $f$。先取 $f$ 自身立方不变，再用同样的小源构造选 $g$ 立方不变，磁荷下界充分大。记 $U=\{\pm e_i:1\le i\le3\}$，$h=g+\sum_{u\in U}\tau_{D u}f$。多盒公式给出
$$
   B_X(h)=O_{f,g}(1)+6 A_X(D e_1)Q_X(f)Q_X(g)
                   +\tfrac12\sum_{u\ne v} A_X(D(u-v))Q_X(f)^2 .
$$
$\sum_{u\ne v} A_X(D(u-v))\le C A_X(D e_1)$ 一致于 $D\ge1$。取 $Q_X(g)$ 的下界大于 $(6+C)(1+\sup_X |Q_X(f)|)$，就同时保留正磁荷与 (1)。这里取 $g$ 的副本时先确定其内部间距，最后才选 $D$。

## 只用有号源造成的原格短键变化

固定 $j,\epsilon$ 和上述参考探针。令 $s$ 为正实观测尺度，原格胞场为 $X_s$，以及
$$
 E_{s,h} W= \frac{E[W e^{X_s(h)}]}{E e^{X_s(h)}},\qquad
 \varepsilon_i=\sigma_i\sigma_{i+e_1},\qquad
 R_s(h)=p_{\lfloor s\rfloor}
   \lim_{l\to\infty}
       \frac{E_{s,h}\varepsilon_{le_1}-E\varepsilon_{le_1}}
             {\operatorname{Cov}(\varepsilon_0,\varepsilon_{le_1})}.
$$
由[热秩一 (3)](../../20261211-tangent-uniqueness/thermal/rank.md)该极限就是 $p_{\lfloor s\rfloor} L(e^{X_s(h)})/E e^{X_s(h)}$。能量相关在分母上为正。原格胞和直接采样的平滑源之差在二阶范数趋零，Wick 和支撑盒的泛函界保证用实际格点采样得到相同的渐近结果。对固定 $s$ 的指数倾斜也可直接换成 $\cosh X_s(h)$，因为键为偶。

沿任何收敛到 $X$ 的尺度列，$R_s(h)=(p_{\lfloor s\rfloor}\lambda_s)(B_X(h)+o(1))$，正因子在全尾夹在常数之间。因此 C 等价于对所有上述零积分、立方不变小源，
$$
              \text{不存在 }\quad
              \liminf_{s\to\infty}R_s(h)<0<
                   \limsup_{s\to\infty}R_s(h).
$$
实际上失败时，可使上下两端各自越过任意预定的相反门槛，而且磁荷在两列上都严格为正。这个判据尚缺原格符号的选择。只读关于一张镜面反号的源不足以利用本判据，因为这种源在全部切线上都中性。
