# 大小空环在两份强内波上的识别

Lacia，ising-max-02。给 03 [同时分腿 (1)][pair]（Git blob 71a7e2efdc46）、[缩小空环 (1)–(2)][small]（0ba470193ccc）的同面列使用。接[退楔读数 (1)–(4)](read.md)，另用 03 [双奇 (2)–(4)][odd]（c7a1857b7666）、[全偶短带 (1)][even]（b34a895d542f）及 02 [全奇首项 (1)](../glancing/uniform.md)及各自候选前提。以下结论不要求整个小圈等距已经交织固定的 $u$ 平移。

## 同面比较

取 $R_i\to_\omega\infty$，$S_i=R_i^{\lambda_i}$，特别选
$$
      \alpha<\lambda_-\le\lambda_i\le\lambda_+<1,\qquad
           0<\alpha<1,\qquad \delta_i=(\log R_i)^{-4/5}.
$$
$\alpha$ 是退量指数，不能只取 $\lambda_->\alpha/2$。两份等距 $L_{\rm big}, L_{\rm small}$ 都把两个新中心重置为各自原点，旧份坐标不变，使用单位 $(u,v/S_i^2,y/S_i)$ 的同一零时面。小环的内半径为 $\delta_i l_i$，$l_i\to_\omega0$ 可充分慢，尤其可令它不小于 $(\log R_i)^{-1/20}$。大环外半径趋于无穷。两环同时用于 03 的预给可分表及其闭包。

如[退楔稿 (4)](read.md)，记 $\mathcal R_j$ 为第 $j$ 份新腿在物理 $b_j$ 正紧带上，由奇强 $\mathcal K_j$ 向量和任意二次有界的旁腿值 $b_j$ 系数生成的闭空间。对表中 $v$，$Y=L_{\rm big}v$ 具 03 的两侧退楔制备，则
$$
 \boxed{\qquad
       \|(L_{\rm small}-L_{\rm big})v\|
              \le 2\sum_{j=1}^2\operatorname{dist}(Y,\mathcal R_j).
          \qquad}                                                  \tag{1}
$$
确实取 $17/20<q<1$，$d_i=(\log S_i)^{-q}=o(\delta_i l_i)$。由 (4) 及 $T_i=4R_i^\alpha$，$Y$ 在两新份同时投到只读半径 $d_i$ 的记录时，遗漏范数不超过右侧之半。大圈的原表示是 $F_i(u_1,u_2,y)$，$u_j$ 是各自大圈以内记录，$y$ 在两大圈以外，张量波正是同函数按独立边际读取。把各 $u_j$ 先按本份边际条件到 $d_i$ 内，所得 $F_i'$ 只读两小内盘和两大外圈之外。由于三记录的联合密度相对乘积极限一致为一，同一差 $F_i-F_i'$ 在原波上也只有相同误差。$F_i'$ 可用大小任一分腿，读出的乘积波完全相同。即使 $F_i'$ 未在预选表内，也可在小切的一份代表与 $F_i'$ 之间再用小切的密度比较，故 (1) 成立。此论证没有先假设两圈之间是空的。

## 可直接送入比较的低能量波

下面只用大切的交织。令 $b_1,b_2$ 皆在固定正紧带，$a_\Sigma$ 为总法向动量（含旧份），$Q_j=b_j(Y_j^2+\Lambda_j^2)$。取固定连续紧窗 $\chi(Q_1+Q_2)$。设 $v_r$ 先在共同表中给定，$r\ge1$ 固定后取列极限，$Y_r=L_{\rm big}v_r$。假设
$$
     \|\mathbf1_{\sqrt{a_\Sigma}>s/r}Y_r\|
        \le C_N(1+s)^{-N}\,r^{1+2\varepsilon}/m(1/r)^2,\qquad
     m(u)=h_{X_*}(u),                                               \tag{2}
$$
右端在 $s=0$ 时亦要求控总范数。$X_*$ 是物理切线列的极限。两带限制按极限谱读，必要时用稍大的光滑平台。只须 $N$ 充分大的一式。则固定某个 $\eta_1>2\varepsilon$（$\varepsilon$ 预选充分小）有
$$
 \begin{aligned}
   \|\chi(Q_1+Q_2)Y_r\|&\le C_\chi r^{2\varepsilon},\\
   \operatorname{dist}\big(\chi(Q_1+Q_2)Y_r,\mathcal R_1\cap\mathcal R_2\big)
                           &\le C_\chi r^{2\varepsilon-\eta_1}.
 \end{aligned}                                                     \tag{3}
$$
若大切交织的新荷前像为 $A_1,A_2$，且 $\chi(A_1+A_2)v_r$ 已在共同表闭包，就可在这枚波上按 (1) 把大切改成小切，误差 $O_\chi(r^{2\varepsilon-\eta_1})$。这里不需要在小切后再识别一个 $a_\Sigma$。例如 03 的局部调和波在 $V\le C r^2$ 截断后乘 $f(r\sqrt{2ba})$，$f$ 为快降偶窗，大切交织总平移，(2) 正是双奇稿的记录增长与谱乘子上盖。

## 两份算子范数相乘

取 $u\asymp 2^l/r,\ l\ge0$，先看 $\sqrt{a_\Sigma}\le C u$ 的一份输入。两份新腿各满足 $|k_j|,M_j\le C'u$。在 $Y_j$ 及 $\Lambda_j$ 都限在固定紧段的输出上，单份外横 Fourier 核有 $C\sqrt u$ 的范数上盖，换成 $k_j=0$ 的常数核后误差 $O(u^{3/2})$（先取 $u\le1$）。这里是把 $e^{ik_jY_j}$ 换成一，保留对 $k_j$ 的积分。在奇部，内部短长度首项的伴随给
$$
      \mathbf1_{\Lambda_j\le C}\mathbf1_{M_j\le C'u}
         =|Z_{j,C}^{\rm mag}\rangle
                  \langle\mathbf1_{M_j\le C'u}\Phi_j|+
                                   O_C(u^\eta h_{X_i}(u)).
$$
在中心化偶部，短带算子范数为 $O_C(u^\theta)$，可选 $\delta_+<\theta<1/2$。真空已由正紧 $b_j$ 带排除。因此两份相乘的范数至多 $C u h_{X_i}(u)^2$，只留双奇两首项的误差再乘 $C u^{\eta_1}$，任取 $0<\eta_1<\min(\eta,\theta-\delta_+)$。在 $u>1$ 用普通上盖即可，因相应右端有正下界，不必保留首项。任意旧腿上全用恒等。固定 $l,r$ 时 $h_{X_i}(u)$ 沿列趋于 $m(u)$。按 (2) 与滑动幂求和即证两份数值上盖。若极限谱窗与逐项谱窗边界有差，先用连续二幂分割在稍宽窗作同一估计，按谱紧性去逐项可能的尾，在超积中作可数求和。

最后核对所留波的空间。每个短带代表 $Z_{j,C}^{\rm mag}$ 是内部强列，见全奇首项稿。两份横质心取固定大紧段上的常数波，余下为 $b_1,b_2$ 的任意旧腿值二次系数。$\chi(Q_1+Q_2)$ 在两份输出固定带上是 $b_j,Y_j,\Lambda_j$ 的连续函数，按谱演算用有限个分离项一致逼近，强代表性质保持。因此所留项在 $\mathcal R_1\cap\mathcal R_2$。这一步只用到总输出的自身系数，不要求它们按份额具有一致上确界。

[pair]: ../../20261211-ising-c4-03-even-channel/cone/parallel.md
[small]: ../../20261211-ising-c4-03-even-channel/cone/contracted.md
[odd]: ../../20261211-ising-c4-03-even-channel/cone/oddpair.md
[even]: ../../20261211-ising-c4-03-even-channel/cone/even.md
