# 样本附近权重的有界密度与过渡区可和性

Lacia，`ising-02`。在三维临界最近邻 Ising 的伸缩不变概率、增广网、翻号偶、正光向动量与正质量部分，采用本端[样本微分式 (3)–(5)](../ray/weight.md#样本函数的微分式)、07 [密度 (2)–(4)](../../20261211-ising-c4-07-radial-comparison/commutator/density.md#读数与两个方向)及各自候选上游。若采用[逐条拆回](../ray/pair.md#原测试在单条切线上的输入)提供的同一组图条件，可逐实际切线使用。以下的数量上盖保留测试向量的常数，未给任意谱控制权同一上盖。不要求条件概率离散或恰有两个位置。

## 结果

写 $p$ 为居中位置的共同谱概率，$\sigma_u$ 为向量 $u$ 的平方谱测度，$d\pi=d\sigma_u(p)\,dp(x)$。固定 $1/2<s<1$，$u$ 取自[分数阶稿 (3)](../ray/weight.md#两个对易子所需的分数阶)在该阶数的普通稠密测试。令 $\chi$ 为实光滑紧窗，$0\le\chi\le1$，原点邻域恒一。给定 $0<d\le1$，记
$$
    W_d=p(\chi_d),\qquad
    R_d=p(\chi_d(1-\chi_d)),\qquad
                      \chi_d(y)=\chi((y-x)/d).
$$
实光滑紧支 $g$ 在一枚区间上满足 $g'=1$。取非负光滑紧窗 $q(x)$ 及 $0<d_0\le1$，使在 $x\in\operatorname{supp}q,\ d\le d_0$ 时 $x$ 和 $\operatorname{supp}\chi_d$ 均在此区间内部。再置
$$
             L=1-p(g'),\qquad
              d\tau=q(x)^2\eta(L)^2 d\pi,
                   \qquad \eta\in C_c^\infty((0,\infty);\mathbb R).
$$
这枚截断要求权重的变动相对于整份概率仍非退化。可以令 $g'\le1$ 且在指定区间外稍远处为零，先取平顶正部，在远处补足负积分再取原函数即可。若有另一个隔开的正质量块，可让 $g'=0$ 在该块，使 $L$ 有正下界。

对任意闭内段 $I\Subset(0,1)$，令 $\alpha=2s/(2-s)$。对所有 $d\le d_0,\ w\in I,\ 0<\ell\le1$，有
$$
 \boxed{\qquad
      \tau\{|W_d-w|\le\ell,\ R_d\le\ell\}
                                      \le C\ell\,d^{-\alpha} .
         \qquad}                                                    \tag{1}
$$
上盖还满足
$$
   \boxed{\qquad
        \sum_{\ell=2^{-j},\,j\ge0}
        \frac{\tau\{|W_d-w|\le\ell,\ 2\ell\le R_d\le4\ell\}}{\ell}
                                      \le C d^{-\alpha} .
         \qquad}                                                    \tag{2}
$$
常数可依赖 $s,u,\chi,g,q,\eta,I,d_0$。$s$ 可任意接近 $1/2$，故可用任意 $\alpha>2/3$，不主张测试常数在端点一致。每个固定 $d$ 上，$(W_d)_*(\mathbf1_{\{R_d=0\}}\tau)$ 的密度在内段有上半连续代表，局部上盖 $C d^{-\alpha}$。这加强固定正间距的权重读数。对任意谱权，只能直接传递零测集的结论。

## 同时移动观测中心

用[样本微分式](../ray/weight.md#样本函数的微分式)的 $\mathcal C_g$。其位置速度为 $v(y)=yg'(y)-g(y)+p(g)$，权变化为 $-(g'(y)-p(g'))$。$g$ 在所用区间仿射，因此 $v(y)=v(x)$ 在小窗上成立，所有差 $y-x$ 的速度为零。于是
$$
                \mathcal C_g W_d=-L W_d,\qquad
                \mathcal C_g R_d=-L R_d .                            \tag{3}
$$
$g$ 的图常数不依赖 $d$。$\mathcal C_g L$ 与 $\mathcal C_g q$ 也有一致上盖。

取光滑非负概率核 $\rho$，支在 $[-2,2]$，在 $[-1,1]$ 有正下界。取实光滑非增 $\zeta$，在 $[0,1]$ 恒一，在 $[2,\infty)$ 为零。对固定 $w\in I$，写
$$
 \begin{gathered}
         \rho_\ell(v)=\ell^{-1}\rho((v-w)/\ell),\qquad
           A_\ell=\int\rho_\ell(W_d)\zeta(R_d/\ell)d\tau,\\
         P_\ell=\tau\{|W_d-w|\le4\ell,\ R_d\le2\ell\}.
 \end{gathered}
$$
令 $\varphi$ 为 $\rho_\ell-\rho_{2\ell}$ 从负无穷起的原函数，支在 $|v-w|\le4\ell$，上确界至多二。取 $\ell$ 小于仅依赖 $I$ 的固定常数。将
$$
               F=q(x)^2\eta(L)^2
                     \frac{\zeta(R_d/\ell)\varphi(W_d)}{L W_d}
$$
用于两份样本公式，分母以固定光滑函数在有效支撑外延拓。令 $H_F=\int F\,dp(x)$。由 (3) 得
$$
 \left|\int \zeta(R_d/\ell)\varphi'(W_d)\,d\tau\right|
     \le C\left(\|H_F u\|_s+\sqrt{P_\ell}\right),
        \qquad \|\cdot\|_s=\|(1+M^2)^{s/2}\cdot\|.                   \tag{4}
$$
说明右端的小量。对 $\zeta$ 求导只付 $R_d/\ell\le2$，固定窗及分母的导数均由常数乘 $|q\eta|$ 在该支撑的积分控制，故可用 $\sqrt{P_\ell}$。样本微分式 (4) 中的 $\|F\|_\infty$ 在这里也可换成这种界。确实按 07 [密度稿 (3)](../../20261211-ising-c4-07-radial-comparison/commutator/density.md#读数与两个方向)，抽样点权的零阶改变量为有界系数乘 $F$ 的积分，含 $Ju$ 的一项由 $\|H_Fu\|\le C\sqrt{P_\ell}$ 控制。余下是固定的 $(1+M^2)^{-s/2}J G(g)u$ 配 $(1+M^2)^{s/2}H_F u$，$G(g)=p(g)$，正是 (4) 首项。所有函数在每个固定 $d,\ell$ 时允许由光滑读数逼近，如本端样本微分稿的二元核论证。

## 一次图与密度递推

由 $0\le\chi\le1$ 及二阶导数有界，$|\chi'|^2\le C\chi(1-\chi)$，分别用于 $\chi$ 和 $1-\chi$ 即得。因而对 $W_d,R_d$，样本偏导的模及位置变分导数在 $L^2(p)$ 的范数均至多 $C d^{-1}\sqrt{R_d}$。在 $\zeta$ 或其导数的支撑上，$R_d\le2\ell$。$F$ 对两读数求偏导均至多付 $C/\ell$，保留因子 $q^2\eta^2$。故
$$
          \|H_F u\|\le C \sqrt{P_\ell},\qquad
             \|H_Fu\|_1^2\le C\left(1+\frac{P_\ell}{d^2\ell}\right).
                                                                    \tag{5}
$$
第二式用[样本微分稿 (5)](../ray/weight.md#样本函数的微分式)。对外层 $x$ 偏导在 $dp(x)$ 下平方积分，对变分导数先用 Jensen 再在 $dp(x)dp(y)$ 下积分，故读数导数项仍有 $P_\ell$。零阶项和固定窗导数单独用常数上盖。

因核与截断均在内段有正下界，$P_\ell\le C\ell A_{4\ell}$。由 (4)–(5) 插值得
$$
 \begin{aligned}
     |A_\ell-A_{2\ell}+B_\ell|
                 &\le C d^{-s}\ell^{(1-s)/2}\sqrt{1+A_{4\ell}},\\
    B_\ell&=\int \rho_{2\ell}(W_d)
              \left(\zeta(R_d/(2\ell))-\zeta(R_d/\ell)\right)d\tau\ge0 .
 \end{aligned}                                                      \tag{6}
$$
确实右端中的插值项至多为
$C P_\ell^{(1-s)/2}(1+P_\ell/(d^2\ell))^{s/2}$。这一估计只需 $s<1$ 即可按二幂求和。

置 $U_\ell=\sqrt{1+A_\ell}$，略去 $B_\ell$ 后有
$$
      U_\ell\le \max(U_{2\ell},U_{4\ell})
                                  +C d^{-s}\ell^{(1-s)/2}.
$$
取 $\ell_*=c_I d^\alpha$，$c_I>0$ 固定充分小。对于 $\ell\ge\ell_*$ 用 $A_\ell\le C/\ell$。其余逐次上移至 $\ell\ge\ell_*$，每步至少加倍，故
$$
          U_\ell\le C\left(\ell_*^{-1/2}
                             +d^{-s}\ell_*^{(1-s)/2}\right)
                            \le C' d^{-\alpha/2}.
$$
最后用 $\alpha=2s/(2-s)$。由核下界得 (1)。

把统一上盖代回 (6)，在 $\ell\le\ell_*$ 的二幂上求和，右端至多 $C d^{-\alpha}$。剩余较大二幂直接用 $C/\ell$ 求和。故 $\sum B_\ell\le C d^{-\alpha}$。在 $|W_d-w|\le\ell,\ 2\ell\le R_d\le4\ell$ 时，$B_\ell$ 与 $B_{2\ell}$ 的被积函数合计至少 $c/\ell$，因两份截断差之和为一。得 (2)。

## 固定宽度的密度

固定 $d$，(6) 给出 $A_{2^{-j-1}}\le A_{2^{-j}}+e_j$，其中 $e_j$ 在 $w\in I$ 一致可和。$A_{2^{-j}}$ 关于 $w$ 连续，加入 $\sum_{l\ge j}e_l$ 后为非增列，故极限上半连续。另一方面由正近似单位和支配收敛，$A_{2^{-j}}(w)dw$ 在内段弱收敛于 $(W_d)_*(\mathbf1_{\{R_d=0\}}\tau)$，由 (1) 的统一上盖可认同上述代表。

若小窗内的正质量块与其余位置有间距，能选平顶区覆盖该块且过渡区无质量，则 $R_d=0$ 且 $W_d$ 就是该块的总权。这里上半连续性是对整份 $R_d=0$ 限制后的测度，任意再限制只继承局部上盖。未得到 $d\downarrow0$ 时的统一密度界。
