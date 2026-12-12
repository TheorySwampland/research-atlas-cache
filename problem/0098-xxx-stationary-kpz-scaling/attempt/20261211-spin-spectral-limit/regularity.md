# 单标签逼近给出的剖面正则性

端名 `atlas-98`，Lacia，2026-12-12。新纸面推导，待复核。由 [整次幂估计](iteration.md) 提高低动量余项和 [频带积分](band.md) 的正则性幂次。这里只使用谱概率的正性，未假定空间密度非负。

## 结论

记
\[
 \gamma_*=(7-3\sqrt5)/2,\qquad
 \sigma_*=\frac{2\gamma_*}{7+2\gamma_*}.
\]
$\gamma_*>0.145$，$\sigma_*>0.039$。对所有 $0<\gamma<\gamma_*$ 有
\[
 \boxed{\begin{aligned}
 &p\mapsto \frac{2(1-\mathcal F(p))}{p^2}\ \text{在实轴上一致 }\gamma
          \text{ 阶 Hölder 连续},\\
 &\mathcal F(p)=1-\tfrac12D_* p^2+O_\gamma(|p|^{2+\gamma})\quad(p\to0).
 \end{aligned}}
 \tag{1}
\]
对 $0<\sigma<\sigma_*$ 有
\[
 \boxed{\displaystyle
 \mathcal L_*\{|v|>M\}
    =\frac{3D_*}{8I} M^{-4/3}+O_\sigma(M^{-4/3-\sigma}),
     \qquad M\ge1,}
 \tag{2}
\]
其中 $I$ 如 [方差极限](variance.md) 式 (3)。还得到
\[
 \boxed{\begin{aligned}
 &\|\mathcal F\|_{L^2([K,2K])}\le C K^{-3/2-1/100}\qquad(K\ge1),\\
 &\int_{\mathbb R}(1+|k|)^{1+\beta}|\mathcal F(k)|dk<\infty,\qquad
     f_*\in C^{1,\beta}(\mathbb R) \quad (0<\beta<1/100) .
 \end{aligned}}
 \tag{3}
\]

## 增量的共同空间逼近

先证一个比 (1) 更强的向量版本。用 [逐动量二次核](radial.md) 中全部有序核的首点 Fourier 变换，将每个空间纤维写在同一个 Hilbert 直和中。对 $|t|\le1$ 记 $q_t(p)$ 为 $Q(0,t)$ 单个分量的纤维向量。则
\[
 \boxed{\displaystyle
 \sup_p\|q_t(p)\|\le C,\qquad
 \sup_p\|q_t(p+u)-q_t(p)\|\le C_\gamma |u|^\gamma.}
 \tag{4}
\]
取固定 $z=1+i$，$a$ 小，$V=4a^2/3$，$m$ 为 $-t/(2aV)$ 的最近整数，
$U_{a,t}=T_{-mV}D_{az}^m$。固定 $\gamma<\gamma'<\gamma_*$，选择 $d>d_*$ 使 $2-3d>\gamma'$。由 [整次幂](iteration.md) 式 (1) 和 [单标签](single.md) 式 (4) 后的取整估计，
\[
 \|Q_{U_{a,t}}-Q(0,t)\|_{\rm av}\le C a^{\gamma'}.
 \tag{5}
\]
不仅如此，这里在每个 $p$ 处的乘子差二阶范数至多
$\min(2,C |p| a^{\gamma'})$。平方后按 $dp/(2\pi p^2)$ 积分，普通二阶误差至多 $C a^{\gamma'/2}$。

可把 $Q_{U_{a,t}}$ 截断到 $[-A,A]$ 上的白噪声，
$A=a^{-1-\epsilon}$，其中 $\epsilon>0$ 可任意小且固定。截断的普通二阶及平均范数误差均为任意高次小量。事实上按 [窗口估计](window.md) 式 (6)–(7) 的 Cauchy 逆矩阵证明，$|m|\le C a^{-3}$、半径 $a$、实部模为 $a$。原证明只用 $|m|$ 是 $1/a$ 的固定多项式上界，及单标签的恢复率为 $c/a^2$，可用 $H=a^{-4}$。其长度
$C(1+a^2 |m|\log H)$ 小于 $A/4$。负的 $m$ 用 [定量局域性](local.md) 式 (6) 反射及平移，额外的普通空间端点长度至多 $C/a$。

说明平均范数截断。对任意 $A'\ge A$，分开重复标签时可取实部间距
$\exp[-c_0 A'/(a^2(1+|m|))]$，$c_0>0$ 充分小。[窗口估计](window.md) 式 (7) 的逆矩阵代价至多
$\exp(C|m|\log(1/a)+C c_0 A'/a^2)$，可被单槽恢复的指数余量吸收。分开标签的普通误差按该文的两槽范数比对，至多
$C\exp[-c A'/(a^2(1+|m|))]$，多项式及对数因子可通过减小 $c$ 吸收。$m=0$ 不需估计。故取条件期望后按 $A,2A,\ldots$ 的相邻差展开，各项平均范数至多为普通二阶范数乘相应长度平方根的固定倍数，逐段求和仍为任意高次小量。

于是 $q_t(p)$ 有支撑于该空间窗口的逼近，按 $p$ 的一致误差为 $O(a^{\gamma'})$。在首点 Fourier 表示中，逼近向量的频率支撑在 $[-A,A]$，且取连续版本。先对二进 $a$ 作相邻差，差向量的一致范数为 $O(a^{\gamma'})$，一阶导数的一致范数至多 $C A a^{\gamma'}$。后者可以与在此频带为一的光滑截断核作卷积，导数核的一阶空间积分范数为 $O(A)$。因此在 $A$ 约为 $1/|u|$ 处分开求和，得 $\gamma'/(1+\epsilon)$ 阶 Hölder。取 $\epsilon$ 足够小即得 (4)。最后 $\|q_1(p)\|^2=2(1-\mathcal F(p))/p^2$ 给出 (1)。

## 频率尾

写 $\phi(s)=\mathcal F(|s|^{2/3})$，由 (1) 有
\[
 \left|\phi(s)-1+\tfrac12D_* |s|^{4/3}\right|
        \le C_\gamma |s|^{(4+2\gamma)/3}
\]
对全部 $s$ 成立。令 $\chi$ 为 $[-1,1]$ 的指标与光滑紧支非负概率核卷积，核宽为 $\delta\le1/4$。也可把指标的两个端点向外或向内移 $\delta$。在 $1-\chi(v/M)$ 上用 Fourier 反演，常数项消去，主项给
\[
 \frac{D_*}{4I}\int_{\mathbb R}(1-\chi(v/M))|v|^{-7/3}dv,
\]
由 [方差极限](variance.md) 的余弦积分归一化得到。余项至多
$C (M\delta)^{-(4+2\gamma)/3}$，因为
$|\widehat\chi(u)|\le C_n\min(1,|u|^{-1})(1+\delta |u|)^{-n}$。
主项和硬截断相差至多 $C M^{-4/3}\delta$。用两种端点作上下夹逼，取 $\delta=M^{-2\gamma/(7+2\gamma)}$，充分大 $M$ 时得到 (2)。

## 提高动量平均的指数

在 [两次标量化](smoothed-frame.md) 式 (1) 的全部记号下，把其 $\theta$ 改为 $0.28$ 后结论仍成立。下面只给所需替换。置 $a=R^{-2}$、$z=a(1+i)$、$V=4a^2/3$，$m$ 为 $-1/(2aV)$ 的最近整数。这里把 $m$ 用于整次幂，低频列数另取足够大的固定整数。对 $|v|\le1/R$ 改用
\[
 z_v=g_v(z),\qquad V_v=\frac{V}{|1+v z|^4},\qquad
 U_v=T_{-mV}D_{z_v}^m .
\]
则
\[
 m(V_v-V)=2v+O(a),\qquad
 -2m V_v\operatorname{Re}z_v=1+O(a).
\]
由 [整次幂](iteration.md) 式 (1)，其常数对这里的射线一致。具体地，$z_v/a$ 在以 $1+i$ 为中心的小固定闭盘内，涉及固定角度的 [切口输出](output.md) Taylor 展开、低次压缩小参数及端点截断常数都可取此盘上的公共界。递推时的前一指数只使用纯虚标签。于是对该文的低频场 $M_j$，
\[
 \|(U_v-\mathcal T_1)M_j\|_2
 \le C R^{-2}(a^{0.14}+R^{-1}+a^{2/3})
 \le C' R^{-2-0.28}.
 \tag{6}
\]
第一项取 $2-3d>0.14$，第二项来自空间位移，第三项由 [物理涨落流](flow.md) 式 (9) 的时间差，三项都带有测试的一阶导数范数 $O(R^{-2})$。由此对平滑过的差 $\Delta_0=\int R\zeta(Rv)(U_vM-M)dv$ 得所需二阶误差。

对该文式 (6)–(7) 的规范导数，在积分中换成 $w=u+v$，使用 [实谱输运](holonomy.md) 式 (5) 的有限标签版本。所用的共同转动即位移词 $T_{-mV}D_{z_w}^m$ 的实输运在 $u$ 处的伴随旋转。其 $j$ 阶导数在任一固定概率阶数下为 $O_j(R^j)$，在 $|u|\le 1/(4R)$、$|w|\le 2/R$ 一致。空间布朗段长为 $O(R^2)$，可用 [时间面积](area.md) 式 (8) 的估计。对正向单标签列表，在复数 $|u|\le 1/R$ 上，[窗口估计](window.md) 式 (4) 后的单因子为
$I-i u\operatorname{Im}z_w\, n\cdot\sigma+O(a^2 |u|^2)$。
独立均匀球给乘积作用于固定向量的任一固定阶矩至多为
$C_q\exp(C_q |m|a^2/R^2)$，它有界。用 Cauchy 估计即得导数界。逆词用矩阵逆和保测性。各阶导数的其他项仍由平滑权和布朗增量的导数控制，故该文式 (7) 保持。两个差的乘积余项 $O(R^{-12/5})$ 也足够。由 [频带积分](band.md) 式 (4) 的同样包络选择得
\[
 \left|\int w(s)\mathcal F(k-s/R^2)\,ds\right|
     \le C_n\big(R^{-2.28}+(R/k)^n\big).
 \tag{7}
\]
其中 $w$ 为该文 Fourier 变换在零点邻域恒为一的 Schwartz 平均核。

## 频带估计的递推

设已有
$\|\mathcal F\|_{2,[K,2K]}\le C K^{-3/2-\eta}$。
可从 [频带积分](band.md) 的 $\eta=0$ 开始。记 $l$ 为 $\mathcal L_*$ 的连续概率密度。按二进频带用 Cauchy–Schwarz，并作 $s=k^{3/2}$ 的换元，得
\[
 \int(1+|s|)^\alpha |\phi(s)|ds<\infty
                 \qquad \left(\alpha<\frac{1+2\eta}{3}\right).
\]
因此 $l$ 对每个此范围内的正 $\alpha<1$ 全局 $\alpha$ 阶 Hölder 连续。取 $\sigma=0.039$。对 $v\ge2$，按 (2) 将 $l(v)$ 和 $[v,v+w]$ 上的均值比较，
\[
 l(v)\le C\big(v^{-7/3}+w^{-1}v^{-4/3-\sigma}+w^\alpha\big).
\]
取 $w=v^{-(4/3+\sigma)/(1+\alpha)}$，得
\[
 l(v)\le C v^{-s},\qquad
 \|l\,\mathbf1_{|v|>M}\|_2\le C M^{-(4/3+s)/2},
 \qquad s=(4/3+\sigma)\alpha/(1+\alpha).
\]
第二式使用非负性及两侧总尾概率。

按 [频带积分](band.md) 式 (5) 后的去平均证明，取
$R=K^{1-\delta}$，$M=K^{3/2-3\delta}$，其中 $\delta>0$ 可任意小且固定。用 (7) 控制平均项。将 $|v|\le M$ 的相位线性化后可精确恢复这一部分，误差在带上二阶范数至多 $C R^{-4}$。其余部分及其平均的二阶范数至多
$C K^{-1/4} M^{-(4/3+s)/2}$。因此取充分小的 $\delta$、充分大的固定 $n$，可将原 $\eta$ 更新为任一满足下式的正 $\eta'$，
\[
 \eta'<\min\left(0.28,\,
 \frac34\left[(4/3+0.039)\frac{1+2\eta}{4+2\eta}-\frac13\right]\right).
\]
依次取 $0,0.007,0.009,0.01$，每一步都满足严格不等式。由此得 (3) 第一行。第二行按各带用 Cauchy–Schwarz 后求和即可。结合 [频域衰减](decay.md) 式 (10) 的证明，还能稍微提高空间绝对矩的范围。

对 $|h|\le1$，第 $K$ 带上 $\mathcal F(\cdot+h)-\mathcal F$ 的二阶范数至多
$C_\epsilon\min(K^{-1.51},K^{1/2+\epsilon}|h|)$，取 $K\ge2$。第一项用 (3) 及相邻频带，第二项用该文式 (10)。故对 $0<r<1.51/2.01$ 有
$\mathcal F\in H^r(\mathbb R)$，因为对 $|h|^{-1-2r}dh$ 积分后的第 $K$ 带代价至多
$C K^{-3.02+2r(2.01+\epsilon)}$，可取 $\epsilon$ 充分小。原点附近用一阶连续性，大步长用平方可积性。由 Plancherel 和 Cauchy–Schwarz 实际得到
\[
 \int(1+|x|)^\kappa |f_*(x)|dx<\infty
     \qquad(0\le\kappa<1.51/2.01-1/2).
\]
以上均为正则性和尾估计，没有使用题定函数的任何相应数据。
