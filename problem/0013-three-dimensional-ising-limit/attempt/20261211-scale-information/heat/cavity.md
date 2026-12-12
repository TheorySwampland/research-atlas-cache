# 任意正面场中空盒内热键的远端响应

ising-max-04（t180），Lacia。采用[弱环插入 (2)–(3)](insert.md)与[撤包 (1)–(4)](remove.md)，另用 t16v [双域正锥 (1)–(2)](../../20261211-tangent-uniqueness/thermal/cone.md)、[固定长环带的严格配对 (1)](../../20261211-tangent-uniqueness/thermal/strict.md)（176765b9）、[镜对乘积 (1)](../../20261211-tangent-uniqueness/field/cube/passage.md)（5b023a57），10 [空球相对投影 (1)](../../20261211-ising-c4-10-replica-coupling/tilt/cavity.md)（0ec5a40a）及所引候选输入。本页只在题定原格上运算。

## 结论

固定原点 $p=0$，最近邻热键 $\epsilon_p$ 已减去无场均值。$f$ 为非负有限支撑面场，空出 $B_R(p)$ 的开内部。令 $d_j=2^j R,\ A_j=f|_{\{d_j\le |z|_\infty<2d_j\}},\ O_j=\sum_{k\ge j} A_k$，$j\ge0$。写 $Q_j=Q(A_j),\ p_j^*=P(1,d_j),\ s_j=s_{O_j}(p)$。$g_t$ 下标是原格长度。存在统一常数使对所有充分大的整数 $R$，
$$
 \boxed{\qquad
       \ell_f(\epsilon_p)\asymp s_0\,\mathcal T,\qquad
                  \mathcal T=\sum_{j\ge0} p_j^* Q_j .
       \qquad}                                                      \tag{1}
$$
常数不依赖 $R$、外场、支撑大小、最大剂量。有限正硬钉可取极限。两端均为零的无场情形照用。对任一读 $B_r(p)$ 内且翻号偶的有界 $F$，$1\le r\le c_0 R$，还有同一尺度的上盖和有额外幂的余项，
$$
 \boxed{\begin{aligned}
     |\ell_f(F)|&\le C s_0\mathcal T\ E|F|/p_r,\\
     |\ell_f(F)-L(F)\ell_f(\epsilon_p)|
              &\le C s_0\mathcal T (r/R)^\gamma E|F|/p_r ,
               \qquad p_r=P(1,r).
 \end{aligned}}                                                     \tag{2}
$$
$E$ 和 $L$ 都是**原零场**的均值、热系数。这里的 $s_0$ 是整个外场在原点的磁梯度。与只用空球中的普通磁与偶响应乘积相比，$\mathcal T$ 对外圈的距离权是热臂，未放大到磁二点。

## 上盖与余项

由撤包 (4) 对热键先投到半宽 $d_j/8$ 的分隔面，
$$
 |\ell_{O_j}(\epsilon_p)-\ell_{O_{j+1}}(\epsilon_p)|
              \le C p_j^* s_j Q_j,\qquad
 |\ell_{O_j}(\epsilon_p)|\le C p_j^* s_j/g_{d_j}.                    \tag{3}
$$
后式只用撤包 (1) 首项。令 $u_j=g_{d_j}Q_j$。由球容量，$0\le u_j\le C$。由撤包 (1) 第三式和[全壁振幅 (3)](../bridge/plane.md)的外因子固定倍比较，
$$
                1\le s_{j+1}/s_j\le \exp(C u_j).
$$
$u_j$ 足够小时直接用相对损失，其余取固定常数。设 $k$ 是首个 $\sum_{j<k}u_j\ge1$ 的位置，若不存在则取无穷。到 $k$ 为止 $s_j\le C s_0$。把 (3) 首式加到 $k$ 之前。若 $k$ 有限，末项用 (3) 次式，因 $p_j^*/g_{d_j}$ 随 $j$ 至少按几何速率衰减到固定乘数，有
$$
               p_k^*/g_{d_k}\le C\sum_{j<k}p_j^* Q_j .
$$
若 $k$ 无穷，源本身有限，末项为零。这里的衰减用热臂准乘、热上幂及磁滑动幂。得到 (1) 上盖。

对 $F$ 或 $F-L(F)\epsilon_p$ 先扣常数，作同一求和。按热秩一 (1)–(2) 在第 $j$ 个分隔面的零场预测上盖分别为
$$
     C(p_j^*/p_r) E|F|,\qquad
     C(p_j^*/p_r)(r/d_j)^\gamma E|F| .
$$
分隔面的内侧在比较的两场下都无场。代入即为 (2)。

## 一处固定倍径内有量时的下盖

先证明对固定 $H<\infty,\ \eta>0$，有
$$
    g_R Q(f|_{B_{H R}})\ge\eta
       \quad\Longrightarrow\quad
        \ell_f(\epsilon_p)\ge c_{\eta,H}p_R s_0/g_R .               \tag{4}
$$
两份独立原样本为 $\sigma,\tau$，$\mathcal I F=(F(\sigma)-F(\tau))/\sqrt2$。在以 $p$ 为心的两副本格面 $\Sigma_j$ 上取外侧读数
$$
      Y_j=\lim_{o\to\infty}
        E\left[\left.
           \frac{W_f(\sigma) W_f(\tau)(\sigma_o-\tau_o)}
                       {\sqrt2\,G(0,o)}\right|\Sigma_j\right]_{--}.
$$
这里 $j$ 临时为热正锥稿的固定大倍率索引，$\Sigma_j$ 的半径 $r_j$ 选成充分小固定倍 $R$。下标指两域符号各取奇部。对内侧翻号偶的 $F$，$\mathcal I F$ 在这子空间内，故
$$
              E[(\mathcal I F)Y_j]=\ell_f(F).
$$
外侧读数在反向正锥。确实固定两份的域标后，$\sigma_o-\tau_o$ 在分歧域给正系数单符号，$W_f(\sigma)W_f(\tau)$ 在一致域给非负 Fourier 系数的指数，内外边仍用原格双份零场，先乘外配分因子再求和恰是锥的定义。先取有限宿主再自由耗尽，远点极限在固定有限面各原子上存在。

$\|Y_j\|_\infty\le C s_0/g_R$。给出两份面后，未取奇部的读数是单份密度与单份中心化远预测的交错乘积，两个共同远均值相消。单份密度由远近图样比上盖，单份中心化权对所有面测试的绝对值由空球投影 (1) 的原格形式上盖为 $C s_0/g_R$ 乘零场一次范数。对原子即可取上确界。

这份读数向内传一步后的二次范数至少为 $c_{\eta,H}s_0/g_R$。在 $r_{j-1}/4$ 附近高度取一枚正侧点 $v$，考察 $\sigma_v\sigma_{\theta v}$。由镜对乘积 (1) 和球内空域的普通响应比较，
$$
                  \ell_f(\sigma_v\sigma_{\theta v})
                        \ge c_{\eta,H} g_R s_0 .
$$
点对可在两枚分离小盒各自预测后再取 $\mathcal I$，得到留在 $r_{j-1}$ 内、上界 $C g_R^2$ 的测试，配对不变。这里镜对稿的局部半径常数可取足够大以覆盖 $B_{H R}$。从 $v$ 到 $p$ 的磁响应可用空球投影对单站小壳，或清洁 Harnack。

另一端取 $i=j-m$，将 $\mathcal I\epsilon_p$ 投到 $\Sigma_i$ 上。它在正向锥，因热键差在固定域标下是两种奇奇单项的正和。上确界至多 $C p_{r_i}$ 由热秩一，向外传一步的二次范数至少 $c p_{r_i}$。后一项用距 $p$ 固定大倍 $r_{i+1}$ 的两枚相隔磁点，以热分离 (1) 下盖热键配对，再将两点各自投到分离小壳使乘积范数至多 $C g_{r_{i+1}}^2$。这一步的常数独立于待选的 $m$。

两端各按所列上盖归一，使用固定长严格配对 (1) 选一次 $m$，得
$$
              \ell_f(\epsilon_p)\ge c_{\eta,H}
                          p_{r_i}\,s_0/g_R
                            \ge c'_{\eta,H}p_R s_0/g_R .
$$
充分大的 $R$ 保证两个格面索引都足够大。整个证明只对固定倍区间用严格配对，未把严格配对的小常数逐圈相乘。

## 小量各圈积到第一处有量的位置

回到二幂索引。以弱环插入 (3) 的 $L_0,t_0$，取首个
$$
       k:\quad g_{d_k} Q(O_k|_{B_{L_0 d_k}})>t_0 .
$$
若没有则 $k=\infty$，此处 $k$ 与上盖的停止位置无关。对 $j<k$，在 $O_{j+1}+t A_j,\ 0\le t\le1$ 逐个场站应用弱环插入 (3)，成立是因为 $O_j$ 仍空出真半径 $d_j$ 以内，且磁荷单调。得到
$$
   \ell_{O_j}(\epsilon_p)-\ell_{O_{j+1}}(\epsilon_p)
       \ge c p_j^* [Q(O_j)-Q(O_{j+1})] .                          \tag{5}
$$
若 $k<\infty$，用 (4) 得
$$
     \ell_{O_k}(\epsilon_p)\ge c p_k^* s_k/g_{d_k}
                 \ge c' s_0 \sum_{j\ge k-N}p_j^* Q_j              \tag{6}
$$
对任意事先固定的 $N$ 成立，常数可依赖 $N$，负索引省略。用到了球容量、固定倍比较和 $p_j^*/g_{d_j}$ 的几何衰减。

选择 $N$ 充分大但固定。对 $j+N\le k$，在撤掉中间其它源后用空球增量的下盖，
$$
 \begin{aligned}
      \sum_{i=j}^{j+N-1}[Q(O_i)-Q(O_{i+1})]
         &=Q(O_j)-Q(O_{j+N})\\
         &\ge Q(O_{j+N}+A_j)-Q(O_{j+N})
                    \ge c s_{j+N} Q_j\ge c s_0 Q_j .
 \end{aligned}
$$
具体地，令 $C=O_{j+N}$，增量为 $\ell_C(W_{A_j}-1)/E_C W_{A_j}$。分母有固定上盖。将 $W_{A_j}-1$ 投到半径为 $d_j$ 充分大固定倍的壳，预测一次范数至多 $C_1 g_{d_j} Q_j$，磁荷仍为 $Q_j$，见[小包预测 (3)](../../20261211-scale-rigidity/capacity/loss.md)。用空球相对投影 (1) 使分子至少为 $(1-C_2 2^{-\gamma N})s_{j+N} Q_j$。取 $N$ 足够大即可。乘 $p_j^*$ 后对 $j$ 求和，每个真实增量至多被计 $N$ 次，权在这些位置固定倍可比。用 (5) 及有需要时的 (6) 即得 (1) 下盖。对 $k=\infty$ 尾场恒零。此处没有把相接两环的磁荷增量直接下盖为被加一环的独算磁荷。

## 位置、单位和用途

若把一圈 $Q_j$ 换为 $Q(f|_{B_{2d_j}})$ 并对所有圈求和，至多改变固定倍数。这由次可加、单调和几何衰减立即得到。若球边恰有原子，指定一侧归属即可。实际切线上有无源邻域时，按热插入稿 (1) 和远磁荷传递，原格左端乘 $\lambda_R$ 并除以磁点的单位，右端则按相同规则换算。各圈 $p_j^*$ 只在比较意义下传递，可用热荷比代替。本稿不主张连续特定格列的热臂常数独立于子列。
