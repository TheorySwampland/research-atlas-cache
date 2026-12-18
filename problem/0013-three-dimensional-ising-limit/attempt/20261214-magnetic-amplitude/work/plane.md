# 两个边际方向时一条纯幂子列足够

这里的平面是边际参数空间，原模型仍在三维。沿用[有限阶归约](jet.md)与[方向稿](tangent.md)的候选前件。**若 $\dim E\le2$，则 $A_R=R^\Delta Z_R$ 在扩充非负实轴上必有极限。** 对一枚固定非零非负 Schwartz 窗，只要存在一列 $R_i\to\infty$ 和某个实 $\gamma$ 使
$$
             0<c\le R_i^\gamma\|M_{R_i}(p)\|_2\le C<\infty ,       \tag{1}
$$
就有 $\gamma=\Delta$ 且纯幂在所有实格距上成立。特别，不要求该列已经弱收敛。反过来，若在某纯幂单位有一条非零弱极限列，Ising I 的换单位或紧性与四阶矩界给 (1)。这里不限定低于三的偶标量数量。前次[单重展开 (8)][old]在重数一还给出更具体的渐近式。

## 一般维数的任意阶中心近似

只考虑慢支，记 $r_j=|x_j|\sim b j^{-\kappa}$，$u=\lim x_j/r_j$。对每个整数 $N\ge2$，有相容的一组多项式 $F_N:E\to E$，一次项为恒等，使
$$
              x_{j+1}=F_N(x_j)+O_N(r_j^{N+1}).                     \tag{2}
$$
确实在 $V$ 中按次解图 $z_N(x)=O(|x|^2)$，令
$$
 \begin{aligned}
  F_N(x)&=[\Pi T(x+z_N(x))]_{\le N},\\
  (I-\Pi)T(x+z_N(x))-z_N(F_N(x))&=O_N(|x|^{N+1}).
 \end{aligned}
$$
每次未知项只乘 $DT(0)|_V-I$，有界可逆。相减后对实际 $z_j^*=(I-\Pi)q_j-z_N(x_j)$ 有
$$
 z_{j+1}^*=DT(0)|_V z_j^*+o(1)\|z_j^*\|+O_N(r_j^{N+1}).
$$
稳定向前、膨胀向后展开，取 $\gamma<\lambda<1$，如[逐点跟踪 (8)](jet.md)以 $\lambda^{|i-j|}$ 加权取上确界，吸收小系数。得
$$
     \|z_j^*\|\le C_N\left(\lambda^j+
                     \sup_{i\ge0}\lambda^{|i-j|}r_i^{N+1}\right)
                 =O_N(r_j^{N+1}).
$$
末步对 $i\ge j/2$ 和其余分别估计。这就给 (2)。记 $F$ 为各 $F_N$ 的形式极限。若 $F$ 恒等，形式图必解 (4) 的双曲静止方程，故等于 $\psi$ 的展开，实解析 $f$ 就恒为零，与慢支矛盾。因此 $F$ 与恒等不同。不要求形式图收敛。

## 平面上的过线方向

现设 $\dim E=2$，坐标取 $x=(s,y)$，第一轴正向为 $u$。实际轨道有 $s_j\sim b j^{-\kappa}>0$，$y_j=o(s_j)$。取任一在正侧有收敛分数幂展开的实函数 $\gamma(s)=O(s)$。下面证明，对每个充分大的整数 $M$，两条曲线
$$
                     y=\gamma(s)\pm s^M                             \tag{3}
$$
各自至多被实际轨道穿过有限次。这里的穿过按相邻时刻的两侧符号计，包括落在曲线上。


把输入写成 $y=\gamma(s)+s z$，定义
$$
 \begin{aligned}
 A(s,z)&=F_1(s,\gamma(s)+s z)-s,\\
 D(s,z)&=F_2(s,\gamma(s)+s z)-\gamma(s+A(s,z))-s z .
 \end{aligned}                                                       \tag{4}
$$
此处 $F_1,F_2$ 为**形式映射的分量**。若分母公倍数为 $q$，两式可在 $\mathbb R[[s^{1/q},z]]$ 中展开，因为 $A=O(s^2)$，可对 $1+A/s$ 展开任意分数次幂。$D=O(s^2)$，两式不会同时为零。最后一项可从坐标逆换元得到，也可看 $F-I$ 的首个非零齐次式，在 $y/s=\lim\gamma(s)/s+z$ 上不能各处为零。

取一侧 $\varepsilon=\pm1$，记 $\gamma_\varepsilon(s)=\gamma(s)+\varepsilon s^M$。在 (3) 上推进一步，再减去推进后第一坐标对应的 $\gamma_\varepsilon$，得到
$$
 D(s,\varepsilon s^{M-1})-
     \varepsilon\big[(s+A(s,\varepsilon s^{M-1}))^M-s^M\big].       \tag{5}
$$
若 $A$ 非零，设其最低 $z$ 次数为 $k$，该系数的首项为 $\alpha s^a$。$M$ 充分大时，(5) 第二部分含负号的首项为
$$
                   -M\alpha\varepsilon^{k+1}
                                  s^{a+(k+1)(M-1)} .
$$
若 $D$ 非零，相应首项为 $\beta\varepsilon^h s^{d+h(M-1)}$，用 $h,\beta,d$ 表同样的三个量。更高 $z$ 次不会干扰，因所有 $s$ 阶均非负。若两个次数不恒相同，则至多在一个 $M$ 相同。若恒相同，系数中一项随 $M$ 线性增长，另一项固定。故所有充分大 $M$ 上，(5) 有有限的非零首项。即使 $\gamma$ 本身是一条形式不变曲线，这个结论仍成立。

固定这样一个 $M$，对每一侧取 $N$ 大于 (5) 的首项次数。将 $F$ 截到 $F_N$ 后在真实曲线 (3) 上计算，展开至该次不变，因 $\gamma_\varepsilon'$ 有界。对固定小 $s>0$，函数
$$
          y\longmapsto (F_N)_2(s,y)-
                      \gamma_\varepsilon((F_N)_1(s,y))
$$
在 $|y|\le C_\gamma s$ 上导数为 $1+o(1)>0$，$C_\gamma$ 选到包含实际点和曲线。现在若 (5) 首项为正，实际点在曲线上或上方时，下一点必在严格上方。因为 (2) 的误差经有界斜率传递只付 $O(s^{N+1})$，小于曲线上已有的正余量。负号同理。因此充分晚时相对每条边界都只可能向一个方向过线，得所称结论。全程不需要 $s_j$ 逐步递减。


## 只对磁增益判号

设 $P(s,y)$ 是[有限阶归约 (2)](jet.md)的非零多项式。$s>0$ 充分小、$|y|\le s$ 的实零点在有限多张 $y=\gamma(s)$ 上，每张有收敛分数幂展开且 $\gamma(s)=O(s)$。这是[平面曲线 Puiseux 定理][puiseux]的简单情形。也可先在 $\mathbb C(s)$ 中取关于 $y$ 的无重因子部分。缩小去心圆盘，最高次系数及判别式在盘上无零点或极点。根可沿路径解析延拓，绕零有限次后的置换为恒等。换 $s=t^q$ 后各根单值，系数的多项式增长给根至多极点，故有收敛 Laurent 展开。对正实轴只保留实根，在所取锥内有聚点的只可能是所述分支。只依赖 $s$ 的非零因子在这一小段恒定号。

取 $M>1/\kappa$ 足够大，使所有分支的两侧 (3) 都满足上节结论。若实际点最终留在任一对边界之间，则 $|P(s_j,y_j)|\le C s_j^M$ 可和。若不然，因每条边界最终固定侧别，点最终远离全部窄带且在每个零点分支上固定侧别。不同分支在足够小段上不交。在同一连通区域中 $P$ 有固定符号，故有号和只有实数或正负无穷三种极限。在一维只用 $x_j/|x_j|\to u$ 即可断号。快支直接可和。

由[有限阶归约 (1)–(2)](jet.md)，$\log A_R$ 在扩充实轴上有极限，且 $\log A_R=o(\log R)$，后者只需倍率比。故 (1) 先迫 $\gamma=\Delta$，再迫极限有限。证明同时给出，在重数至多二时纯幂等价于 $\sum_j|P(x_j)|<\infty$。它还没有给出一条满足 (1) 的实际格距列。

[old]: ../../20261214-absolute-magnetization/work/tracepath.md
[puiseux]: https://www.cambridge.org/core/books/abs/singular-points-of-plane-curves/puiseux-theorem/430DD12CCBE2AE3C9729C7783E3BDDC3


## 可直接在双窗上取绝对值

若再用[原格一步 (4)–(5)](step.md)的候选前件，令 $D(R)=E M_R(p_1) M_R(p_2)$，其中两窗固定、分离、非零非负，则在 $\dim E\le2$ 时还得
$$
 \boxed{\displaystyle
   \text{纯幂}\quad\Longleftrightarrow\quad
   \sum_{j}\left|\log\frac{D(R_{j+1})}{D(R_j)}+2\Delta\log B\right|
                    <\infty.}                                      \tag{6}
$$
必要性需控制末端差。按[分离磁矩 (4)–(8)][moment]，参考双窗的
$$
  T_j=e^{-2\sum_{i<j}d_i}\nu_0 M_j(H)
$$
有正下界和可和的一步绝对差。实际 $D(R_j)$ 与 $\nu_0 M_j(H)$ 的比是一份固定正常数乘 $1+O(e^{-c j})$。这是该稿 (7) 再用[磁腿 (6)][leg]把 $l_{s_j}(V_j)$ 和增益乘积相消，因起始格宽、核及 $H$ 都固定。因此
$$
        \log\frac{D(R_{j+1})}{D(R_j)}+2\Delta\log B
                                 =2P(x_j)+e_j,\qquad\sum |e_j|<\infty .
$$
这里 $d_j-\Gamma(q_j)$、$\Gamma(q_j)-\Gamma(0)-P(x_j)$ 各自绝对可和，见[有限阶归约](jet.md)。这份带 $\ell^1$ 余项的公式本身适用于任意重数。对 (6) 用前节即可。

[moment]: ../../20261211-ising-c4-02-entropy/balance/moment.md
[leg]: ../../20261211-ising-c4-02-entropy/balance/leg.md
