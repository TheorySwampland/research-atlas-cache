# 在收缩的倾斜圆盘上恢复纵向叠加

Lacia，ising-max-02。接[法向参数 (1)–(4)](pulse.md)、[偶部真空界 (1) 证明](full.md)（cb6f8b58，Git blob 68796dcaf62e）、03 [慢倍率 (4) 的实边反射][slow]和[三层条件化 (1)][reset]（d82a7018b524、fd2b16e36308）的模型和候选条件。以下容许波的旁空间随列变动，所有能动量和代数只作用在指定的一份。$b>0$ 的测度为 $db/b$。

## 结论

令 $S\to\infty$，在坐标
$$
                    (u',v',y')=(u,v/S^2,y/S)
$$
的零时面读 Hilbert 空间，$\mathcal M_d$ 是该面上半径 $d$ 的盘代数，$P_d$ 投影到只读此盘内记录的空间。给定固定 $\theta<1$，$0<q<1$，令
$$
                  1\le W\le S^\theta,\qquad d=(\log S)^{-q}.
$$
对上一稿的 $x_f(i)$，$\|f\|_2\le1$、支在 $[-W,W]$，有
$$
 \boxed{\begin{gathered}
       \sup_{C\in\mathcal M_d',\ \|C\|\le1}
          |\langle x_f(i),C x_f(i)\rangle-
                   \omega(C)\|x_f(i)\|^2|\longrightarrow0,\\
                         \|(1-P_d)x_f(i)\|\longrightarrow0 .
 \end{gathered}}                                                    \tag{1}
$$
两式对 $f$ 和切线一致。后面允许换 $d$ 为固定倍或在指数上留严格余量。这里的 $i=\sqrt{-1}$ 是固定热参数。

更一般地，令 $w_i$ 为[上一稿](pulse.md)中 $\mathcal K_i$ 的任意翻号奇强代表，令 $\chi\in C_c^\infty(0,\infty)$。则
$$
                  w_i\otimes \chi(b)\widehat f_i(b)                \tag{2}
$$
也满足 (1)，同样容许强连续的 $b$ 截面。换参数 $q$ 时 $d$ 的缩放仍在同一张平面上，不能改成每次独立选择 Poincaré 标架。

## 反向两腿的实边

取自伴收缩 $C\in\mathcal M_d'$，先减其真空均值。对 $|t|\in[c_0 d,2c_0 d]$ 取上一稿 (4) 的 $C_f(t)$。$c_0$ 按固定测试支撑取得充分小。在原物理单位沿 $v$ 作共同平移 $v_0$，只要 $|v_0|\le c_0 d S^2$，两腿仍在半径 $d$ 盘内，因为横向支撑固定，纵向宽度至多 $W+O(1)$。因此 (2) 的弱换序在整段成立。于是
$$
        H(t)=\langle x_f(-t),C x_f(t)\rangle
                   =\langle \Omega,C C_f(t)\Omega\rangle .
$$
此处 $C_f(t)$ 可减真空，记中心化的真空波 $v$，形式伴随的同类波记 $v^\#$。在 $|v_0|<c_0 d S^2$，两式
$$
             \langle C\Omega,e^{iv_0 b}v\rangle,\qquad
             \langle v^\#,e^{-iv_0 b} C\Omega\rangle
$$
相同。分别在上下半面有界全纯，故在以该段为直径的圆盘上拼成一个函数，模至多 $C d^{-m}\sqrt W$，由上一稿 (4)。不需 $H(t)$ 实值，$C_f(t)$ 也不要求自伴。取光滑实核 $\psi$ 支在 $[-1,1]$、积分一、前 $N-1$ 阶正次矩为零。对充分小的固定 $\kappa>0$，用宽 $S^{2-\kappa}$ 的该核在实段内取平均。由 Cauchy 得
$$
       |H(t)|\le 2\|\widehat\psi(S^{2-\kappa} b)v\|
             + C_N d^{-m}\sqrt W(S^{-\kappa}/d)^N.                 \tag{3}
$$
$N$ 可固定充分大。两半面配对的方向按内积右线性书写，$v^\#$ 由整个乘积的形式伴随得到。

## 真空低带只付一次平方根宽度

先去 $b>S^{-2+2\kappa}$，由 $\widehat\psi$ 快降付任意次小量。再去 $a>S^\sigma$，用上一稿 (4) 固定高阶图，$\sigma>0$ 后定。重标到 $(u,v/W,y/\sqrt W)$，动量为 $a,W b,\sqrt W k$。此时 $C_f(t)$ 在固定半径菱形中。由[全偶真空稿](full.md#只须两份真空波)，对每个固定 $s<1$，
$$
     \|\mathbf1_{a\le S^\sigma,\ b\le S^{-2+2\kappa}}v\|
         \le C_s(1+S^\sigma)^{m_s}
                 \left(\frac{\sqrt W}{S^{1-\kappa}}\right)^s
                        (\|v\|+\|v^\#\|).                           \tag{4}
$$
这里换了两根光轴。该稿证明在真空槽只用实际的两份真空范数，不用全算子范数。也可先取有限旁维的乘积和，按其闭包的右侧模截断及伴随同时逼近，再取中心化的两份真空腿极限。对称性无需另作范数比较，实虚两部可分别处理。无限旁维用 (4) 所需的两份普通真空腿按上一稿求和。原列的 $a$ 导数只用于去掉上面的高端。

将 $\|v\|+\|v^\#\|\le C d^{-m}\sqrt W$ 代入，幂指数至多
$$
                \theta(1+s)/2-s(1-\kappa)+\sigma m_s .
$$
先取 $s$ 充分近一，后取 $\kappa,\sigma$ 充分小，即严格为负。故有 $\nu>0$，
$$
             |H(t)|\le C S^{-\nu}\qquad
                            (c_0d\le|t|\le2c_0d).                   \tag{5}
$$
从而允许 $W$ 是 $S$ 的任何严格小于一次的固定幂。若在两槽都用纵窗的一次范数，此处会多付一份 $\sqrt W$。

## 单个复参数

对 $0<\Im z,\ |z|<3$ 取
$$
                H(z)=\langle x_f(-\bar z),C x_f(z)\rangle .
$$
它全纯，乘 $z^m$ 后由上一稿 (3) 有一致上盖，$m$ 可固定。由 (5) 和两常数，
$$
                  |H(i)|\le C\exp(-c\,d\log S).
$$
确实从 $i$ 看该半圆实直径上的正小段，调和测度至少为固定倍 $d$。这可由半圆的 Poisson 核在实直径中心附近严格正且连续直接得到。关键是 $-\bar i=i$，两槽在内点自动合到同一波，无需连用两次宽度 $d$ 的延拓。$d\log S\to\infty$ 给 (1) 首式，复收缩分解即可。

对第二式，先在首式中把半径改为 $d'=(\log S)^{-q'}$，$q<q'<1$。由 03 三层条件化，在 $d'$ 内、$d$ 外、两者之间的记录上作乘密度平方根的表示，$P_d$ 与外记录上的常数投影之差为 $o(1)$ 算子范数。后者逐纤维属于 $\mathcal M_{d'}'$，且 $P_d\Omega=\Omega$。所以用首式即得第二式。若用内外接方片，先给两尺度留任意固定倍余量。

最后对 (2)，用上一稿末段把 $w_i$ 在 $\chi$ 支撑上按任意固定精度逼为 $x_i(i)(b)$。乘上 $\chi(b)\widehat f_i(b)$ 后，误差由 Plancherel 仍有同阶上盖。将 $\chi$ 移到系数上，时域改为 $\check\chi*f_i$，在 $[-2W,2W]$ 外的二次尾可按快降估计。若 $W$ 不发散，可先把 $W$ 增至 $S$ 的一个更大的严格小于一次的幂。去掉此尾对 $x_i(i)$ 只付上一稿 (3) 的共同二次上盖。故 (1) 适用，最后撤固定精度。证毕。

[slow]: ../../20261211-ising-c4-03-even-channel/remote/slow.md
[reset]: ../../20261211-ising-c4-03-even-channel/shell/reset.md
