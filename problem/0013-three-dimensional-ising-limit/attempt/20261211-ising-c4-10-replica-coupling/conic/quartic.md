# 固定四次指数读数的复时间代价

沿用[单一实源](pressure.md)的微观律 $U$、独立副本 $U'$、固定 $H$ 和 (1)。$H$ 为两轴交换不变的有限正弦组合，$p_U(H)=d_U(H)=0$。以下只用第一坐标的复时间 $e^s,e^{-s}$。置
$$
    h=1/R,\quad X_R=U(R\,\cdot)/d_R,\quad
    a_h=1/d_R,\quad B_m=\sqrt{K_{X_R}(m^{-1/2})},
$$
$d_R$ 为 $U(R\,\cdot)$ 在标准体窗上的标准差。对[实源稿 (5)](pressure.md#与宏观单位的关系)的 $V_h(s)=A_R(s)/(R^2 d_R)$，令
$$
      T_{R,u}(s)=E\exp[-u^4 V_h(s)^4],\qquad
      \Gamma_R(u)=\sup_{|s|\le r}|T_{R,u}(s)| .
$$
圆盘半径 $r>0$ 固定充分小。$u$ 只需取实数。

## 结论

任意固定 $R$，该期望在 $|s|\le r$ 的邻域有全纯延拓，且
$$
                      \log\Gamma_R(u)\le C |u|^4 a_h^4 .          \tag{1}
$$
设 $c'(0)=b_{1,U}(H)\ne0$。写 $1/2<a\le b_*<3/4$ 为滑动磁幂，$\delta>0$ 取[复时间 (1)](complex.md)的幂。对每个
$$
                0<\kappa<\frac{\delta}
                            {\delta/2+b_*/2-1/4}
$$
有 $c_0,\nu>0$，使任一固定有界区间 $I\subset\mathbb R$ 内
$$
 \boxed{\qquad
  \big|\{u\in I:\log\Gamma_R(u)\le c_0 R^\kappa\log R\}\big|
                       \le R^{-\nu} \quad (R\gg1).
 \qquad}                                                          \tag{2}
$$
集合的大小取 Lebesgue 测度。特别对几乎每个**固定频率** $u$，沿全部充分大的二幂 $R$ 有这一下盖。相比[固定正弦](terminal.md)，不再需要送外层频率到无穷才迫使代价增长。

还有一组趋零的振幅 $u_R\asymp R^{1/2}/a_h\to0$，使
$$
     c R^2\le \sup_{0\le u\le u_R}\log\Gamma_R(u)\le C R^2 .         \tag{3}
$$
下盖仍只要 $c'(0)\ne0$。若 $c'(0)=0$，(2)–(3) 没有声称失败。下文的实轴极限 Taylor 阶数给出两种情形严格分开的版本。

(1) 由相位收缩直接得到。$H$ 各正弦的系数绝对和为常数 $C_H$，任意正整数 $m$ 的 $E V_h(s)^m$ 都有固定复圆盘上盖 $(C_H a_h)^m$，因为每个指数积只是一枚酉相位。逐次对 $e^{-x^4}$ 的幂级数求和。实轴下 $|V_h|\le C_H a_h$，极限就是给定期望。这里允许不经[逐表复合](serial.md)直接以全体指数积求和。

## 真实的矩阶

对 $m\in4\mathbb N$ 足够大，令
$$
             D_m=B_m/m^{1/4}\ge c m^{a/2-1/4}\longrightarrow\infty .
$$
这是四次指数特别适合真面单位的地方。只需用 $a>1/2$。取小数 $0<s_1<r/4$，$0<\theta<1/2$。只要
$$
                    (h\sqrt{9m})^\delta\ll\theta s_1,              \tag{4}
$$
其中小常数可依赖 $H,g$，就由[实源稿 (6)–(7)](pressure.md#单一实源的下盖)的同一证明有
$$
 \begin{aligned}
      &\|V_h(s_1)\|_m\ge c s_1 B_m,\qquad
                 \sup_{|s|\le s_1}\|V_h(s)\|_{8m+4}\le C s_1 B_m,\\
      &\sup_{|s|\le\theta s_1}\|V_h(s)\|_m\le C\theta s_1 B_m .
 \end{aligned}                                                     \tag{5}
$$
此节各上确界限于实轴。确切地，从 $V_h$ 扣去宏观线性项，两份局部磁荷均零，[全阶平均 (2)](packing.md)给余项至多 $C B_m(h\sqrt{9m})^\delta$。一层线性系数在 $s_1$ 绝对值至少 $c s_1$，另一层中心化且独立，第一式遂由[面窗高矩 (8)](terminal.md#面窗高矩的实际单位)得到。这个证明不要求 $m=O(R)$。

## 从一组实振幅恢复矩

令 $u=v u_*$，其中 $u_*>0$。取 $E\subset[-M,M]$，长度至少 $\eta\in(0,1]$，置
$$
     N=8m,\qquad \lambda=u_* s_1 D_m,\qquad
          \Gamma_E=\sup_{v\in E}\Gamma_R(vu_*) .
$$
可在 $E$ 中选 $N+1$ 枚点 $v_0<\cdots<v_N$，相邻距离至少 $\eta/(3N)$。逐次取点并删去其左右此半径内的部分，取了 $N$ 个后尚有余量。令 $\alpha_j$ 为从这些点的值恢复次数至多 $N$ 的实多项式的 $[v^m]$ 系数的权，则
$$
                    \sum_j|\alpha_j|\le(C_M/\eta)^N .
$$
事实上 Lagrange 公式中第 $j$ 项分母至少 $(\eta/(3N))^N j!(N-j)!$，分子各系数绝对值和至多 $(1+M)^N$，求和即可。

取 $P(s)=\sum_j\alpha_j T_{R,v_ju_*}(s)$。在复圆盘 $|s|\le r$ 上，
$$
                |P(s)|\le(C_M/\eta)^N\Gamma_E .                    \tag{6}
$$
而在 $|s|\le s_1$ 的实轴上，只要 $\lambda\le c_M$，则
$$
 \left|P(s)-\frac{(-1)^{m/4}u_*^m}{(m/4)!} E V_h(s)^m\right|
                              \le(C_M'\lambda/\eta)^N.             \tag{7}
$$
先对每个真实样本的非负 $x=(v u_* V_h(s))^4$ 在零展开 $e^{-x}$ 到 $N/4$ 阶，误差不超过 $x^{N/4+1}/(N/4+1)!$。由 (5) 及阶乘下盖，期望误差至多 $(C_M'\lambda)^{N+4}$，再用取系数权即可。这个截断只在实参数上使用，不要求复点的全阶矩也能按此尺度求和。

若 $(C_M'\lambda/\eta)^N\le(c\theta\lambda)^m$，其中 $c$ 固定充分小，则由 (5)–(7) 与阶乘界，
$$
         |P(s_1)|\ge(c_1\lambda)^m,\qquad
         \sup_{[-\theta s_1,\theta s_1]}|P|\le(C_1\theta\lambda)^m .
$$
取 $\theta$ 充分小使 $(2/\theta)^{1/2} C_1\theta<c_1/2$。按[有限频率稿末节](frequency.md#从一段实轴恢复复上盖的下限)，用 $m/2$ 阶 Taylor 多项式从短实区间外推到 $s_1$。由 (6)，两份余项总和至多 $4(C_M/\eta)^N\Gamma_E(2s_1/r)^{m/2}$。因此
$$
    \log\Gamma_E\ge m\left[
          \tfrac12\log(1/s_1)+\log\lambda
                       -8\log(1/\eta)-C_2\right].                 \tag{8}
$$

## 两种参数选择

为证 (2)，令 $u_*=1$，取 $m$ 为最接近 $R^\kappa$ 的四的倍数，$M$ 使 $I\subset[-M,M]$。取 $\varepsilon>0$ 足够小，
$$
        \eta=m^{-\varepsilon},\qquad
        \lambda=m^{-2\varepsilon},\qquad s_1=\lambda/D_m .
$$
取 $\varepsilon$ 使
$$
 \kappa(\delta/2+b_*/2-1/4+2\varepsilon)<\delta,\qquad
                 9\varepsilon<(a/2-1/4)/2 .
$$
首式保证 (4)，第二式使 (8) 的方括号至少为 $c_3\log m$。因 $N=8m$，(7) 后的误差条件对充分大的 $m$ 成立。故任意这样的 $E$ 均有 $\log\Gamma_E\ge c_3 m\log m$。调小 $c_0$，(2) 取 $\nu<\kappa\varepsilon$ 即可。二幂子列的结论由可和性。

为证 (3)，取 $M=\eta=1$，$E=[0,1]$。先固定充分小的 $\lambda>0$ 保证 (7) 后的误差条件，再固定充分小的 $s_1>0$ 使 (8) 的方括号严格正。取 $m$ 为最接近 $c_4 R^2$ 的四的倍数，$c_4$ 充分小满足 (4)。取 $u_*=\lambda/(s_1 D_m)$。因 $B_m\asymp a_h$，有 $u_*\asymp R^{1/2}/a_h$，趋零仍由 $a>1/2$。下盖来自 (8)，上盖由 (1)。令 $u_R=u_*$ 即得。

## 极限实曲线的 Taylor 系数

沿任一 $X_R\to X$ 的宏观子列，(5) 中的线性替代在每个固定实 $s$ 成立。由局部支撑与光滑窗连续性，$T_{R,u}$ 的实轴极限为
$$
  T_u(s)=E\exp[-u^4 Z_s^4],\qquad
  Z_s=c(s)X_s(g)-c(-s)Y_{-s}(g) .
$$
这里 $Y$ 独立同律，以下的 $B_m$ 和 $D_m$ 用极限 $X$ 定义。每个固定阶实 Taylor 系数均存在，沿实参数微分有限张光滑窗并用 Wick 即可。无需假设极限在复圆盘全纯。对 $m\in4\mathbb N$ 和 $|u|\le1$，
$$
 \boxed{\begin{aligned}
      c'(0)=0&\ \Longrightarrow\quad
            |[s^m]T_u|^{1/m}\le C\sqrt{D_m},\\
      c'(0)\ne0&\ \Longrightarrow\quad
          c_H D_m\le\sup_{|u|\le1}|[s^m]T_u|^{1/m}
                                      \le C_H D_m .
 \end{aligned}}                                                     \tag{9}
$$
故只需把这些根在整组固定 $|u|\le1$ 上上盖为 $o(D_m)$ 即可排除 $c'(0)\ne0$。

事实上
$$
       [s^m]T_u=\sum_{4j\le m}
                 \frac{(-u^4)^j}{j!}\,[s^m]E Z_s^{4j} .
$$
$Z_s$ 在实轴上有 $O_{L^l}(|s|)$ 的固定阶矩，因此此式可先作有限实展开。若 $c'(0)=0$ 更只需 $8j\le m$。对每个 $j$ 用[复线性窗 (4)](complex.md#带任意单位相位的宏观线性窗)及 $c(s)$ 的复延拓，得 $|[s^m]E Z_s^{4j}|\le C^m B_m^{4j}$。由 $m^j/j!\le e^m$，上盖即得。$c'(0)\ne0$ 时，上式关于 $u$ 的最高系数绝对值恰为
$$
          |c'(0)|^m E[(X(g)+Y(g))^m]/(m/4)!
                                    \ge(c_H D_m)^m .
$$
以第一处 Lagrange 插值取系数界用于 $[-1,1]$，至多损失 $C^m$，得 (9)。特别对于至少一个固定 $u$，极限曲线在零处并非实解析。更强地，除去长度至多 $m^{-\varepsilon}$ 的集合，可将最高系数下盖传给 $|[s^m]T_u|^{1/m}$，只损失 $C m^\varepsilon$。沿二幂阶取 $0<\varepsilon<a/2-1/4$ 即见几乎处处的非解析性。

这一结论解释了固定频率正弦与四次指数的区别。若欲对无尺度律的局部读数建立比 (2) 更小的复代价，只靠第一份磁荷消零仍不够。第二份系数 $d=0$ 在本页的增长证明中从未使用，其作用仍是将非零一阶角速度锁定到没有尺度律的情形。
