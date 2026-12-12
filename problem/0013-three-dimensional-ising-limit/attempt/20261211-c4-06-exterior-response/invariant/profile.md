# 单条切线上消失的倾斜与间距剖面

Lacia，ising-06，v1，2026-12-12 UTC。采用[逐切线位置概率与异号半核 (2)–(3)](ratio.md)、[单条向量 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md) 及其候选上游。下文的测度论等价不要求切线伸缩不变。在识别物理向量时使用[归心倾斜稿 (5)](tilt.md) 的逐切线多乘子图条件。对不变测度平均后的消失，须与本页较强的逐中心消失区分。

## 逐中心结论

固定实际切线 $X$，在正长度上记 $\tau_X$ 为 $Z_X$ 的平方推到位置概率 $p$ 的测度。取有限个 $p(g_j)$ 的无常数项多项式 $P$，其中 $g_j\in C_c^\infty(\mathbb R^\times)$ 实，变分剖面为 $c=\sum_j\partial_j P\,g_j$。对实光滑紧窗 $h$，置
$$
  \mathcal T_{X,h}(P)=
      \int\big[C(c,h)-p(c')p(yh)-P p(yh')\big]\,d\tau_X,\qquad
         C(f,g)=p(fg)-p(f)p(g).
$$
则以下两条等价。

* 对所有 $P,h$ 有 $\mathcal T_{X,h}(P)=0$。只取至多二次的 $P$ 也足够。
* $\tau_X$ 只在二原子上有质量。更精确地，存在正轴上的唯一正 Radon 测度 $\upsilon_X$，使
$$
    \boxed{\quad
        p=w\delta_{(1-w)r}+(1-w)\delta_{-wr},\qquad
        d\tau_X=d\upsilon_X(r)\frac{dw}{w(1-w)}
                \quad(r>0,\ 0<w<1) .
          \quad}                                                     \tag{1}
$$
此处允许零测度。

若成立，间距测度必有下述正则性，
$$
 \boxed{\quad
    d\upsilon_X(r)=\frac{L_X(\log r)}{r^2}\,dr,\qquad
   \sup_{X,\;|\Im z|\le a}|L_X(z)|\le C_a
                        \qquad (a<\pi/4).
 \quad}                                                              \tag{2}
$$
$L_X$ 在所示开条带全纯，实轴上非负。上确界只取满足 (1) 的切线。只要 $\tau_X\ne0$，每个非空开间距段都有正质量。单位搬运给 $L_{\sigma_s X}(z)=L_X(z+s)$。

## 两个读数确定支撑

下略 $X$。用到输入 $p(\{0\})=0$，$p(y)=0$，$\lambda^2=p(y^2)$，以及 $\tau\{\lambda>t\}\le C/t$。因此对 $a>0$，
$$
       \int p\{|y|\ge a\}\,d\tau
             \le \int\min(1,\lambda^2/a^2)d\tau\le C'/a .
$$
若 $P=p(g_1)p(g_2)$ 且 $g_1$ 离零紧支，$g_2$ 可放宽到普通光滑紧支。具体把 $g_2-g_2(0)$ 乘两端的光滑截断再加回 $g_2(0)$，截断导数至多 $C/|y|$。函数及其一阶导数一致有界且在 $y\ne0$ 点态收敛。由没有零位置原子及 $C p(\operatorname{supp}g_1)$ 的积分上盖可取极限。

令 $F(x,y,z)=h(x)g_1(y)g_2(z)$。将两个读数的消失式展开，有
$$
 \begin{aligned}
  0={}&\int d\tau \int \big[F(y,y,z)+F(z,y,z)\big]\,p(dy)p(dz)\\
      &-\int d\tau\int \big[2 F+x(\partial_x+\partial_y+\partial_z)F\big]\,
                                  p(dx)p(dy)p(dz).
 \end{aligned}                                                       \tag{3}
$$
交换两读数亦可。由此 (3) 对任意光滑紧支且在 $|y-z|\ge a>0$ 的 $F$ 都成立。确实用光滑分割使 $y,z$ 至少一者离零，再在各紧盒以张量和逼近到一阶，支撑用稍大盒的乘积窗，误差由上面的离零位置积分上盖控制。

取 $f$ 光滑紧支在 $\{(u,v):uv(u-v)\ne0\}$，并令
$$
       F(x,y,z)=\chi(x/R) f(x-y,x-z)
$$
其中 $\chi$ 光滑紧支且零附近为一。第一行两个同点项均为零。第二行的同时平移导数只作用于 $\chi$，乘 $x$ 后一致有界；在整个支撑上 $|y-z|\ge a$，故可送 $R\to\infty$。于是
$$
         \int d\tau\int f(x-y,x-z)\,p(dx)p(dy)p(dz)=0 .
$$
由可数紧穷尽，几乎每个 $p$ 的三个独立样本不可能互异。如果其支撑含三个点，取三个两两不交且各有正质量的开邻域即矛盾。由均值零、方差正，只剩异号两个位置，坐标如 (1)。这里尚未用权重分布。

## 两个读数也确定权重

记 $u=1-w,\ a=wu$，$\Delta_h=h(ur)-h(-wr)$。直接沿重权再归心的变化求导，间距保持不变，权重变化为 $a\Delta_h$。同时 $p(y h')=-a\partial_w\Delta_h$。故
$$
             \mathcal T_h(P)=\int a\,\partial_w(P\Delta_h)\,d\tau .   \tag{4}
$$
任意 $\Psi\in C_c^\infty((0,\infty)\times(0,1))$ 都可在此式中用作 $P$。关键是只需二次项。转为正负位置的绝对值 $x=ur,\ y=wr$，以 $a>0$ 除 $\Psi$，在该正象限内用固定离轴紧盒的 $g_1(x)g_2(-y)$ 的和逼近至一阶。乘回 $a$ 就是 $p(g_1)p(g_2)$，两剖面分别只支在正、负侧。该盒上 $\tau$ 有限，因为 $\lambda^2=xy$。再取 $h$ 在正位置范围为一，负位置范围为零，得到 $\int a\,\partial_w\Psi\,d\tau=0$。因此 $a\,d\tau=d\upsilon(r)dw$。例如取一份积分一的光滑内窗 $\gamma(w)$，以该窗积分定义 $d\upsilon$。任意紧支测试减去其 $w$ 积分乘 $\gamma$ 后，在 $w$ 上有紧支原函数，故差项为零，亦证唯一。

反之 (1) 代入 (4)，按 $w$ 分部只有端项。任一原多项式在两个权重端均趋零，故消失。被积式本来由 $C p(K)$ 支配，其中 $K$ 是读数共同离零紧集，从而分部合法。

## 异号半核给全纯剖面

令 $d\ell(s)$ 为 $r\,d\upsilon(r)$ 按 $s=\log r$ 的推前。此测度在任意长度一的实区间上有一致总量界。事实上将 (1) 限于 $1/4\le w\le3/4$，有 $\lambda\asymp r$，用长度尾即可。取异号测度
$$
       R(dx,dy)=\int p(dx)p(-dy)\,d\tau,\qquad x,y>0 .
$$
它正是 $d\upsilon(r)dw$ 在 $(x,y)=(ur,wr)$ 下的推前。先定义另一个实轴测度
$$
   H(\phi)=\int \sqrt{xy}\,
             k(\log x-\log y)\,
             \phi\!\left(\tfrac12\log(xy)\right)R(dx,dy),\qquad
             k(t)=\frac1{2\cosh(t/2)} .
$$
由 $k(\log x-\log y)=\sqrt{wu}$，有
$$
       H=\ell*\alpha,\qquad
       \alpha=\int_0^1 w(1-w)\,\delta_{\log\sqrt{w(1-w)}}\,dw .       \tag{5}
$$

取[比值稿 (3)、(5)](ratio.md) 的逐切线密度 $h_X,l_X$ 和向量读数 $V_\pm$。实对数坐标仍记 $t,s$。在 $\sqrt{xy}\,R$ 的核中，按自旋两半面分开，一项第一槽为 $h_X(t)dt$，另一项第二槽为 $l_X(s)ds$。内积第一槽反线性。于是对 $|\Im z|<\pi/4$ 可定义
$$
 \begin{aligned}
 H_z(\phi)={}&\int_{\mathbb R}
      \big\langle h_X(t+2\bar z),
        V_-[k(t+2z-\,\cdot\,)\,\phi((t+\,\cdot\,)/2)]\big\rangle\,dt\\
 &+\int_{\mathbb R}
      \big\langle V_+[\overline{k(\,\cdot\,-s-2z)\,\phi((\,\cdot\,+s)/2)}],
                       l_X(s+2z)\big\rangle\,ds .
 \end{aligned}                                                       \tag{6}
$$
实 $z$ 时分别换元第一坐标和第二坐标即得 $H_z(\phi)=\int \phi(v-z)H(dv)$。对 $|\Im z|\le a<\pi/4$，有
$$
                  |H_z(\phi)|\le C_a\sum_{j\in\mathbb Z}
                                   \sup_{[j,j+1]}|\phi| .
$$
确实 $h_X,l_X$ 在所需子带一致有界。对另一槽分成长度一的区间，每份 $V_\pm$ 的范数至多窗的上确界乘常数。在 $t,s$ 分片后，$k$ 的上界有 $e^{-|t-s+2\Re z|/2}$ 或相反位移，固定 $t+s$ 的区间后对差方向求和有统一上界。由此 (6) 绝对收敛并关于 $z$ 全纯，可由紧片逼近。原核等式可先在紧矩形对张量测试验证，再由此上盖与原正测度端的单调穷尽传到所用窗。

因此 $H$ 有全纯密度，在同一开条带的任意闭子带一致有界。具体取
$\phi_z(t)=\exp(-(t+z-v)^2-i\xi(t+z))$，则 $H_z(\phi_z)$ 在实 $z$ 上为与之无关的局部 Fourier 变换，在整个条带同值。取 $z=-i a'\operatorname{sgn}\xi$，$a<a'<\pi/4$，得到 $C_{a'}e^{-a'|\xi|}$ 上盖，一致于实中心 $v$。反演并除去高斯给所称密度。

## 初等卷积逆

再取正测度
$$
    \widetilde\alpha=\int_0^1\sqrt{t/(1-t)}\,
                               \delta_{\log 2+\frac12\log t}\,dt .
$$
则
$$
             \alpha*\widetilde\alpha
                     =\tfrac\pi4 e^{3s}\mathbf1_{\{s<0\}}\,ds .
$$
令 $v=4w(1-w)$，$\alpha$ 对应 $v\,dv/(8\sqrt{1-v})$ 和位置 $\tfrac12\log v-\log2$。两核卷积的位置是 $\tfrac12\log(vt)$。写 $r=vt$，乘积测度在 $r$ 上的密度为
$$
          \frac{\sqrt r}{8}\int_r^1
                      \frac{dv}{\sqrt{v-r}\sqrt{1-v}}
                         =\frac\pi8\sqrt r .
$$
即得。由 (5)，按分布有
$$
                \ell=\tfrac4\pi(3-\partial_s)(H*\widetilde\alpha).
$$
因 $\ell$ 在长度一的区间质量一致有界，上述有限卷积可以交换。$\widetilde\alpha$ 总质量有限，用 (6) 的全纯密度和子带 Cauchy 上盖，即得 $\ell$ 的全纯密度 $L_X$，证 (2)。最后沿单位搬运，$r$ 除以 $e^s$，原质量乘 $e^s$，故剖面恰平移 $s$。

## 物理读法

采用[倾斜稿 (5)](tilt.md) 的逐切线图前件，写 $D_q=(1+M^2/q^2)^{1/2}$，$U_q=\mathscr R(q)N_q$，
$$
        E_q=q U'_q-\frac{2M^2}{q^2+M^2}U_q,\qquad q\ne0 .
$$
若在这条切线上对每个 $q\ne0$ 及至多二次的 $P$ 都有
$$
                   \langle D_q\bar P Z,D_q\mathscr R(q)E_q\rangle=0,
$$
则 (1)–(2) 成立。解释时先在 $q$ 上取紧支磨光。对 $h_q(y)=e^{iqy}$，所写配对等于 $\mathcal T_{X,h_q}(P)$ 的分布读数，直接将倾斜稿 (4)–(5) 的动量一换成 $q$ 即得。在零点之外可逐测试积分，对关于 $q$ 的 Fourier 系数支在全轴的 $h$，仍须排除零点分布。

具体对 Schwartz 窗 $h$，$\mathcal T_{X,h}(P)$ 由
$C_P(\|h\|_\infty+\|y h\|_\infty+\|y h'\|_\infty)\int p(K)d\tau_X$ 控制，定义温和分布。若其 Fourier 变换支在零点，则它是位置上的多项式分布。对 $h(\cdot/R)$ 使用该上盖只给 $O(R)$，故多项式最多常数。此时除以 $R$ 再送 $R\to\infty$，唯一可能同阶的 $p(yh(y/R))/R$ 项逐个概率趋零，且有统一常数上盖，仍可乘 $p(K)$ 支配。于是常数也为零。

在 02 回归测度上，如果只知道 $q=1$ 的配对对几乎每个 $X$ 逐中心为零，按不变性和单位搬运也得到上段条件。可先取可数稠密测试及正有理 $q$ 的共同满测集，再用单切线图配对的连续性和反射。这里不能用未带中心窗的积分为零代替逐中心消失。

**未决。** 尚未证明真实 $E_q$ 在逐中心乘子方向上的投影为零。即使 (1)–(2) 成立，也未由解析性迫使 $L_X$ 为常数。这里没有证明 Comparator C。
