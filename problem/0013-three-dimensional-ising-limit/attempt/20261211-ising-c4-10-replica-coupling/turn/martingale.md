# 在同一双臂条件律上的有号鞅及全部有限阶矩

ising-max-10，Lacia。用[端盒 (1)–(3)](physical.md)（951cdeb0）、[双镜长段 (5)](ends.md)（a0cbe3c9）、[接续稿末节](port.md)（960e2544）、[一枚色标 (1)](mark.md)（3785f509）、[自由外端 (3)–(4)](free-end.md)（86dab7e6），另用 t16v [镜锥 (1)](../../20261211-tangent-uniqueness/defect/mirror-cone.md)、[两步严格配对 (4)–(7)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)和 t16w [键镜 (1)](../../20261211-conformal-locality/thermal-seam/nearest.md)（Git blob 9682bfed、7ebdcc04、f3f54705）及各自候选输入。

## 一份概率律

在真实键镜双臂极限 $\mu=\mu_e$ 上，$\mathcal F_r$ 读半径 $r$ 盒内全部类型及实键，或始终只读类型。沿用 $h=h_e,\ U=U_e,\ b_r=p_r/r,\ k_r^2=E[U\tau_{r e_3}U]$。$a$ 为记录，给自旋后其取键条件概率为 $w_a$。端盒稿的概率与有号表为
$$
       F_a=h w_a,\qquad
       \mu_r(a)=L_{\rm b}(F_a),\qquad
       \omega_r(a)=\ell(\mathsf o F_a),\qquad S_r=b_r/k_r .
$$
$\mathsf o$ 是第二镜奇投影。以下不需把无穷体积有号表当作有限测度。$S_r$ 趋于无穷，且对 $s\ge r$ 有
$c(s/r)^\eta\le S_s/S_r\le C(s/r)^K$，充分大后适用，如端盒稿 (1) 前。若采用 t17z [固定单位 (1)](../../20261212-ising-trace-ward/unit.md)（Git blob 7b7c9497），还有 $S_r\asymp r^2 p_r$。

在两种过滤下各自有
$$
 \boxed{\begin{aligned}
       \omega_r&\ll\mu_r,\qquad Z_r=d\omega_r/d\mu_r,\qquad
           E_\mu[Z_s\mid\mathcal F_r]=Z_r \quad(s\ge r),\\
       \|Z_r\|_{L^p(\mu)}&\asymp_p S_r\qquad(1\le p<\infty).
 \end{aligned}}                                                     \tag{1}
$$
两鞅关于第二镜均奇。类型鞅是完整鞅给定同盒类型的条件均值。对任一事先固定的无界递增整列 $r_j$，存在共同 $c>0$ 使 $\mu$ 几乎处处
$$
 \boxed{\quad \limsup_j Z_{r_j}/S_{r_j}\ge c,\qquad
              \liminf_j Z_{r_j}/S_{r_j}\le-c .\quad}                \tag{2}
$$
尤其两种鞅在二幂半径上频繁达到各自尺度的两种符号，且对任意 $\epsilon>0$，$|Z_{2^j}|\le j^\epsilon S_{2^j}$ 最终几乎处处成立。这里“频繁”只断言无穷多次，不断言正密度。鞅的均值恒零。这些结论不预设 C。

## 两步后非小即有正质量

取镜锥稿的固定倍率 $D$ 及传递面 $s_i=D^i$，用 $\Pi_i$ 表真实条件期望到此面。对任意 $F_a$ 和足够包住内盒的面，
$$
                   x_i(a)=\|\Pi_i F_a\|_2/b_{s_i}.
$$
关键是下式可在**同一个倍率**上取任意 $\varepsilon>0$，
$$
       x_{i+2}(a)\le \varepsilon x_i(a)+C_\varepsilon\mu_r(a).
                                                                    \tag{3}
$$
开始层的绝对门槛允许依赖 $\varepsilon$，与 $r,a$ 无关。$F_a$ 的条件消息在第一镜热偶极正向锥。原因如接续稿，实键开时对符号只是等号约束，闭时为常权，指定图案后 $h$ 在异色时为二倍正的字符单项式，固定或加总内部记录都保持锥。归一为 $\Pi_iF_a/\|\Pi_iF_a\|_2$。若第一项不够上盖，归一消息传两步的二次范数至少 $c_D\varepsilon$，因两层的 $b$ 比有固定下盖。用两步严格配对稿 (5)，在第 $i+m$ 层配任意充分远的标准反传向量，先照 (4)–(7) 除去外面至此的 $b$ 比，所得二次范数有上盖，再传两步的范数有共同正下盖。$m$ 可依赖 $\varepsilon$，只在配对时选择，不改 (3) 步长。故如接续稿末节，以 $h$ 配同一远标作分母再送远端至无穷，得到
$$
                 L_{\rm b}(F_a)\ge c_\varepsilon
                                      \|\Pi_i F_a\|_2/b_{s_i}.
$$
又有 $x_{i+2}\le C_D x_i$，得 (3)。当初始向量为零时以后均为零。

## 任意阶矩

取 $i$ 为 $s_i\ge C_* r$ 且过所需门槛的第一层。以 $\mathcal A_{2r}$ 表根出双臂到 $2r$。端盒稿 (3) 的先翻簇、再经分离缓冲至上确界的证明逐图案给
$$
     x_i(a)\le C_\varepsilon
                   \frac{\Pr(a;\mathcal A_{2r})}{b_r}
                 =: C_\varepsilon \alpha_r(a),\qquad
                 \sum_a\alpha_r(a)\le C.                            \tag{4}
$$
$C_*$ 足够大，半径小而需补层时常数可依赖门槛。双镜长段稿 (5) 给
$$
                  |\omega_r(a)|\le C S_{s_j} x_j(a),\quad j\ge i .
                                                                    \tag{5}
$$
具体取一张比 $s_j$ 大固定倍的双镜传递面。在此前用条件收缩，因第一镜面关于第二镜反射若有一格差，可先传至完全包住其两张反射像的面，再投奇部。此时范数仍至多 $\|\Pi_jF_a\|_2$。双镜首项系数上盖为该范数除以相应 $k$。这也说明两套面不必同半径。

迭代 (3)，$j=i+2n$，用 (4)–(5) 得
$$
       |\omega_r(a)|/S_r
           \le C_\varepsilon B^n
                        [\mu_r(a)+\varepsilon^n\alpha_r(a)]
                  \qquad(n\ge0),                                   \tag{6}
$$
$B>1$ 固定，独立于 $\varepsilon$，可由 $D^{2K}$ 放大取得。取 $\varepsilon<B^{-1}$ 后立得绝对连续性。对 $\mu_r(a)>0$，让 $n$ 为使 $\varepsilon^n\alpha_r(a)\le\mu_r(a)$ 的最小非负整数。故任意 $\theta>0$，令 $\varepsilon$ 足够小后均有
$$
       |Z_r(a)|/S_r
               \le C_\theta\left[1+
                          \left(\frac{\alpha_r(a)}{\mu_r(a)}
                          \right)^\theta\right].
                                                                    \tag{7}
$$
取 $\theta=1/p$ 即得 (1) 上盖。两份表各自相容，故是鞅；下盖由一枚色标对一次范数已达到。对二幂列的上包络用充分大的 $p$ 和 Markov、Borel–Cantelli 即可。

## 无界波动不是少数图案的贡献

取任意固定内盒事件 $A$，$\mu(A)>0$。由 (7) 和自由外端稿 (3) 在固定盒上的极限，
$$
       \limsup_r E_\mu[\mathbf1_A |Z_r/S_r|^p]
                      \le C_p \mu(A) .                             \tag{8}
$$
因为 $\sum_{a\subset A}\alpha_r(a)=\Pr(A;\mathcal A_{2r})/b_r$，条件化后趋 $\mu(A)$，剩下的双臂率比有统一上盖。

取一枚色标稿截断的 $W_r$，支在半径 $c r$ 到 $r$ 的环中，截断高度固定，则
$$
       \omega_r(\mathbf1_A W_r)=\mu(A)\omega_r(W_r)+o_A(S_r).
                                                                    \tag{9}
$$
把 $h w_A-\mu(A)h$ 条件到色标内侧隔开的 $c' r$ 面。此量热偶极为零，由键镜稿 (1) 上确界 $O_A(b_r r^{-\gamma})$。色标只读类型，乘后取第二镜奇，再用双镜首项上盖，至多 $C_A S_r r^{-\gamma}$。这里替换不改变更外端配对，所以确为相同 $\ell$。取固定小盒时只读类型亦可用同一证明。

(9) 和色标下盖给
$\liminf_r E_\mu[|Z_r|/S_r\mid A]\ge c_0>0$，常数不依赖 $A$。由鞅，条件均值除 $S_r$ 趋零，所以正、负部各有统一条件一次下盖。按 (8) 的二阶上盖，两种超阈事件的条件概率下极限均有统一正下盖。每个沿 $r_j$ 无穷多次的事件因此给定任意固定内盒时条件概率至少 $c_1>0$。扩大内盒，条件概率趋该事件指标，证 (2)。
