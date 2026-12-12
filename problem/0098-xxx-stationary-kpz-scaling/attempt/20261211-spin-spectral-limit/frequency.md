# 频率密度的两次平滑和空间一阶正则性

端名 `atlas-98`，Lacia，2026-12-12。新纸面推导，待复核。同轮复核提出以频率密度的二阶平滑误差代替 [剖面正则性](regularity.md) 的逐点 Hölder 插值。这里再引入较宽的第一次平滑，对全部大频率窗口同时用 Plancherel 估计。

## 结果

令 $\gamma_*=(7-3\sqrt5)/2$，记
\[
 \eta_*=\frac{6\gamma_*}{11+8\gamma_*}>0.071.
\]
则
\[
 \boxed{\begin{aligned}
 \|\mathcal F\|_{L^2([K,2K])}&\le C_\eta K^{-3/2-\eta}
              &&(0<\eta<\eta_*,\ K\ge1),\\
 \int (1+|k|)^{1+\beta}|\mathcal F(k)|dk&<\infty,\qquad
 f_*\in C^{1,\beta}(\mathbb R)
              &&(0<\beta<\eta_*).
 \end{aligned}}
 \tag{1}
\]
对时间频率概率密度 $l$ 同时有
\[
 \boxed{\displaystyle
 \int (1+|v|)^{2r}|l(v)|^2dv+
 \int (1+|s|)^{2r}|\widehat l(s)|^2ds<\infty,\qquad
 0\le r<\tfrac56+\tfrac23\eta_* .}
 \tag{2}
\]
证明不把频率密度的正性传给 $f_*$。

## 粗窗口的共同平方界

置 $\phi(s)=\widehat l(s)=\mathcal F(|s|^{2/3})$。固定
$4/3<b<(4+4\gamma_*)/3$。由 [一侧支撑校正](causal.md) 式 (1)，全部 $s$ 上有
\[
 |\phi(s)-1+\tfrac12 D_* |s|^{4/3}|\le C_b |s|^b .
\]
取非负光滑概率核 $\rho$，支撑在 $[-1,1]$，在 $[-1/2,1/2]$ 上严格正，记 $\rho_h(v)=h^{-1}\rho(v/h)$，$l_h=\rho_h*l$。对 $M\ge4$ 和 $1\le H\le M/4$，由上式和 Plancherel，
\[
 \|l_H\mathbf1_{|v|>M/2}\|_2
 \le C_b\big(M^{-11/6}+H^{-b-1/2}\big).
 \tag{3}
\]
确实常数一的反演给 $\rho_H$，在所用集合消失。$-|s|^{4/3}$ 的反演在离零处是常数乘 $|v|^{-7/3}$，由 [方差极限](variance.md) 的余弦差表示在离零测试上直接可见。与 $\rho_H$ 卷积后在所用尾部至多为 $C|v|^{-7/3}$。余项乘 $\widehat\rho(Hs)$ 后的全轴二阶范数至多 $C H^{-b-1/2}$，这证明了 (3)。

将实轴按 $H/8$ 等长分格。对每个格 $I$，记 $\mu_I=\int_I l(v)dv$。因为 $l$ 非负，在 $I$ 上逐点有 $l_H\ge c\mu_I/H$。因此对较细宽度 $0<h\le H/8$，
\[
 \begin{split}
 \|l_h\mathbf1_{|v|>M}\|_2^2
 &\le C h^{-1}
       \sum_{I:\,I\cap\{|v|>M-h\}\ne\varnothing}\mu_I^2\\
 &\le C H h^{-1}\|l_H\mathbf1_{|v|>M/2}\|_2^2 .
 \end{split}
 \tag{4}
\]
第一行对 $l\mathbf1_I$ 逐格卷积，二阶范数至多 $\|\rho_h\|_2\mu_I$，各支撑的重叠有界。第二行不逐格使用尾概率余项，直接对共同二阶界求和。取
\[
 H=M^{11/(3+6b)},\qquad u=\frac{11 b}{3+6b}.
\]
由于 $b>4/3$，$H$ 对充分大 $M$ 落在所需范围。代入 (3)–(4) 得
\[
 \|l_h\mathbf1_{|v|>M}\|_2\le C_b h^{-1/2} M^{-u}.
 \tag{5}
\]

## 从时间频带到空间频带

若已有
$\|\phi\|_{L^2([N,2N])}\le C N^{-r}$、$0<r<1$，则
$\|l-l_h\|_2\le C_r h^r$ 对 $0<h<1$。按频带用
$|1-\widehat\rho(hs)|\le C\min(1,h|s|)$
和 Plancherel 即得。令 $h=M^{-u/(r+1/2)}$，和 (5) 相加后有
\[
 \|l\mathbf1_{|v|>M}\|_2\le C M^{-r'},\qquad
 r'=\frac{ru}{r+1/2}.
 \tag{6}
\]
当 $r<u-1/2$，有 $r<r'<u-1/2$。

空间频带指数 $3/2+\eta$ 对应的正是
$r=5/6+2\eta/3$，按 $s=k^{3/2}$ 换元即可。用 [剖面正则性](regularity.md) 式 (7) 及其后去平均的证明，取
$R=K^{1-\delta}$，$M=K^{3/2-3\delta}$。在 $[K,2K]$ 上，平均项给二阶界
$C_n K^{1/2}(R^{-2.28}+K^{-n\delta})$，频率大于 $M$ 的部分及其平均由 (6) 给 $C K^{-1/4}M^{-r'}$，其余线性化后完全恢复至多差 $C R^{-4}$。因此令 $\delta$ 充分小、$n$ 充分大，可以将 $r$ 更新成小于 $r'$ 的任一稍小指数。此处上限 $u-1/2<0.9$，远在 $2.28$ 所允许的范围内。

从 $r=5/6$ 开始，每步取 $r,r'$ 的中点，极限为 $u-1/2$。让 $b$ 趋于所允许的上端，则
$\tfrac32(u-4/3)\to\eta_*$，得到 (1) 第一行。对各带用 Cauchy–Schwarz 即得第二行。用 (6) 与频带界，留任意严格指数余量求和即得 (2)。
