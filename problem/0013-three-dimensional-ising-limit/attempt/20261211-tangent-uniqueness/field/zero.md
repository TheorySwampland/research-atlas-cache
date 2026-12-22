# 从固定排名零点到单窗的尺度选择

设 $f$ 为固定非零非负光滑紧支函数，$Y_R=\sum_x f(x/R)\sigma_x$，保持**未归一化**。以 $y_j(R)>0$ 依次记 $E e^{zY_R}$ 正虚轴上按模递增的零点高度，计重数。沿用[正场稿](positive-field.md)的 $u_R,v_R,b_R,B_R,J_R,w_R$。以下结果直接比较真实原格窗口；除最后一节明确使用的严格指数外，只需子列稿的全宽二点界、有限图反泡下界及正场稿。

## 下层宽度定价任意排名

存在 $s_0,c,C>0$，使 $R\ge s_0$、整数 $1\le j\le (R/s_0)^3$ 时，取 $s=Rj^{-1/3}$ 有
$$
 \boxed{\qquad
 c b_s w_s^{-1/4}\le y_j(R)\le C b_s w_s^{1/2}.
 \qquad}                                                        \tag{1}
$$
控制量只在内宽 $s$ 读出。即使未控制 $w_R$，只要 $w_s$ 有上界，原大窗第 $j$ 个零点仍与 $b_s$ 同阶。特别地，对 $w_R$ 有共同上界的一列，任意场极限在该正窗上都无 Lee–Yang 乘积中的额外高斯二次项，并有无穷多个有限零点。

以下写 $L_R(h)=\log E e^{hY_R}$。正源的 [Lee–Yang 定理](https://www.unige.ch/~velenik/smbook/Ising_Model.pdf)先用于有限自由图，再固定有限支撑耗尽，矩母函数局部一致收敛，Hurwitz 定理保留非消失域。对每个固定格宽，$Y_R$ 有界、关于零对称，偶整函数的一阶 Hadamard 乘积给
$$
 L_R(h)=\sum_j \log(1+h^2/y_j(R)^2),\qquad
 T_R(h)=\tfrac12 h L_R'(h)=\sum_j\frac{h^2}{h^2+y_j(R)^2}.         \tag{2}
$$
在第一式中 $h$ 取实。零点求和有限时矩母函数为多项式，与 $Y_R$ 非退化不相容。写 $N_R(h)=\#\{j:y_j(R)\le h\}$。按 $y_j\le h$ 拆开 $T_R(v)$，对余项逐项比较，有
$$
 T_R(v)-2(v/h)^2 T_R(h)\le N_R(h)\le 2T_R(h)
 \qquad(0<v\le h).                                               \tag{3}
$$
这是[热力学计数稿][thermo]中 Stieltjes 估计在有限磁窗上的形式。

先把 $f$ 乘常数，使 $\|f\|_\infty\le1$。GKS 给 $L_R'(h)\le C_f R^3 m(h)$，因此
$$
 T_R(t b_s)\le C_f(R/s)^3[w_s^{1/3}t^{4/3}+t^{6/5}].             \tag{4}
$$
当 $R\ge s\ge s_0$ 时，也有
$$
                    T_R(b_s)\ge L_R(b_s)/2\ge c_f(R/s)^3.          \tag{5}
$$
第一步由凸性及 $L_R(0)=0$，第二步在 $f$ 的固定正平台内铺设 $\gtrsim_f (R/s)^3$ 枚不交立方，边长为 $s$ 的一个固定正比例。每块的磁化方差至少 $c_f s^3u_s$。对称性与指数二阶项给块对数配分以正常数下盖，块间由 FKG 从下相乘。取 $s_0$ 足够大允许取整。

以 $s=Rj^{-1/3}$ 在 (4) 取 $t=c w_s^{-1/4}$。因 $w_s\gtrsim1$，$c>0$ 足够小时 $N_R(tb_s)<j$。反向在 (3)–(5) 取 $v=b_s$，$h=C w_s^{1/2} b_s$，$C$ 足够大时扣项至多正项一半，故 $N_R(h)\ge c'(R/s)^3$。将这里的 $s$ 换成小固定倍数 $a s$ 使 $c'a^{-3}>1$，并相应提高 (1) 的 $s_0$。因 $b_{as}\asymp_a b_s$、$w_{as}\asymp_a w_s$，即得 (1)。

另有逐个真实场值的形式。若 $u_r\asymp S(h)=m(h)/h$，则对 $R\ge C r$、
$$
                c (R/r)^3\le N_R(h)\le C R^3 h m(h).              \tag{6}
$$
上界由 (3) 及 GKS。取大固定 $A$ 使 $u_{Ar}/S(h)$ 足够大，则 $b_{Ar}\le h$（见[配准证明](crossover.md)）。在 (3) 取 $v=b_{Ar}$，(5) 给正项，扣项至多 $C(R/(Ar))^3 S(h)/u_{Ar}$，故得下界。

## 用固定排名判定严格滑动增长

定义 $Z_R=y_1(R)^{-4}/R^9$。有
$$
                    c J_R^3/B_R^2\le Z_R\le C J_R .               \tag{7}
$$
下界是 (1) 的 $j=1$，上界由 $y_1(R)^{-2}\le\sum y_j(R)^{-2}=\operatorname{Var}Y_R/2\lesssim R^3u_R$。结合[跨尺度平方泡](../core/response.md)，以下两项等价：

* $\sup_R w_R<\infty$。
* 存在某个 $A>1$，有 $\liminf_{R\to\infty} y_1(R)/y_1(AR)>A^{9/4}$。

第一项给出 $Z_R\asymp J_R$，且 $J_t/J_r\gtrsim (t/r)^\delta$ 有某个 $\delta>0$，故选足够大的 $A$ 即可。反向由第二项有 $Z_{AR}\ge A^\epsilon Z_R$ 于充分大的 $R$，其中 $\epsilon>0$。为避免对非嵌套窗口的固定比例比较作要求，直接用 $A$ 进壳层。固定充分大 $R_0$，对任一 $R\ge R_0$ 取 $s_i=R A^{-i}$，直到最后一个 $s_i\ge R_0$ 为止。原格壳和与 (7) 给
$$
 B_R\le B_{A R_0}+C_A\sum_i J_{s_i}
 \le B_{A R_0}+C_A B_R^{2/3}Z_R^{1/3}\sum_i A^{-i\epsilon/3}.
$$
若首项超过左边一半，则 $B_R$ 有界。子列稿中 $J_R\gtrsim R^{2\epsilon_0}$ 保证该情况只在有界首段出现；也可以选 $R_0$ 使 $Y_R$ 在正平台内有共同的正权重，(7) 下界在 $[R_0,A R_0]$ 远离零，然后用迭代使 $Z_R\to\infty$，同样排除。于是 $B_R\lesssim Z_R\lesssim J_R$。

同一充要条件对 (1) 的**每个固定排名** $j$ 也成立，阈值仍是 $A^{9/4}$。确实 (7) 只改常数。若改测单个固定偶阶 $2k\ge4$ 的正量 $C_{2k}(R)=(-1)^{k-1}\kappa_{2k}(Y_R)$，则第二项换成 $\liminf C_{2k}(AR)/C_{2k}(R)>A^{9k/2}$。这是因为
$$
 C_{2k}(R)=(2k)!\,k^{-1}\sum_j y_j(R)^{-2k},
$$
从而 $C_{2k}(R)^{2/k}/R^9$ 同样满足 (7)。以上各判据只需一枚固定窗、一个固定排名或一个固定阶次。由[跨尺度平方泡](../core/response.md)，它们同时等价于存在 $\gamma<1/3$ 使任意两小场 $0<h\le H$ 都有 $m(H)/m(h)\le C(H/h)^\gamma$。[后续的平方泡稿](../higher/bootstrap.md)给出了这组等价条件的候选证明。

## 某一个倍率有极限时

采用子列稿的严格下界 $J_R\gtrsim R^{2\epsilon_0}$。任取 $A>1$，上列任一观测的倍比若沿**全部实半径**有极限，就必越过相应严格阈值。确实，否则相应 $Z_{AR}\le A^\varepsilon Z_R$ 对任意 $\varepsilon>0$ 在充分晚的实宽成立。$Z$ 在任意固定首段有上界，由 $Z_R\lesssim J_R$ 即可。迭代给 $Z_R\lesssim_\varepsilon R^\varepsilon$，沿前段的 $A$ 进壳求和给 $B_R\lesssim_\varepsilon 1+B_R^{2/3}R^{\varepsilon/3}$，与 $B_R\ge cR^{2\epsilon_0}$ 矛盾。无穷大极限也不可能，因为迭代将违反 $J_R\lesssim R$。证明没有将原先的好二幂半径直接当成 $A$ 进半径。

## 好半径的一致零点尾

若 $w_R\le K$，在 (4) 中取 $s=R$，则 $N_R(tb_R)\le C_{f,K}t^{4/3}$ 对 $t\ge1$。这给
$$
 \frac{b_R^2}{y_j(R)^2}\le C_{f,K}j^{-3/2},\qquad
 \sum_{j>n}\frac{b_R^2}{y_j(R)^2}\lesssim_{f,K} n^{-1/2}.           \tag{8}
$$
小 $t$ 部分用共同方差界补足。也可从 (4) 得到 $L_R(t b_R)\le C_{f,K}(1+t^{4/3})$。任一这类半径的场极限在 $f$ 上的整函数保留 (8) 的全部零点乘积；二次系数没有留在逃向无穷的零点中。

在同一列还可得 $y_j(R)/b_R\le C_{f,K}j$，这里先固定 $j$ 再令 $R$ 充分大。确实 $b_s/b_R\le C(R/s)^{5/2}$，故任取足够大的固定 $v$，在 (5) 取 $s=R(C/v)^{2/5}$ 并利用 $T_R$ 递增，得 $T_R(v b_R)\gtrsim_f v^{6/5}$。在 (3) 比较 $v b_R$ 与 $t b_R$，$v=\varepsilon t^{5/6}$，由 (4) 取足够小的固定 $\varepsilon$ 得 $N_R(t b_R)\ge c_{f,K}t$。因而任一极限的第 $j$ 个正虚零点高度在 $c_{f,K}j^{3/4}$ 与 $C_{f,K}j$ 之间。把 $b_R$ 换为题面的高斯参考窗方差规范，只需固定倍数比较。若需要非紧支的非负 Schwartz 测试，(4) 使用 $\sum f(x/R)\lesssim_f R^3$，(5) 保留内平台即可。其乘积还可先以非负紧支窗截断，再由固定格宽的绝对可和性传回。

[thermo]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/thermodynamic-zero-count.md
