# 从去掉场簇后的反泡图到临界等温线

在与[非高斯子列稿](../../20261211-critical-magnetic-path/ATTEMPT.md)相同的原格上，写 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$G(x)=\langle\sigma_0\sigma_x\rangle_0$，并记
$$
 u_R=\sum_{Q_R}G,\quad v_R=u_R/R^3,\quad b_R=(R^3u_R)^{-1/2},
 \quad B_R=\sum_{Q_R}G^2,\quad J_R=u_R^2/R^3,\quad w_R=B_R/J_R.
$$
磁场是指数中的无量纲场。温度始终精确临界。$m(h)$ 与 $P(h)$ 分别是全空间齐次磁化及其从零起算的每站压力。只用原格磁量，$R\ge1$ 且 $t>0$ 时有
$$
 \boxed{\quad
  m(t b_R)\le C\sqrt{v_R}\,[w_R^{1/3}t^{1/3}+t^{1/5}],
  \qquad c\sqrt{v_R}\le m(b_R). \quad}                              \tag{1}
$$
从而 $c\le R^3 P(b_R)\le Cw_R^{1/3}$。这让平方泡相对受控的每一列半径都有一致有界、非退化的真实均匀场响应。这些半径包括子列稿取出四阶缺口的正下密度二幂集合。本节不调用 $w_R$ 的全尺度上界。后续的[平方泡稿](../higher/bootstrap.md)以 (1) 为输入，若该推导成立，(1) 便在全尺度上无须 $w_R$ 的损失。

相应小图复算见 [check.py](check.py)，可用 `uv run python -B check.py`。以 $e^h=2$ 和整数场权计算，分别在自旋侧与电流侧作有理数枚举，四标和二标计数先除回 $h^4,h^2$。程序不验证无限格推理。

核心是将[两份有场电流的四标分量][four]按**其余接场分量**重组，使有限图反泡图在一个随机零场余域中可用。下文只需子列稿的[有限图定理](../../20261211-critical-magnetic-path/paper/fourth.tex)及[全宽二点比较](../../20261211-critical-magnetic-path/paper/scale.tex)。另列出采用进一步尺度输入的严格指数推论。英文章节见[磁化稿](../paper/magnetization.tex)，其中 $J_R=R^3q(R)^2$、$q(R)=G(\lfloor R\rfloor e_1)$，分别与本文的 $J_R,v_R$ 只差固定倍数。

## 有限图的场响应不等式

有限零场自由铁磁 Ising 图上取 $f\ge0$，$Y=\sum_i f_i\sigma_i$。在外场 $hf$ 中记 $M(h)=\langle Y\rangle_{hf}$，$M'(h)=\operatorname{Var}_{hf}Y$，$\Gamma_h$ 是该场的截断协方差矩阵，$G=\Gamma_0$。任取非负站权 $a$，有
$$
 \boxed{\quad
 [M(h)-hM'(h)]\sum_{i,j}a_i a_jG(i,j)\Gamma_h(i,j)
 \ \ge\ \frac{h^3}{27}
 \left[\sum_i a_i((\Gamma_h f)_i)^2\right]^2 .\quad}               \tag{2}
$$

加一枚自由鬼站，同各物理站的边强为 $hf_i$。取两份独立的无源整数电流，电流的边权为 $J_e^{n_e}/n_e!$，这里 $J_e$ 含逆温。把鬼边的每个单位看成物理端的一个标，移走鬼站与鬼边。在两色物理并图中，孤点也算分量。各分量内每色标数均为偶数，因为在该分量上求和物理顶点的奇偶约束，各物理边贡献两次。记 $N_{2k}$ 为恰有 $2k$ 个标的物理分量数。揭出全部有标物理分量后，剩下的诱导子图记为 $D$，其零场协方差 $G_D$ 在删点处补零。$Y_D$ 限制在 $D$ 上。三个等式为
$$
 E\sum_{k\ge1} k N_{2k}=h M(h),\qquad
 E N_2=h^2 M'(h),\qquad
 E N_4=\frac{h^4}{6}E[-\kappa_{4,D}(Y_D)] .                         \tag{3}
$$
旧稿的逐四标计数采用固定四端全连分量及其外域配分。这里改为先固定**除所计分量外**的每个有标分量及两色记录。三个式子中 $D$ 的参考分布都是未加偏置的原两份无源电流所给的余域。

第一式是两份配分的对数关于 $\log h$ 的导数除以二。另有逐站等式
$$
                              E G_D(i,j)=\Gamma_h(i,j).             \tag{4}
$$
在第一份电流中插入 $ij$ 源，两份仍按原无源配分归一。只保留含 $i,j$ 的并分量不接鬼的记录，则先揭鬼分量得到左侧。接鬼部分可从 $j$ 到鬼沿一条由总整数决定的路径切换可辨单位，准确给 $\langle\sigma_i\rangle_{hf}\langle\sigma_j\rangle_{hf}$。反向两色分别有 $i$ 至鬼及 $j$ 至鬼的路径。若 $i=j$，把指定顶点视作根，同样成立。

求 $E N_{2k}$ 时，给被计分量的标全编号，最后除以 $(2k)!$。留下余下所有有标分量的记录，跨至其余部分的两色边均为零。现在未揭部分包括被计分量。把在这部分抽两份无源、无标电流作为参考，正好得到上述 $D$ 的分布和 $Z_D^2$ 的归一。替换其内部权时，指定 $2k$ 个有序端点、因子 $h^{2k}\prod f_i$ 和标的分色。每种分色的内部权为相应两色源权除以 $Z_D^2$，要求所有端点在同一物理分量。编号与阶乘给回原鬼边重数权，即使若干标落在同站也成立。各色偶数的 $2^{2k-1}$ 种分配有相同的全连权，因为在全连事件上可以按总整数图选择路径，交换任意两端的源色。形式标重合时使用空路径。$k=1$ 的全连权为 $G_D(i,j)$，乘 $2/2!$ 并应用 (4)。$k=2$ 的全连权为 $-\kappa_{4,D}(i,j,k,l)/2$，这是零场四点换源式。乘 $8/4!$ 后得 (3) 的末式。

由 (3)，$M-hM'\ge h^3 E[-\kappa_{4,D}]/3$。逐域使用有限图反泡下界
$$
 \sum_i a_i ((G_D f)_i)^2
 \le 3\sqrt{(-\kappa_{4,D}(Y_D))\sum_{i,j}a_i a_j G_D(i,j)^2}.
$$
退化余域两侧为零。左侧取平均后用 Jensen 和 (4) 从下估计，右侧用 Cauchy–Schwarz 及 $0\le G_D(i,j)\le G(i,j)$。平方后即得 (2)。算式只在原零场余域中调用反泡图，没有给带场四阶累积量预设符号。

## 一次截断付清任意宽源

在原格无限自由态取有限支撑 $0\le f\le1$、$S=\sum f_i>0$，置 $m_f=M/S$、$\chi_f=m_f'$。可先固定 $f,h$ 自由耗尽。取 $a=f$，在 $\sum_i f_i((\Gamma_h f)_i)^2$ 再用一次 Jensen。按位移宽度 $L\ge1$ 拆开分母，用 (4) 给出的 $\Gamma_h\le G$ 及 $\sup_{|z|_\infty>L}G(z)\le C v_L$，有
$$
 m_f(h)-h\chi_f(h)\ \ge \frac{c h^3\chi_f(h)^4}{B_L+v_L\chi_f(h)}.                         \tag{5}
$$
这个估计与支撑的直径和站数无关。$L\ge R$ 时，滑动红外比较 $u_L/u_R\le C(L/R)^2$ 给 $v_L\le C v_R R/L$。据此对 $Q_L\setminus Q_R$ 的二幂壳求和得
$$
 B_L\le B_R+C J_R L/R.
$$
在 (5) 取 $L=R\max(1,\sqrt{\chi_f(h)/u_R})$。因 $B_R\ge c J_R$，分母至多 $C J_R(w_R+\sqrt{\chi_f(h)/u_R})$。写 $\mu(t)=m_f(t b_R)/\sqrt{v_R}$，则 $\mu'(t)=\chi_f(t b_R)/u_R$，从而
$$
 \mu(t)\ge c\, t^3\frac{\mu'(t)^4}{w_R+\sqrt{\mu'(t)}}.
$$
按分母中较大的项拆分，得到
$$
 \mu'(t)\le C[(w_R\mu(t))^{1/4}t^{-3/4}+\mu(t)^{2/7}t^{-6/7}].
$$
固定终点 $t$，将更早的 $\mu$ 统一由 $\mu(t)$ 上盖，积分即得 (1) 的上界。这个推导适用于每个 $m_f$。令 $f$ 是不断扩大的立方指示，磁化均值趋于 $m$。具体地，体内距盒边至少 $n$ 的点由同点 $Q_n$ 外场和全格外场的响应夹住，固定 $n$ 时边缘体积分数消失，再令 $n\to\infty$。正场的无限态也可由外场截断单调取极限，唯一性由[任意实场边界影响比较][DSS]及临界零场磁化为零给出。

(1) 的下界直接取 $f=\mathbf1_{Q_R}$，$Y=\sum_{Q_R}\sigma_i$。有 $E_0Y^2\asymp R^3u_R$，由就近内盒、非负性及固定倍数的磁化率比较得到。翻号对称给 $E_0 e^{b_RY}\ge 1+b_R^2E_0Y^2/2$，故
$$
 |Q_R| P(b_R)\ge\log E_0 e^{b_RY}\ge c.
$$
第一步平铺不交平移盒，用 FKG 逐项乘积下盖，再取每站压力极限。也可直接对齐次正场磁化与各有限窗磁化的比较积分。用 $P(h)\le h m(h)$ 即得结论。

## 全小场的指数与标度读数

(5) 也可直接给幂界。若 $u_L\le C L^p$，$3/2<p\le2$，则 $B_L\le C L^{2p-3}$，$v_L\le C L^{p-3}$。取 $L=\max(1,\chi_f^{1/p})$ 得
$$
 m_f\ge c h^3\frac{\chi_f^4}{1+\chi_f^{2-3/p}}.
$$
因此当 $0<h\le1$，
$$
 m(h)\le C h^{(3-p)/(3+p)} .                                      \tag{6}
$$
确实 $\chi_f\le 1+C (m_f/h^3)^{p/(2p+3)}$，积分后用先前同样的单调性吸收。取 $p=2$ 即 $m(h)\le C h^{1/5}$。若采用[严格磁化率上界](../rigidity/upper.md)或[旧推导][upper]，可取某个 $p<2$。下界方向，若 $u_R\ge c R^s$，则对 $0<h\le1$ 有 $m(h)\ge c h^{(3-s)/(3+s)}$。取 $R$ 为 $h^{-2/(3+s)}$ 的足够大固定倍数，令 $b_R\le h$，再用 (1)。由子列稿可以取某个 $s>3/2$。故采用这两项输入后，若用 $m(h)=h^{1/\delta+o(1)}$ 定义指数且该指数存在，则 $3<\delta<5$。

不必假定指数存在也有准确的端点。记 $p^*=\limsup_{R\to\infty}\log u_R/\log R$。采用 $3/2<p^*\le2$，则
$$
 \liminf_{h\downarrow0}\frac{\log m(h)}{\log h}
      =\frac{3-p^*}{3+p^*}.                                         \tag{7}
$$
上式左边的下界用 (6) 中任意 $p>p^*$ 再下移，$p^*=2$ 时直接取 $2$。反向沿达到 $p^*$ 的半径在 (1) 使用 $h=b_R$。当 $u_R=R^{p+o(1)}$ 时，两端指数都确定，由上下界得 $m(h)=h^{(3-p)/(3+p)+o(1)}$。

若 $w_R$ 一致有界，则对所有大 $R$ 有
$$
 m(b_R)\asymp \sqrt{v_R},\qquad
 P(b_R)\asymp R^{-3},\qquad
 \sum_y\Gamma_{b_R}(0,y)\asymp u_R .                              \tag{8}
$$
末式上界可由 (3) 给出的 $M'\le M/h$ 及截断相关非负性，先限制有限体源的内层位移再传到齐次场；下界用 $\Gamma_h(0,y)\ge G(y)-m(h)^2$ 并只保留 $Q_{cR}$，$c$ 足够小。这里使用 $v_{cR}/v_R\ge c'/c$，逐站二点比较及 $u_{cR}\gtrsim_c u_R$。同一结论逐尺度成立，只须该尺度 $w_R$ 有固定上限。

如果方差归一二点已有唯一非零切线，二点核齐次且原盒的 $u_R$ 正则变化（这一蕴涵也可直接用伸缩恒等式、紧性与 $G$ 的内外壳比较）。其指数由子列稿在 $3/2$ 以上，故 $w_R$ 有界，(8) 成立。但 (8) 的双边比较仍允许不同固定倍率的磁化比振荡，未直接给出二点唯一性。

[four]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/magnetic-vertex-accumulation.md
[upper]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md
[DSS]: https://arxiv.org/abs/2107.09243
