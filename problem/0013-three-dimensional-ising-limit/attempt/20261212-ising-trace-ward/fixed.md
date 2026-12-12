# 最近邻键差的三次主项

Lacia，`ising-trace`。本文及[原格比值](ratio.md)为条件性手证。取题定三维最近邻、单位耦合、精确临界、零场无限自由态。新的输入是 `t16y` 的 [双镜 (1)–(2)][rank] 于 `7a034f63`、[正向 (1)–(4)][pos] 于 `c5bdc3bd`，另用本端[剪切 (1)–(6)](shear.md)、[换路](route.md)、[两端整张核 (1)][kernel]、[原格臂][grid]、[格上分离点极限](four.md)、[应力点表示][point]、[切线紧性][compact]，保留各自候选前提。这里只用固定形状的立方强核收敛，不假设有收敛速度。

## 原格位置和字符

记
$$
 \begin{aligned}
  P_{i,h}(x)&=\sigma_{x-he_i}\sigma_{x+he_i}\quad (h=1,2,\ldots),\\
  P_{i,*}(x)&=\tfrac12\sigma_x(\sigma_{x-e_i}+\sigma_{x+e_i}),\\
  J_f&=P_{1,f}-P_{2,f},\qquad
  D_f=P_{3,f}-\tfrac12(P_{1,f}+P_{2,f}) .
 \end{aligned}                                                       \tag{1}
$$
$f=*$ 读真正最近邻键，对应[换路稿](route.md)的 $\mathrm{nn}$。每个 $J_f$ 都在 $u=(x_1+x_2)/\sqrt2$、$v=(x_1-x_2)/\sqrt2$ 两镜各奇，第三镜和交换 $u,v$ 均偶，磁翻号偶。原坐标立方保持这个字符。与此方向配对的场记为
$$
           W=T_{11}-T_{22}=2T_{uv}.
$$
立方半径指最大范数。以 $Q_t$ 表给定半径 $\lfloor t\rfloor$ 闭立方外的原格条件均值，用原点为中心。置 $a_f(t)=\|Q_t J_f(0)\|_2$。在切线 $X$ 上用 $\mathcal Q_s$ 表给定开外域的预测，$w_s=[W(0)]_{\text{立方 }s\text{ 外}}$。对 $X,s$ 一致有
$$
            m s^{-3}\le \|w_s\|_2\le M s^{-3} .                      \tag{2}
$$
只需用包住立方与内接立方的同心球，按[双镜 (2)][rank] 和条件投影嵌套。若 $F$ 读半径 $r$ 的开立方内，满足上述字符，且 $s\ge 8r$，则
$$
   |\ell(F)|\le C r^3\|F\|_2,\qquad
   \|\mathcal Q_s F-\ell(F)w_s\|_2
                  \le C (r/s)^{3+\delta}\|F\|_2 .                   \tag{3}
$$
先用包围内立方的球和半径 $s$ 的球作[双镜 (1)][rank]，再取外立方投影。$\ell$ 是该稿在斜坐标的系数除以二。

## 结论

对每个固定 $f$，$a_f(R)>0$ 对一切充分大 $R$ 成立。任取 $R\to\infty$ 使磁场按 $g_R=\sqrt{q_{\lfloor R\rfloor}}$ 归一后趋于实际切线 $X$，$q_n=E\sigma_0\sigma_{ne_1}$。在使可数稠密磁测试收敛的全场耦合上，对每个固定 $s>0$，
$$
   \boxed{\quad
      \frac{Q_{sR}J_f(0)}{a_f(R)}
                 \ \longrightarrow\ -\frac{w_s}{\|w_1\|_2}
                 \quad\text{于 } L^2 .
   \quad}                                                           \tag{4}
$$
固定有限个分离中心可同时使用，允许中心以 $o(R)$ 的误差近似。坐标置换给其它对角差，使用同一个 $a_f$。于是 $D_f$ 的场为 $-\tfrac32 T^0_{33}/\|w_1\|_2$。这里是对分离测试的匹配，未指定点接触。

## 两个固定倍率之间

若原格 $F_R$ 在半径 $rR$ 内，$\|F_R\|_2$ 有界，沿 $X_R\Rightarrow X$ 取子列，使对内开立方有界连续磁柱测试的弱配对都收敛。用可数稠密测试和二阶上界，Riesz 表示给一枚极限 $F$，范数至多原范数的下极限，字符保留。可把内立方略放大以留边。对固定 $s>r$，
$$
                        Q_{sR}F_R\longrightarrow \mathcal Q_s F
                        \quad\text{于 }L^2.                        \tag{5}
$$
实际采用全场耦合的两份独立拷贝，第一份给内立方边际，第二份给外区域边际。依[强核 (1)][kernel]，用极限密度核替换原格密度核，在输出二次范数中的误差至多为两核二次距离乘 $\|F_R\|_2$。极限核用两端各自的有界柱测试的有限张量和逼近，内侧按弱配对，外侧按强收敛，证明 (5)。这也证明多个外半径、不同中心和方向可在同一全场实现中处理。移动中心只需测试在相对坐标下收敛，由光滑平移及统一二阶半范数得到。这里没有将微观表面资料直接等同于连续场的一层迹。

取固定大整数 $B$。先选足够小的 $\kappa>0$，再把 $B$ 取得足够大。设 $\theta=\kappa B^{-3}$。对一切充分大的 $R$ 和任意满足上述字符、支撑在半径 $R/(2B)$ 内的格点读数 $A$，令 $a(t)=\|Q_t A\|_2$。有
$$
 \begin{aligned}
  a(BR)&\le C_1 B^{-3}a(R),\\
  a(R)\ge\theta a(R/B)&\quad\Longrightarrow\quad
                       a(BR)\ge 2\theta a(R).
 \end{aligned}                                                       \tag{6}
$$
$C_1$ 不依 $B$，起用半径可依 $B$。零输入情形按条件嵌套。第一式若有反列，取 $Q_RA/a(R)$ 作内端，最近邻性保证它只读外一圈，可放在半径 $2R$ 内。用 (5) 到 $B$，按 (2)–(3) 即有共同上界。第二式若有反列，换用 $F_R=Q_{R/B}A/a(R/B)$，放在半径 $2R/B$ 内。取 (5) 到 $1,B$。记 $d=\|\mathcal Q_1F\|\ge\kappa B^{-3}$。则
$$
    M|\ell(F)|\ge d-C B^{-3-\delta},\qquad
    \|\mathcal Q_B F\|\ge m B^{-3}|\ell(F)|-C B^{-6-2\delta}.
$$
选 $\kappa<m/(10M)$ 并令 $B$ 足够大，右侧严格大于 $2\theta d$，矛盾。用到的是两个长度都固定的强核收敛。

## 先从足够长但固定的磁对启动

取 $S=4h$。有 $a_h(S)\le C_2 q_{2h}$，因为两磁点可以先分别条件到互离的半径 $h/4$ 小盒外，以[全正臂][grid]与固定倍比较控制。还有
$$
                     a_h(BS)\ge c_2 B^{-3}q_{2h}
                   \quad(h\ge h_0(B)).                              \tag{7}
$$
具体令 $n=4BS$。在 $0,ne_3$ 放相同的 $J_h$。由分离点极限和[剪切 (2),(3),(6)](shear.md)，以 $n$ 为单位，$E[J_h(0)J_h(ne_3)]/q_{2h}^2$ 的每个极限至少为 $c B^{-6}$。这里 $2h/n=1/(8B)$ 固定，$B$ 充分大后误差可被主项一半吸收，因 $W$ 是 $2T_{uv}$。两个半径 $BS$ 的立方可同时作条件预测，故左侧未归一的配对至多为 $a_h(BS)^2$。此即 (7)，$c_2$ 可取与大 $B$ 无关。

再要求 $\kappa<c_2/(2C_2)$，按此选择 $B$，并取 $B$ 大到 $\kappa^{-1}B^{-\delta}<1$。对每个充分大而固定的 $h$，(6) 自 $BS$ 开始无限迭代，$a_h$ 在 $S B^j$ 间每步至少保留 $2\theta$。单调性给任意大 $R$、固定 $k\ge1$ 的界
$$
                 a_h(R/B^k)/a_h(R)\le (2\theta)^{-k-1}
                         \quad (R/B^k\ge BS).                       \tag{8}
$$

## 主项和符号

对任何在一列等比半径上从某处起以正初值逐步保留 $2\theta$ 的 $J_f$，已有 (8)。固定切线列和 $k$，用
$$
                 F_{R,k}=Q_{R/B^k} J_f/a_f(R)
$$
作内端，取 $2/B^k$ 的内立方。由 (5) 到外半径 $s,1$，其中 $k$ 取大到 $16/B^k<\min(s,1)$。沿公共子列对所有大 $k$ 同时取极限。输出 $U_s,U_1$ 不依 $k$，$\|U_1\|_2=1$。由 (3) 和 (8)，
$$
       \|U_s-\ell(F_k)w_s\|_2
           \le C_s B^{-k(3+\delta)}(2\theta)^{-k-1}\longrightarrow0 .
$$
取 $s=1$ 可知 $\ell(F_k)$ 收敛到某个 $\lambda$，$|\lambda|=1/\|w_1\|_2$。故 $U_s=\lambda w_s$。在任何其它中心均可使用同一 $\lambda$，内端弱配对在相对坐标下依平移不变性完全相同。

为定符号，取充分小的固定 $r>0$，$\ell_R=\lfloor rR/2\rfloor$，置第二端 $J_{\ell_R}$ 于 $\lfloor R\rfloor e_3$。由[换路稿](route.md)的双镜正性
$$
              E[J_f(0) J_{\ell_R}(\lfloor R\rfloor e_3)]\ge0 .
$$
除以 $a_f(R) q_{2\ell_R}$，第一端条件到半径 $R/8$ 外，第二端的两枚磁点先各自条件到分离小盒外。后两者归一后有统一上界。与分离磁多项式的配对由[四点稿分离点论证](four.md)相同的逐腿论证收敛，外点间碰撞由 Wick 上盖及可积磁幂控尾。由指数矩的稠密性识别分离柱测试。具体在每个小盒先在较小的盒上取有界预测，再用 (5) 到较大的小盒，所得强极限由上述全部外磁矩确定。故极限为
$$
    \lambda\left\{\tfrac12 r^3 c(X_{[r]})
                    \langle W(0)W(e_3)\rangle + O(r^{3+\delta})\right\}.
$$
按[正向稿][pos]，$c(X_{[r]})<0$，其绝对值有统一下界；另一条定号见 `t16w` [七维稿 (1)][seven]。故 $\lambda<0$。这证明 (4)，因原切线列的任意子列都有同样结论。只取两端自配对时无需此定号。

## 启动任意固定磁对及最近邻键

固定一个已启动的 $h$。由 (4)、分离立方条件独立和 (2)，
$$
 \frac{E[J_h(0)J_h(ne_3)]}{a_h(n)^2}
       \ \longrightarrow\ \frac{\langle W(0)W(e_3)\rangle}{\|w_1\|_2^2}
                    \quad(X_n\Rightarrow X).
$$
右侧有一致正下界。对任意固定 $f$，由[换路](route.md)（需要时经 $J_1$），有 $c_{f,h}>0$ 使
$$
  a_f(n/4)^2\ \ge\ E[J_f(0)J_f(ne_3)]
        \ \ge\ c_{f,h} E[J_h(0)J_h(ne_3)]\ \gtrsim_{f,h}\ a_h(n)^2. \tag{9}
$$
若 $a_f$ 在上述 $S B^j$ 上从某处以后始终不满足 (6) 的前件，则其上盖为 $O_f(\theta^j)$。取 $n=4SB^j$，右端开方至少为固定正数乘 $(2\theta)^j$，矛盾。因此某处必启动，之后 (6) 永远保留 $2\theta$，证完 (4)。

特别地，(6) 的两常数独立于充分大的 $B$。用任意更大的固定 $B$ 重做，可得每个固定 $f$ 和 $\eta>0$ 均有
$$
       c_\eta(t/R)^{-3-\eta}\le a_f(t)/a_f(R)
                    \le C_\eta(t/R)^{-3+\eta}\qquad(t\ge R\gg_{f,\eta}1).
                                                                      \tag{10}
$$
这一步没有从紧性推导原格幂速收敛，而是先固定倍率，靠非零主项逐段传播。$a_f(R)\asymp R^{-3}$ 仍不能单从 (10) 推出。

[rank]: ../20261211-scale-rigidity/mirror/stress.md
[pos]: ../20261211-scale-rigidity/mirror/positive.md
[kernel]: ../20261211-tangent-uniqueness/box/kernel.md
[grid]: ../20261211-conformal-locality/field/base.md
[point]: ../20261211-conformal-locality/local/point.md
[compact]: ../20261211-conformal-locality/trace/compact.md
[seven]: ../20261211-conformal-locality/escape/far/seven.md
