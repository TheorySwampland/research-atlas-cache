# 紧列的总质量磁谱端无原子

本端 ising-01，Lacia。候选。使用[非零背景删图预算 (1)–(8)](tilt.md)、[局部首根余量][boundary]以及[固定盒磁荷 (2)][silent]的上游输入。用 $|v|$ 表正窗的质量。由 (7) 到 (9) 可直接用[标量证明 (1)](scalar.md)后跳至[最后一步](#用两次相反的方向读相位)。本页所列另一证明用[共标双窗 (1)–(2)][marker]和[背景预算 (9)](tilt.md)。

## 结论

沿用[短距传递 (1)–(4)][transfer]的共同短距极限对 $(Z_i,W_i)$，$m(X,Y)=1$，反向 $D=m(Y,X)>1$。假定全尺度两侧二点平方根一致可比，按 $g_{Z_i}(1)=1$ 校准。允许相同的空间平移和伸缩以及校准后的闭包。若非负有界紧支体窗 $v_i$ 满足
$$
      F_{W_i}(v_i)\le1,\qquad |v_i|=1,\qquad
      \lim_{R\to\infty}\limsup_i |v_i\mathbf1_{Q_R^c}|=0 ,
$$
则
$$
 \boxed{\quad
    \lim_{t\uparrow1}\limsup_i (1-t)J_{Z_i}(t v_i)=0 .
       \quad}                                                       \tag{1}
$$
$Q_R$ 为半宽 $R$ 的立方盒。支撑的直径不用一致有界。结合[极值紧列 (1)](../rank/tight.md)，在[谱端 (1)](../rank/endpoint.md)的这一场对和子窗族上即得 $A=0$。确实按极值子窗的质量半径移位伸缩，再用 $g_{Z_i}(r_i)|w_i|=1$ 校准，磁荷除以质量和首根不变，详见[固定盒稿末段][silent]。若 (1) 成立，固定 $u>0$ 时先用 $a_{v_i}(\epsilon_i)\le a_{v_i}(u)$，再令 $u\downarrow0$ 即得矛盾。

本稿分两步。先给任何小的 $\eta>0$，把疑似正原子的紧列换成有一份局部良好子窗的列，余窗质量至多 $\eta$。随后用这一子窗的正、负两个微扰排除正原子。第二步的总质量上盖可以依赖 $\eta$。

## 固定盒代换与未动的外部

反设 (1) 失败。用[单腿正分式][odd]取谱测度弱极限及子列使
$$
      L_U(t)=\lim_i J_{U_i}(t v_i),\qquad
      p=\lim_{t\uparrow1}(1-t)L_Z(t)>0,\qquad U=Z,W .
$$
这里 $p$ 按 $1/(1-t)$ 的系数记。若最初只有接近一的变参数读数有正下盖，离开一的固定谱段贡献趋零，故弱极限仍带正原子。抽取场对极限 $(Z,W)$ 和质量弱极限 $\nu$，后者为概率。下文只用一列递增至无穷、边界均为 $\nu$ 零集的盒 $Q_R$，所有关于 $R$ 的极限均沿此列。

按[慢网格选取][contact]使用一列趋零的网格，将 $v_i$ 在整格 $I$ 上的限制记为 $v_{i,I}$，$\rho_I=\mathbf1_I/|I|$ 为均匀重铺的概率密度。对 $U=Z,W$ 取有效输入的系数极限
$$
 \begin{aligned}
      \sum_I J_{U_i}(t v_{i,I})\rho_I&=\sum_{k\ge0}t^{2k+1}\nu_{i,U,k},
           &\nu_{i,U,k}&\rightharpoonup\nu_{U,k},\\
      0\le\nu_{U,k}&\le\nu,\qquad \nu_{U,0}=\nu,
           &j_U(t)&=\sum_{k\ge0}t^{2k+1}\nu_{U,k}.
 \end{aligned}
$$
记 $v_i^R$ 为只保留整格位于 $Q_R$ 的源。由[固定盒磁荷 (2)][silent]的同一系数论证，对每个 $R$ 和 $0<t<1$，
$$
 \begin{gathered}
          t\nu\le j_Z(t)\le j_W(t),\\
       L_U^R(t):=\lim_i J_{U_i}(t v_i^R)
          = \sum_{l\ge0}P_{2l+1,U}(j_U(t)|_{Q_R}),
       \qquad F_W(j_W(t)|_{Q_R})\le1 .                              \tag{2}
 \end{gathered}
$$
$P_{2l+1,U}$ 是 $J$ 在零点的相应齐次项，正测度上的定义用[固定测度稿 (1)][charge]。实质是先在零点传递每个固定阶，再按正系数求和和磁荷半径公式取得 $F_W$ 上盖。这里只调用固定盒稿 (2) 的代换，没有用到其无原子结论。

说明各盒可共用网格。按[小窗代换 (3)–(6)][replace]及[慢网格选取][contact]，每一步可在一只更大的固定盒内对原窗限制选格，使所需的 $P^{-\gamma}$、$A_{r,P}$、$P^3 B_r$ 均小，$P\to\infty$、$Pr\to0$，且重铺源满足[三点细层条件 (2)][charge]。这些上盖对保留任意整格的源仍有效。固定每只盒时，重铺的细层条件还可直接按该盒内 $\nu$ 的重铺来选。具体地，先规定有限个候选二幂层，后取 $i$ 充分大，使这些层上除小比例平移外所有格的质量与 $\nu$ 的差任意小，在该步所用的有限多个固定盒上均如此。按[慢网格稿][contact]在固定层先用重铺的密度上盖控制更细尾，所余有限层再取足够精确的质量和场对逼近。只保留整格的 $\nu$ 重铺由稍大固定盒的 $\nu$ 重铺上盖，对每个固定盒都能按[磨光和半径][charge]的重铺估计送细层尾到零。各步先照顾前若干盒再对角选列即可。$v_i$ 在更大盒外的其余格定义相同的输入系数，不参与该步的误差估计。由 $\nu_{i,U,k}\le\sum_I v_i(I)\rho_I$ 可提取上面的共同弱极限。限制整格和直接限制到 $Q_R$ 的系数极限相同，由边界零质量即得。

另有
$$
                          L_U^R(t)\longrightarrow L_U(t)
                                    \quad(0<t<1).                  \tag{3}
$$
这里不能只因外部质量小就断言端点附近的读数接近。对实源先用[实磁荷导数上盖][replace]，$|Q_{U_i}(y v_i)-Q_{U_i}(y v_i^R)|\le y|v_i-v_i^R|$ 对每个 $y\ge0$ 成立。两侧的 $J$ 在单位圆盘有共同的紧开上盖，且 $J(i y v)=iQ(yv)$，故由解析唯一性得到 (3)。

写 $\sigma_U=\sum_k\nu_{U,k}$。每个 $Q_R$ 上由 (2) 及[三点能量下盖][energy]知 $\sigma_U$ 有限，且
$$
       \sigma_Z\le\sigma_W,\qquad
       F_W(\sigma_W|_{Q_R})\le1,\qquad
       F_Z(\sigma_Z|_{Q_R})\le1,\qquad
       j_U(t)\le t\sigma_U .                                       \tag{4}
$$
这里用固定紧支正测度从下传递 $F$ 和共同磨光传递两场序。不要求 $\sigma_U$ 在全空间质量有限。

## 只改一个盒子

现在固定 $\eta>0$，选 $R$ 使 $\nu(Q_R^c)<\eta/4$。记
$$
          \sigma=\sigma_Z|_{Q_R},\qquad
          E_i=v_i-v_i^R,\qquad E_i^M=v_i^M-v_i^R\quad(M>R).
$$
按[三点势大集][charge]取递增的 $h_l=\sigma|_{A_l}\uparrow\sigma$，可要求 $A_l$ 与 $Q_R$ 边界有正距，因为 $\sigma$ 对 $\nu$ 绝对连续。对每个固定 $l$，$h_{l,\epsilon}=h_l*\varphi_\epsilon$ 的小球首根倒数在 $\epsilon\downarrow0$ 时一致变小，两场皆然。取同一紧支非负光滑近似恒等核。先选 $l_0$ 使 $|\sigma-h_{l_0}|<\eta/4$。

固定 $l\ge l_0$。取 $\epsilon_i\to0$ 足够慢，使对各固定 $M>R$，
$$
 \begin{gathered}
       b_i=h_{l,\epsilon_i}+E_i,\qquad b_i^M=h_{l,\epsilon_i}+E_i^M,\\
       \lim_i J_{U_i}(t b_i^M)
          =\sum_{n\ge0}P_{2n+1,U}
                \big(t h_l+j_U(t)|_{Q_M\setminus Q_R}\big)
                       \qquad\text{先在零点附近}.                   \tag{5}
 \end{gathered}
$$
同时在实现列上，$h_{l,\epsilon_i}$ 和 $h_{l_0,\epsilon_i}$ 的小球首根倒数满足[背景预算 (1)](tilt.md)的最后一行。确实固定 $\epsilon$ 时先传某些固定半径的有限球覆盖，再随 $\epsilon\downarrow0$ 增加所需半径。用稍大球作上盖，边界只切有界密度。也可确保 $F_{U_i}(h_{l,\epsilon_i})\le1+o(1)$，由固定磨光传递和 (4)。

核对 (5)。先固定 $\epsilon$ 足够小，磨光窗与外部整格保持正距。用[代换 (3)–(6)][replace]于 $h_{l,\epsilon}+E_i^M$，同一网格仍可用。外部各项由整格限制上盖，内外近邻项最终为零。固定磨光窗自己的 $P^3 B_r$ 至多为 $C_\epsilon P^3 r^3 g_{U_i}(r)$，可在选格时令该量趋零，因 $P$ 可先固定再取足够细的格。其 $A_{r,P}$ 由 $O(Pr)$ 内的 $g$ 积分上盖。内窗每格的 $F$ 一致趋零，故其输入系数只留一次项 $h_{l,\epsilon}$。两份重铺的三点细层尾都一致可控，固定 $\epsilon$ 时也可直接用内外分离。然后送 $\epsilon\downarrow0$，固定阶输入由[磨光弱连续性][charge]传递到 (5)。所用紧盒内的外部输入系数由 $\nu$ 上盖，内窗与外部正距仍在；两者的三点范数及细层条件也可分别检查。全窗的 $F$ 有共同上盖，由 $F(E_i)\le1$ 和首根次可加性即可。对可数个 $M$ 与固定阶作对角选择，得到 (5)。由 (4)，右端的输入在 $0<t<1$ 时至多为 $t\sigma_U|_{Q_M}$，故右端的非负系数级数收敛半径至少为一。

## 防止局部替换后出现磁荷漏看的早根

固定 $l$ 的上述选列满足
$$
                      \limsup_i F_{U_i}(b_i)\le1 .                  \tag{6}
$$
若沿子列 $F_{U_i}(b_i)>1+\delta$，先取充分大的固定 $S>2R$，能在 $[S,2S]$ 选半宽将 $b_i$ 切成内外两份，跨域二点积至多 $C_l g_{U_i}(S)$。事实上均匀选半宽，距离 $r$ 的一对跨面概率至多 $\min(1,r/S)$。由 $F_{U_i}(b_i)\le3$ 及[球质量上盖][energy]，固定第一点，按二幂距离求和至多
$$
                C\sum_{r} g_{U_i}(r)\min(1,r/S)
                              \le C' g_{U_i}(S) .
$$
再付总质量 $|b_i|\le|\sigma|+1$。所用滑动上幂小于一，下幂为正。外份由 $E_i$ 上盖，首根倒数至多一。故取 $S$ 充分大，由[分块 (1)][block]知内份首根倒数至少 $1+\delta/2$。它又被一枚固定 $M>2S+1$ 的 $b_i^M$ 上盖。

由于 $h_{l,\epsilon_i}$ 的一致局部小和 $F_{U_i}(E_i^M)\le1$，在某个固定小球尺度上，$b_i^M$ 的局部首根倒数至多 $1+\delta/4$。于是将 $b_i^M$ 除以自身的首根倒数，满足[局部首根余量][boundary]的单场假设。该稿“强源保留在本盒内”末段给磁荷首极点留数共同正下界。对有界密度可逐项先用正核磨光，局部余量以稍大球传递，固定有限阶系数和根由紧开收敛传回；所需下盖可直接在每个固定阶取极限。由单腿正分式，$P_{2k+1,U_i}(b_i^M)\ge c_{l,M,\delta}(1+\delta/2)^{2k+1}$，常数与 $k$ 无关。这与 (5) 中每个固定阶的收敛及右端半径至少为一矛盾，证明 (6)。

故 (5) 也在所有 $0<t<1$ 成立。现在送 $l\to\infty$。对 $Z$ 侧，(5) 右端的下极限至少为 $L_Z^M(t)$，因为 $t h_l\uparrow t\sigma\ge j_Z(t)|_{Q_R}$。这里固定紧盒内从下传递各阶，可先用[实磁荷导数上盖][replace]及共同小盘在共同磨光下传递，或用[固定测度的弱连续性][charge]，各输入均由同一固定测度 $\sigma_Z|_{Q_M}$ 上盖。又 $b_i\ge b_i^M$，由正系数和 (3) 可按 $l$ 取新对角列，得到全窗磁荷极限至少为 $L_Z(t)$。具体地，先对可数个 $M$ 和有理 $0<t<1$ 保留 (5) 的精度、(6) 的首根上盖，再用总质量上盖取全窗的谱测度弱极限。对角选取时也保留 $h_{l_0,\epsilon_i}$ 在两场上的一致局部小条件，$l_0$ 始终固定。

综上可把原窗换成一列 $f_i=h_i+e_i$，使
$$
 \boxed{\begin{gathered}
      F_{W_i}(f_i)\le1,\qquad |f_i|\le C_\eta,\qquad |e_i|\le\eta,\qquad
       (f_i,h_i)\ \text{满足两场的背景预算 (1)},\\
      \widetilde L_U(t)=\lim_i J_{U_i}(t f_i),\qquad
      p_U=\lim_{t\uparrow1}(1-t)\widetilde L_U(t),\qquad
                       p_W\ge p_Z\ge p>0 .
 \end{gathered}}                                                    \tag{7}
$$
这里 $h_i$ 取 $h_{l_0,\epsilon_i}$，余窗由外部原窗及内窗良集之差组成，质量上极限小于 $\eta/2$。可在每个固定试验上将两份窗以同一光滑核再作任意精细的卷积，并将两份同时除以 $\max(1,F_{W_i}(b_i))\to1$。卷积不增 $F$，$h_i$ 的小球条件按稍大球传递，有限个磁荷读数的精度可逐项保留。这样 (7) 中均为光滑窗，最后的 $p_W\ge p_Z$ 使用[短距正值序 (4)][transfer]。常数 $p$ 自最初反设给定，独立于 $\eta$。

## 两个谱宽内留下同一方向

固定 $\eta<p/2$ 和 (7) 的列。对 $U=Z,W$ 分别取[共标双窗矩阵 (1)–(2)][marker]，以下暂略去 $U$。令 $T_i$ 为自伴矩阵或紧自伴算子，$P_i$ 为 $h_i$ 块投影，$b_i$ 改表其磁标向量。于是
$$
    \|T_i\|\le1,\quad \|b_i\|^2=|f_i|\le C_\eta,\quad
    \|(I-P_i)b_i\|^2=|e_i|\le\eta,\quad
    J_{U_i}(t f_i)=\langle b_i,t(I-tT_i)^{-1}b_i\rangle .
$$
$T_i$ 对 $b_i$ 的谱测度在 $[-1,1]$ 取弱极限，其在 $1$ 的质量为 $p_U$。写 $L_i(a)=\mathbf1_{[1-a,1]}(T_i)$。对趋零的一列公共连续半宽 $a$，先取共同子列使 $\|L_i(a)P_i L_i(a)\|$ 均有极限，再令 $a\downarrow0$，记所得极限为 $\alpha_U\in[0,1]$。因此存在共用的
$$
      0<\delta_i^-\ll s_i\ll\delta_i^+\to0,\qquad
           L_i^\pm=L_i(\delta_i^\pm),
$$
使两份 $\|L_i^\pm b_i\|^2$ 都趋于 $p_U$，两份 $\|L_i^\pm P_i L_i^\pm\|$ 都趋于 $\alpha_U$。这里 $\ll$ 表左项除右项趋零。确实逐步选比值趋零的两个连续半宽，取足够晚的 $i$，再取两者几何平均为 $s_i$。整个选择在固定 $\eta,R,l_0$ 后作，允许 $C_\eta$ 很大。

由
$$
          \|L_i^+ b_i\|\le
              \|L_i^+P_i L_i^+\|^{1/2}\sqrt{C_\eta}+\sqrt\eta
$$
得 $\alpha_U>0$。由[背景预算 (9)](tilt.md)，有单位向量 $w_i\in\operatorname{ran}L_i^+$ 使
$$
      L_i^+ P_i L_i^+=\alpha_U w_iw_i^*+o_{\rm op}(1),
                   \qquad \|(I-L_i^-)w_i\|\longrightarrow0 .
$$
第二式用两边再压缩到 $L_i^-$ 后范数仍趋于 $\alpha_U$。再取子列定义
$$
 \boxed{\quad
       p_{1,U}=\lim_i|\langle w_i,b_i\rangle|^2,\qquad
       p_{0,U}=p_U-p_{1,U}\in[0,\eta] .
       \quad}                                                       \tag{8}
$$
确实 $V_i=L_i^+-w_iw_i^*$ 为正交投影，$\|V_iP_i\|^2=\|V_iP_iV_i\|\to0$。于是 $\|V_i b_i\|\le o(1)\sqrt{C_\eta}+\sqrt\eta$。该步只付余窗的原质量，不要求它的局部首根有余量。

## 正、负扰动的同一对留数

固定 $\zeta\in\{1,-1\}$，$u>0$，$u\ne\zeta\alpha_U$。则
$$
 \boxed{\quad
    s_i J_{U_i}\left(\frac{f_i+\zeta s_i h_i}{1+s_i u}\right)
            \longrightarrow
       \frac{p_{0,U}}{u}+\frac{p_{1,U}}{u-\zeta\alpha_U}.
       \quad}                                                       \tag{9}
$$
此窗充分晚时非根，沿正射线已经越过的根数恰为 $\mathbf1_{u<\zeta\alpha_U}$。

为证，令 $W_i=(I+\zeta s_i P_i)/(1+s_i u)$，则磁荷是 $W_i^{-1}-T_i$ 的逆在 $b_i$ 上的二次型，已越过的根数是其负惯性指数，后者由 $W_i^{1/2}T_iW_i^{1/2}$ 大于一的特征值数给出。两者均用[共标双窗 (1)–(2)][marker]。有
$$
       W_i^{-1}-T_i=I-T_i+s_i(uI-\zeta P_i)+O_{\rm op}(s_i^2).
$$
在 $I-L_i^+$ 上压缩得下盖 $\delta_i^+/2$，跨块范数为 $O(s_i)$。因此在 $L_i^+$ 上的 Schur 补除以 $s_i$ 后是
$$
          D_i-\zeta\alpha_U w_iw_i^*+o_{\rm op}(1),\qquad
          D_i=(I-T_i)/s_i+uI
                            \quad\text{限制在 }\operatorname{ran}L_i^+ .
$$
跨块余项为 $O(s_i/\delta_i^+)$。$\|D_i^{-1}\|\le1/u$，并在 $L_i^-$ 上与 $u^{-1}I$ 相差 $o(1)$。$w_i$ 及 $L_i^+ b_i$ 在 $L_i^-$ 外的范数都趋于零，后一项由两份谱宽捕捉同一质量。故
$$
       \langle w_i,D_i^{-1} w_i\rangle\to1/u,\qquad
       \langle L_i^+ b_i,D_i^{-1}L_i^+ b_i\rangle\to p_U/u,\qquad
       |\langle w_i,D_i^{-1}L_i^+ b_i\rangle|^2\to p_{1,U}/u^2 .
$$
由秩一逆公式，主项的逆一致有界，惯性由 $1-\zeta\alpha_U/u$ 的符号决定。因此 $o_{\rm op}(1)$ 扰动不改变结论。消掉补空间后，逆二次型的向量修正至多 $O(\sqrt{C_\eta}s_i/\delta_i^+)$，乘 $s_i$ 后余下补空间项至多 $O(C_\eta s_i/\delta_i^+)$。代入秩一逆公式得到 (9)。

## 用两次相反的方向读相位

[全部排名序][transfer]与上述计数给 $\alpha_Z\le\alpha_W$，否则在两值之间的 $u$ 取正扰动即矛盾。预先选 $1<D_0\le D$ 有限，再选 $0<\kappa<1$ 足够小。开始部分替换前即可取 $0<\eta<p/2$ 足够小，使
$$
       D_0\left(\frac1{1+\kappa}-\frac{4\eta}{\kappa p}\right)
                               >\frac1{1-\kappa}.
$$
在 (9) 取 $u=\kappa\alpha_Z$。负扰动两侧都没越过根，由[短距传递 (4)][transfer]有
$$
         \frac{p_{1,Z}}{(1+\kappa)\alpha_Z}
                  \le\frac{p_{1,W}}{\alpha_W}+\frac{\eta}{u}.
$$
正扰动两侧均越过一枚根，且 $W$ 的 (9) 右端取负值，因为
$$
 \begin{aligned}
       \frac{p_{1,W}}{\alpha_W-u}-\frac{p_{0,W}}u
          &\ge\frac{p_{1,Z}}{(1+\kappa)\alpha_Z}-\frac{2\eta}u\\
          &\ge\frac{p_{1,Z}}{\alpha_Z}
                     \left(\frac1{1+\kappa}-\frac{4\eta}{\kappa p}\right)>0 .
 \end{aligned}
$$
第二行用了 $p_{1,Z}\ge p-\eta\ge p/2$。因而充分晚时可以使用负值序，若 $D=\infty$ 已直接矛盾。否则
$$
        \frac{p_{1,Z}}{(1-\kappa)\alpha_Z}
            \ \ge\ D_0
           \left(\frac{p_{1,W}}{\alpha_W-u}-\frac{p_{0,W}}u\right).
$$
这违背 $\kappa,\eta$ 的选择。证明 (1)。

配合[极值紧列](../rank/tight.md)后，得到[支撑归一稿 (1)][silent]三行中 $g_Z(r)$ 全部换成 $1/|v|$ 的版本。通常的紧支正测度可用共同磨光，保持总质量且 $F_W$ 不增，先传每个固定阶磁荷系数，再由 $\lambda^{2k}$ 控制谱端质量。这里只得一致消失，未得指数速率，也未解决排名一致性。

[marker]: ../polar/marker.md
[boundary]: ../walk/boundary.md
[silent]: ../walk/silent.md
[transfer]: ../rank/transfer.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[contact]: ../walk/contact.md
[replace]: ../walk/replace.md
[charge]: ../walk/charge.md
[energy]: ../../20261211-ising-c4-09/limit.md
[block]: ../rank/block.md
