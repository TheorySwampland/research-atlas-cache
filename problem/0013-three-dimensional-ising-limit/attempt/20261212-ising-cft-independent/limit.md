# 同一磁场律读出的质量与磁化率

取[整空间升温](hot.md)与[相关长度](mass.md)的全部输入。对一条实际磁切线 $X$，仍用[约定 (3)](input.md)，定义
$$
        \beta_R(t)=\beta_c-t\lambda_R/(3R^3),\qquad
        X_t\sim\mathbb P_X^{-t},\qquad t>0 .
$$
这里只指定各 $t$ 的概率律。没有假定它们在同一概率空间上耦合。格点磁场仍按临界单位 $u_R$ 测量。

## 长距离极限和格距极限

取非负光滑紧支概率密度 $\psi$，$\psi_r(x)=\psi(x-re_1)$。设 $m_R(t)$ 为格点单位下 $\beta_R(t)$ 的轴向逆指数相关长度。则有
$$
 \boxed{\quad
       \lim_{R\to\infty} R\,m_R(t)
           = m_X(t):=-\lim_{n\to\infty}
              \frac1n\log\mathbb E[X_t(\psi)X_t(\psi_n)]
                 \ \in(0,\infty).\quad}
 \tag{1}
$$
左边沿取得 $X$ 的原列，右边与 $\psi$ 无关。这里的质量指磁二点的指数率。尚未用它指称整个重构空间中每个扇区的谱下缘。

记 $a_R(k)=G_{\beta_R(t)}(0,ke_1)$。对 $l\ge 2R$ 的整数，有
$$
   \left|-\log\frac{a_R(l)}{q_R}-l m_R(t)\right|
                          \le C+2\log(l/R).
 \tag{2}
$$
先用轴向对数凸性。整数序列的此性质可由站镜和键镜的反射正性得到。站镜给偶数距离为内积平方范数，键镜亦然，因为穿镜权
$e^{J\sigma\sigma'}=\cosh J(1+\tanh J\,\sigma\sigma')$ 为正半定核。在任一镜面上用相距一格的两枚同侧自旋作 Cauchy，得 $a_R(k)^2\le a_R(k-1)a_R(k+1)$。故从 $\lfloor R\rfloor$ 到 $l$ 的平均衰减率不小于 $m_R(t)$。用[质量稿 (1)](mass.md)得 $a_R(l)\le C q_R e^{-l m_R(t)}$。

反向不需 $l$ 是二幂。[面分隔 (1)–(4)](surface.md)给
$$
 a_R(n)\le C\,(l/R)^2\,\frac{a_R(l)}{q_R}\,a_R(n-l)
                 \qquad(n>l).
$$
具体地，在半径 $l$ 的分隔面只取边长 $cR$ 的一层分块，块内二点有 $c' q_R$ 的下界，故分隔面正权的二次型至少是 $c''q_R(R/l)^2$ 乘总权平方。按原证明优化即可。重复此式再取指数率即得 (2) 的反向。单用固定距离的二点收敛不足以防止极小谱权改变大距离指数率，此处反向界排除了这种损失。

由[坐标及斜镜反射](surface.md#反射比较)，格上 $\mathbb E_{\beta_R(t)}X_R(\psi)X_R(\psi_n)$ 夹在 $a_R(\lfloor(n\pm C_\psi)R\rfloor)/q_R$ 的固定倍数之间，$n$ 足够大。于是
$$
 \left|-\frac1n\log\mathbb E_{\beta_R(t)}X_R(\psi)X_R(\psi_n)
                         -R m_R(t)\right|
                   \le C_\psi(1+\log n)/n .
 \tag{3}
$$
固定 $n$ 后，[整空间收敛](hot.md)给左侧第一项的极限，二点下界保证可取对数。先比较 $R m_R$ 的上下极限再送 $n$ 趋无穷，得到 (1)。所有常数在 $t$ 的正紧区间一致。同证 $t_R\to t>0$ 时的收敛，因此 $m_X$ 连续，且在原列上局部一致收敛；GKS 给 $m_X$ 非减。未由此推出严格递增。

## 全空间积分

令 $\chi_R(t)=\sum_{z\in\mathbb Z^3}G_{\beta_R(t)}(0,z)$。则
$$
    \lim_R \frac{u_R^2}{R^3}\chi_R(t)
          =\chi_X(t):=\int_{\mathbb R^3}
              \mathbb E[X_t(\psi)X_t(\psi(\cdot-y))]\,dy
                       \ \in(0,\infty).
 \tag{4}
$$
格上积分为 $u_R^2R^{-3}\chi_R(t)$ 乘 $R^{-3}\sum_i\psi(i/R)$。有界 $y$ 处用临界磁矩，远处用[质量稿 (1)](mass.md)给可积上盖，即得 (4)，并给连续性、局部一致及非增性。改用 $|y|^2$ 权同理，选取中心一致的同一个 $\psi$，右侧再减
$2\chi_X(t)\big(\int |y|^2\psi(y)\,dy-|\int y\psi(y)\,dy|^2\big)$
才对应格点位移的二阶矩。具体为 $u_R^2 R^{-5}\sum_z |z|^2 G_{\beta_R(t)}(0,z)$ 的极限，欧氏长度用于此二阶矩。质量稿的双侧估计给所得数有限且严格正。于是二阶矩长度与轴向指数长度之比也有磁切线确定的极限。

## 由热臂直接得到的尺度关系

以下令原磁单位由同一非负非零探针 $\phi$ 方差一给定，也用该窗定义 $\lambda_R$。写 $\phi_s=s^{-3}\phi(\cdot/s)$，
$$
 c_X(s)=(\mathbb E X(\phi_s)^2)^{-1/2},\quad
 X^{[s]}=c_X(s) X(s\cdot),\qquad
 L_X(s)=c_X(s)^2\Lambda_X(X(\phi_s)^2).
 \tag{5}
$$
固定 $s>0$。沿原列，$u_{sR}/u_R\to c_X(s)$，$X_{sR}\Rightarrow X^{[s]}$。再由[热荷传递 (2)](../20261211-tangent-uniqueness/thermal/charge.md)，
$$
           \lambda_{sR}/\lambda_R\longrightarrow L_X(s)>0 .
$$
两个比值都沿乘法满足链式法则，例如 $L_X(sr)=L_X(s)L_{X^{[s]}}(r)$。它们随 $s$ 连续，用紧区内光滑窗的各阶矩连续性及热荷的一阶范数界。分离热核满足 $K_{X^{[s]}}(z)=L_X(s)^2 K_X(sz)$。

只把同一张改温格的物理尺度从 $R$ 换到 $sR$，取 $t'=t\,s^3/L_X(s)$。格上对应的参数是 $t\,s^3\lambda_R/\lambda_{sR}\to t'$。因而
$$
 \boxed{\quad
   (X^{[s]})_{t'}\overset{\rm law}=c_X(s) X_t(s\cdot),\quad
   m_{X^{[s]}}(t')=s m_X(t),\quad
   \chi_{X^{[s]}}(t')=c_X(s)^2 s^{-3}\chi_X(t).
      \quad}                                                     \tag{6}
$$
对 $t\to0$ 与 $t\to\infty$，$m_X(t)$ 分别趋零与无穷。确实 $s^3/L_X(s)$ 连续，$s\ge1$ 时至少 $c s^{3-d}$，$s\le1$ 时至多 $C s^{3-d}$，由[输入 (2)–(3)](input.md)。令 $t=L_X(s)/s^3$，(6) 中 $t'=1$，而 $m_{X^{[s]}}(1)$ 有与 $s$ 无关的正上下界。用单调性即得。$\chi_X$ 的对应两极限为无穷与零，因 $c_X(s)$ 在 $s\ge1$ 时至多 $C s^\beta$，在 $s\le1$ 时至少 $c s^\beta$。这些结论不假设轨道已固定。

## 若同一磁切线满足 D

此段才假定 $X^{[s]}\overset{\rm law}=X$ 对全部 $s>0$ 成立，$c_X(s)=s^{\Delta_\sigma}$。连续正乘法性给 $L_X(s)=s^{\Delta_\varepsilon}$。由[输入 (2)](input.md)有 $2\Delta_\sigma+\gamma\le\Delta_\varepsilon\le d<2$。若保留[盒边下界的第一项](../20261211-tangent-uniqueness/scale/boundary.md)，还有 $\Delta_\varepsilon\le3-2\Delta_\sigma$。这些幂界先在格上比较固定比值，再对切线中的任意大 $s$ 取幂指数。记 $y_t=3-\Delta_\varepsilon$，则
$$
       m_X(t)=m_X(1)t^{1/y_t},\qquad
       \chi_X(t)=\chi_X(1)t^{-(3-2\Delta_\sigma)/y_t}.
 \tag{7}
$$
这里 (1)、(4) 才保证幂律中的两个振幅均真实、有限且正。尚未构造一条满足 D 的实际切线。这不是对全格距温度临界指数存在性的断言。
