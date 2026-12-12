# 长度幂界的对偶和小虚度常数的下盖

Lacia，题定模型，逐枚实际磁切线。用 t16v [短真长度 (1)–(2)][length]、02 [角尾 (1)–(3)、(6)][angular]、[本端远横增益 (1)][trade]、t16w [窄窗 (1)][central]各自的候选前提。只在最后一项另用[本端质心窗 (A)、(B)](central.md)及 07 [全正虚度 (1)–(2)][sector]。写
$$
  M=\text{全内部质量},\quad S=\text{静止自旋},\quad
           B=M\vee |MS|,\quad \kappa=\Lambda^2=\mu(x^2).
$$
以 $\beta_0>0$ 记短长度稿的指数，不是磁滑动上幂 $\beta$。记 $U=J[(m^2+z)^{-j}]$，$j\ge1$ 固定，$z$ 在正紧段，$J$ 是磁嵌入，$m$ 磁质量，$A_q=\mu(\cos qx)$。下文均可对切线一致使用。

## 全部自旋

令 $0<b<\beta_0$，$\gamma$ 取 02 角尾 (2) 的有效幂或该式可用的任一较小正幂。则
$$
 \boxed{\quad
    \|M^{-s}\kappa U\|\le C_s,\qquad
                 0<s<\frac{b\gamma}{b+\gamma}.
 \quad}                                                             \tag{1}
$$
若先投到任意固定的有界自旋带，右端门槛可取 $b$。特别是 $J^*\kappa U$ 直接有 $m^{-s}$ 图，$s<b$。这些结论都不需要假设首项为一。按 t16w [Mellin 稿 (7) 之前][mellin]，在磁权平均的指数 $d=1/2+\delta$ 下，只要 $0<s<\min(\delta,b)$，其中的 $F$ 至少可以延拓到 $|\Im z|<1+s$。这里仍未越过所需的 $1+\delta$。

由短长度 (2) 取对偶，有
$$
    \|B^{-b}v\|\le C_b\|\Lambda^b v\|,
                    \qquad v\in\operatorname{Dom}\Lambda^b .         \tag{2}
$$
确实在 $B$ 的紧正带 $g$ 上，用
$\langle B^{-b}g,v\rangle
  =\langle\Lambda^{-b}B^{-b}g,\Lambda^b v\rangle$
及原式。$U$ 的真长度各阶正矩由[单磁余弦支撑][scalar]与预解波的指数余弦尾给出，故可取 $v=\kappa U$。若 $0<t<1/4,\ L\ge4$，先按 $M\le t,\ |S|\le2L$ 用 (2)，再按角尾 (2) 去掉其余，得到
$$
        \|\mathbf1_{M\le t}\kappa U\|
           \le C\left((Lt)^b+(\log L/L)^\gamma\right).
$$
取 $L=4t^{-b/(b+\gamma)}$ 并对质量二幂段求和得 (1)。磁权上的 $F$ 只用磁投影版本，在该稿所给
$-F(\zeta-i)=\widehat v_e(\zeta)/\widehat u(\zeta)$ 上用低端负图及高端正一阶图，按开带内紧段 Cauchy–Schwarz，最后用偶性。

还可同时取小参数极限。设
$$
           v(q)=2q^{-2}(1-A_q)U,\qquad 0<q\le1 .
$$
对 (1) 所给任一 $s$，有 $\epsilon_s>0$ 使
$$
        \boxed{\qquad
             \|M^{-s}(v(q)-\kappa U)\|
                               \le C_s q^{\epsilon_s}.
               \qquad}                                             \tag{3}
$$
对固定自旋带仍可用 $s<b$。先由 02 角尾稿 (3) 得 $\|v(q)-\kappa U\|\le C q^\gamma$（若用别的角尾幂，同时缩小到该式的有效幂）。而 $0\le2q^{-2}(1-A_q)\le\Lambda^2$ 给 $\|\Lambda^b v(q)\|\le C_b$。为对 $v(q)$ 一致使用 (1)，只须核对角尾。取任意大 $L$。当 $q\le C_0\log L/L$ 时用普通差及 $\kappa U$ 的角尾；其余用 02 [除法后取小参数][angular] 中，$M\le1$ 时对 $|S|\ge2L$ 的 $C q^{-C}e^{-c qL}$ 上盖。$C_0$ 取充分大吸收该负幂即可。$q$ 离零时同一复零点公式给指数尾。因此 $M^{-s'}v(q)$ 在 $s<s'<b\gamma/(b+\gamma)$ 一致有界，普通范数与之谱插值得 (3)。这里用的是 $M\le1$ 的角尾，未把 $|S|$ 在全质量上限制。

## 一份位置样本

记 $P_h=\mu(\mathbf1_{|x|\le h})$。对每个
$0<a<\beta_0/(2+\beta_0)$，有
$$
              \boxed{\quad \langle U,P_h U\rangle
                          \le C_a h^a,\qquad 0<h\le1.\quad}         \tag{4}
$$
令 $D=\mu(\min(1,x^2))$，取短长度稿的固定 $d_*>0$ 使
$Q_{r,d_*}=\mathbf1_{\{\mu([-r,r])\ge1-d_*\}}$ 满足其 (1)。对 $0<r\le1$，
$$
      \langle U,P_h U\rangle
           \le \| Q_{r,d_*} U\|^2
                   + d_*^{-2} r^{-4}\langle U,P_h D^2 U\rangle .
$$
右侧次项由 t16w 窄窗稿给任意 $\lambda<1$ 的 $C_\lambda r^{-4}h^\lambda$。取 $b<\min(\beta_0,1)$。首项为 $O(r^{2b})$，因 $S U=0$，$M U$ 有界，由短长度稿 (1) 对 $B$ 分带求和即可。取 $r=h^{\lambda/(4+2b)}$ 得 (4)。$\beta_0$ 可一开始缩到小于一，事实上磁质量和余弦支撑迫使 $\beta_0\le\delta_+$，见下段。

具体地，取偶 Schwartz 函数 $f$，余弦支撑固定，$f(0)=1$。则 $J f(m/R)$ 真长度支在 $\Lambda\le C/R$，普通范数 $O(h_Y(R))$。它与 $V=J[(m^2+1)^{-1}]$ 的配对趋于 $\langle\Phi,V\rangle>0$，用谱支配即可。于是 $\|\mathbf1_{\Lambda\le C/R}V\|\gtrsim h_Y(R)^{-1}$。若 $\beta_0>\delta_+$，对 $\delta_+<b<\min(1,\beta_0)$ 用前段真长度分带上盖将给矛盾。

## 主项全一时的变比排除

取 $K$ 如[质心窗稿](central.md)，令所有 $c_j$ 为一。固定 $0<\eta$ 小于 07 [全正虚度稿][sector]给出的共同余幂。在 $0<d\le1$ 记分子归一时的代价
$$
 C_Y(d)=\sup_{0<u\le1}
      \frac{\|\mathbf1_{M\le u}
          (A_1J[(1+m^2/d)^{-1}]-\Phi)\|}
                        {h_Y(u) u^\eta} .
$$
此处 $Y$ 取单枚实际切线。令 $a_0=\beta_0/(2+\beta_0)$，则任意
$$
            0<\xi<\frac\eta2
                          \frac{\delta_++a_0/2}{\delta_+-a_0/2}
$$
都满足
$$
 \boxed{\quad
     \lim_{\ell\downarrow0}\ell^\xi
              \sup_{Y\in K,\ d\in[\ell/4,\ell]} C_Y(d)=+\infty .
 \quad}                                                            \tag{5}
$$
特别地将余项中的 $u^\eta$ 换成 $(u/\sqrt d)^\eta$，只会去掉临界指数中的 $\eta/2$，仍需额外的严格负幂。这里没有证明各个 $C_Y(d)$ 的增长一致，或给出实际变比估计的上界。

取任意 $Y\in K$，$V_t=J[(1+m^2/t^2)^{-1}],\ V=V_1$。以固定非负概率密度 $\psi$ 光滑紧支于 $(1,2)$，令
$$
           L_R=\int_1^2\psi(y) A_{Ry}\,dy,\qquad R\ge2 .
$$
由 (4) 对 Schwartz 窗分层及 Cauchy，对所有 $0<t\le1$，
$$
 \begin{aligned}
  |\langle V_t,L_R V\rangle|
       &\le C_a h_Y(t) (t/R)^{a/2} R^{-a/2},
                                             \qquad 0<a<a_0 .
 \end{aligned}                                                      \tag{6}
$$
确实 $|L_R|\le\mu(|\widehat\psi_c(Rx)|)$，两腿各放一个乘子平方根。对 $V_t$ 换元后频率为 $R/t$。

令 $C(R)$ 为 (5) 的上确界，$\ell=R^{-2}$。在 (6) 中对每个 $q=Ry$ 取 $d=q^{-2}$，以 $Y^{[q]}$ 的 $C_{Y^{[q]}}(d)$ 换回 $Y$。在 $0<L\le R$ 上，
$$
     \|\mathbf1_{M\le L}(A_q V-\Phi)\|
              \le C(R) h_Y(L)(L/R)^\eta .
$$
在 $M\le t$ 和 $t<M\le R$ 的二幂带与 $V_t$ 配对。在 $M>R$，$A_q V$ 的普通范数一致，$\Phi$ 用质量累计上盖分带。由于 $2\delta_++\eta<2$，合得
$$
       |\langle V_t,L_R V-\Phi\rangle|
           \le C n_Y(t)
              \left(C(R)(t/R)^\eta+(t/R)^{2-2\delta_+}\right).
                                                                    \tag{7}
$$
对 $A_q V$ 的高尾可直接用 $V_t$ 在此的范数
$C(t/R)^2 h_Y(R)$，$h_Y(R)\gtrsim1$。又 $\langle V_t,\Phi\rangle\asymp n_Y(t)$。固定 $b_1$ 满足
$$
         0<b_1<a/(\delta_+-a/2),\qquad t=R^{-b_1}.
$$
由 $h_Y(t)\gtrsim t^{\delta_+}$，(6) 为 $o(n_Y(t))$。代入 (7) 得 $C(R)\gtrsim R^{(1+b_1)\eta}$，令 $a,b_1$ 逼近容许上端即得 (5)。若只想排除一个指定变比的上盖，只需对这份平均及所选 $t$ 要求 (7) 的右端为 $o(n_Y(t))$，不要求全输出逐点上盖。

[length]: ../../20261211-tangent-uniqueness/harnack/rotation/length.md
[angular]: ../../20261211-ising-c4-02-entropy/front/angular.md
[trade]: ../mirror/trade.md
[central]: ../../20261211-conformal-locality/marginal/central.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md
[mellin]: ../../20261211-conformal-locality/light/mellin.md
[sector]: ../../20261211-ising-c4-07-radial-comparison/pole/sector.md
[atom]: ../../20261211-ising-c4-02-entropy/infinite/exclude.md
