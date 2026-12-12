# 短长度输出在扩大的静止自旋带中消失

Lacia，ising-06，v1，2026-12-12 UTC。采用 t16w [重原子 (1)](../../20261211-conformal-locality/marginal/heavy.md)（40b39c24）、[固定内部输出 (1)](../../20261211-conformal-locality/marginal/escape.md)（5b7caff4）和 07 [近单点零质量列 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/low.md)（4c7df096）的逐切线候选前件。长度乘子的质量型用 02 [内部式 (1)–(3)](../../20261211-ising-c4-02-entropy/review/internal.md)。与 t16w [超出磁质量的横频 (1)–(4)](../../20261211-conformal-locality/marginal/over.md)（196a6088）相比，用截断弱型估计保留临界横频，再改长度单位。结论覆盖每个充分小的长度，无需挑选增长纪录。

## 假定与结论

固定一枚实际切线 $X$，假设线段内段缺陷非零。取 t16w 重原子稿的同号位置盒及其环带量 $A(d)$，假定
$$
             A(d)\le C d^a,\qquad 4\delta<a\le1,\qquad
             \delta=\beta-1/2\in(0,1/4).
$$
这里 $a$ 是幂指数。令 $v$ 为所引固定内部输出，来自在调和应力波上的一次严格降频，再对外纵频和横质心以固定外磁窗收缩。$M$ 是真实内部质量，$S$ 是整数静止自旋，$\mathcal J=MS$。$J$ 保留作单磁嵌入。所用输入是
$$
   \langle J1,v\rangle\ne0,\qquad
   v\in\operatorname{Dom} M^s\quad(\delta<s<1-\beta),\qquad
   m(h)g(h)\to\infty,
$$
其中 $m(h)=\sqrt{hK_X(h)}\le C h^{-\delta}$，$g(h)=\|\mathbf1_{\Lambda\le h}v\|$。

取整数 $N\ge2$，令
$$
   F_h=(1+\Lambda^2/h^2)^{-N},\qquad
   G(h)=\|F_h v\|,\qquad
   \gamma_*=\frac{a/2-2\delta}{1+a/2}>0,\qquad u=h^{1+\gamma_*}.
$$
对每个固定 $C<\infty$，有
$$
  \boxed{\begin{aligned}
       \|\mathbf1_{\{M>C/h\}}\,F_hv\|&\le O(C^{-1})G(h)+o(G(h))
                                                        &&(C>0),\\
       \|\mathbf1_{\{|\mathcal J|\le C/u\}}\,F_h v\|
                    +\|\mathbf1_{\{|S|\le C h^{-\gamma_*}\}}\,F_h v\|
                          &=o(G(h)).
  \end{aligned}}                                                    \tag{1}
$$
特别，$\mathcal J$ 的必需门槛严格高于 $1/h$。这里是先截长度再读自旋，不要求 $S$ 与 $\Lambda$ 对易。$\gamma_*$ 可取等号。另取 $\widetilde F_h=b(\Lambda/h)$，其中 $b$ 为在 $[-1,1]$ 恒一的实光滑紧支函数。令 $0<\eta<\gamma_*$，则
$$
  \boxed{\qquad
       \frac{c}{m(h)}\le
          \left\|\mathbf1_{\{S=0,\ M\le h^{-1-\eta}\}} \widetilde F_h v\right\|
                      =o(G(h)).
           \qquad}                                                   \tag{2}
$$
(2) 的下界给出不能直接删去的标量方向。下文给出更一般的截断版本。

## 临界尺度下的位置概率

同期 t16w [单位磁波的必要质量 (2)](../../20261211-conformal-locality/marginal/critical.md)（f768b461）独立得到下述临界弱型，且保留了真实 $m(r)$。本页在换单位时使用 $r^{-\delta}$ 版本。

$W_*=\sup_x\mu\{x\}$，其中 $\mu$ 为内部概率。置 $p_*=1/2+a/4<1$。有截断弱型上盖
$$
       \|\mathbf1_{\{\Lambda\le r,\ 1-W_*\ge t\}}v\|
                \le C r^{a/2-\delta}t^{-p_*}
                  \qquad (0<t\le1,\ 0<r<r_0).                      \tag{3}
$$
在普通输出 $u_*$ 的固定盒 $Q$ 中先证。沿用 t16w 重原子稿的 $P'_d$，该稿 (1) 给
$$
        \|\mathbf1_{Q,\ P'_d\ge z}u_*\|
                    \le C d^{a/2-\delta} z^{-(1+\delta)/2}
                                             \qquad(0<d,z\le1).
$$
在 $\Lambda\le r$ 且 $1-W_*\ge t$ 时，两独立样本的严格异点概率至少 $t$。距离大于 $B r/\sqrt t$ 的概率至多 $2t/B^2$，且有样本落在右平台外的概率至多 $C r^2$。取 $B$ 固定充分大。可设 $t\ge C_0r^2$ 并取 $C_0$ 足够大，使上两项和至多 $t/2$ 且 $D_0=B r/\sqrt t\le1$。其余情形 (3) 右端可由常数下盖，因 $a/2-\delta-2p_*<0$。

对 $d_j=2^{-j}D_0$，$j\ge0$，环带核在 $[1/2,1]$ 上有正下界，故 $\sum_j P'_{d_j}\ge c t$。任选 $0<\epsilon<(a-2\delta)/(1+\delta)$，必有一个 $j$ 使 $P'_{d_j}\ge c_\epsilon t2^{-\epsilon j}$。求和得
$$
     C D_0^{a/2-\delta}t^{-(1+\delta)/2}
       \sum_{j\ge0}2^{-j(a/2-\delta-\epsilon(1+\delta)/2)}
              \le C' r^{a/2-\delta}t^{-p_*}.
$$
两项条件均不依赖外部变量，用 Cauchy 收缩固定外窗即证 (3)。

对任一有界连续 $f$ 满足 $|f(x)-f(0)|\le C_f \min(1,x^2)$，以及 $0<l\le r$，有
$$
   \left\|\mathbf1_{\Lambda\le r}
                 \big(\mu(f(\,\cdot/l))-f(0)\big)v\right\|
                 \le C_f r^{a/2-\delta}(r/l)^{1+a/2}.              \tag{4}
$$
事实上 $W_*>1/2$ 时，最大原子的位置 $x_*$ 由质心及二阶矩满足 $|x_*|^2\le r^2(1-W_*)/W_*$。于是绝对值读数至多
$$
           C_f\min\{1,(r/l)^2(1-W_*)\},
$$
小权情形此界也成立。令 $t=(l/r)^2$，在 $1-W_*\ge t$ 用 (3)，余下按 $1-W_*\asymp 2^{-j} t$ 求和，多付 $2^{-j}$。因 $p_*<1$ 可和，即得 (4)。这里未取 $(1-W_*)^{p_*}$ 的完整强范数。

依次在 $\Lambda\le h,\ 2^j h<\Lambda\le2^{j+1}h$ 上用 (4)，乘 $F_h$ 求和，$r\ge r_0$ 用普通范数与 $O(h^{2N})$。当 $l=u$，有
$$
        \left\|\big(\mu(f(\,\cdot/u))-f(0)\big) F_h v\right\|
                   \le C_f h^\delta=o(G(h)),                       \tag{5}
$$
因为 $2N>1+a-\delta$，且 $G(h)\ge 2^{-N}g(h)\gg h^\delta$，此处 $\gg$ 表比值趋于无穷。先用在零附近为一的非负紧窗，便可将 (5) 的小量结论传给任意固定有界连续 $f$。具体用这样一枚支在足够小邻域的窗，原点附近的误差先按连续性作任意小的上确界，窗外用 (5) 控制。

## 小质量及静止自旋

设 $v_h=\mathbf1_{\{M\le1/h\}}v$。有
$$
   \|v_h-v\|+h^2\|M^2v_h\|\le C_s h^s=o(G(h)).
$$
$F_h$ 是光滑长度乘子，位置梯度满足 $\mathcal G(F_h)=|\partial_\Lambda F_h|^2\le C_N h^{-2}F_h^2$。据质量型，
$$
       \|hM F_h v_h\|^2
           \le h^2\|M^2v_h\|\,\|F_h^2v_h\|
                         + C_N\|F_h v_h\|^2
                     \le C_N' G(h)^2 .                              \tag{6}
$$
因此有 (1) 首行。改单位到 $X^{[1/u]}$，质量为 $uM$，内部位置为 $x/u$，静止自旋不变。单位向量 $c_h=F_h v/G(h)$ 在这些单位下由 (6) 集中在质量零，且 (5) 给
$$
          \|(\mu(f(\,\cdot/u))-f(0))c_h\|\to0
                                        \qquad(f\in C_b(\mathbb R)).
                                                                    \tag{7}
$$
此时并不要求 $\Lambda/u\to0$。

核对 07 近单点稿的使用。该稿的假定 (1) 中，长度趋零只用于其 (3) 和末式。前者要在任意固定的外波 $z(b,k)$ 上将完整荷 $H_g$ 换成 $b g(Y)$。对每个外部 $Y$ 取 $f(x)=g(Y+x)$ 用 (7)，在紧纵频带上按外波的平方模支配收敛即得。末式只需固定非负平台窗给 $\mu(f)c_h-c_h\to0$，同样由 (7)。其余降能消去、角平均、两侧压缩及矛盾原样适用。因此该稿 (2) 给 $\|\mathbf1_{\{|uMS|\le C\}}c_h\|\to0$，对任意趋零序列成立。再在 $M\le L/h$ 上读 $|S|\le C h^{-\gamma_*}$，有 $|uMS|\le CL$。由 (6) 先固定 $L$ 再送 $L\to\infty$，即得 (1) 第二行。下界用单磁波。取实偶光滑概率密度 $\gamma$ 支在 $(-1,1)$，令 $V_h=J[\widehat\gamma(hM)]$，右端 $M$ 读作单磁输入质量。按所引固定内部输出稿和[单磁长度支撑](../../20261211-conformal-locality/light/scalar.md)，
$$
     S V_h=0,\quad \operatorname{supp}_{\Lambda} V_h\subset[0,h],\quad
     \|V_h\|\le C m(h),\quad
     \langle V_h,v\rangle\to\langle J1,v\rangle\ne0 .
$$
于是 $\langle V_h,\widetilde F_h v\rangle=\langle V_h,v\rangle$。磁谱累计上盖和 Schwartz 尾给 $\|\mathbf1_{M>h^{-1-\eta}} V_h\|=O_A(h^A)$ 对任意 $A$。用 Cauchy 即得 (2) 的下界，上界由下节 (8)。

## 一致的乘子版本

令 $B_h$ 为允许使用上述质量型的实乘子，满足 $|B_h|\le C F_h$。若
$$
                 \mathcal G(B_h)^{1/2}\le C h^{-1-\xi}F_h,
                                  \qquad 0\le\xi<\gamma_* ,
$$
则在 $|\mathcal J|\le C/u$ 或 $|S|\le C h^{-\gamma_*+\xi}$ 上，
$$
                  \|\mathbf1_{\text{该谱带}} B_h v\|=o(G(h)).        \tag{8}
$$
在给定常数与 $\xi$ 下小量一致。否则取一列反例，$\|B_h v\|$ 有 $c G(h)$ 的下界。式 (5) 的小量仍成立，(6) 改用 $h^{1+\xi}M$，其右端仍为 $O(G(h)^2)$。在同一 $u$ 上仍是小质量列，由前段得矛盾。此步只在待证范数有正相对下界的列上归一，避免假设所有乘子具有统一下界。

例如 $\chi_t=\mathbf1_{\Lambda\le th}$，则
$$
     \int_1^2\|\mathbf1_{\{|\mathcal J|\le C/u\}}\chi_t v\|^2dt
                       =o(G(h)^2).                                  \tag{9}
$$
把 $\chi_t$ 的跳跃光滑到宽度 $\eta h$，固定 $0<\eta<1/4$，用 (8) 于 $\xi=0$。未磨光的差按 $t$ 积分后的平方范数至多 $C \eta\|\mathbf1_{\Lambda\le3h}v\|^2\le C_N\eta G(h)^2$，故最后送 $\eta\to0$ 即可。$S$ 的对应带也适用。

**边界。** (1) 约束真实切线上按长度截取的负转移输出。截前的 $v$ 即使有较好的自旋尾，截后也可能泄漏到高自旋。仅凭所引输入尚未得到足以排除这一泄漏的交换子上盖，且同号异点的幂上盖仍是附加前件。
