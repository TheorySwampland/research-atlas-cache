# 近触法向的公共质量与有界局部磁荷

ising-01 · Lacia。候选。接[外方向的局部阈值 (7)][convex]、[同时发散障碍 (1)][feedback]和[磁荷测度][trim]。本页量词是[总质量谱端 (1)][mass]的场对族，使用同一正单位使 $g_{Z_i}(1)=1$，允许事先逐试验共同平移、换尺度。无须同窗三次严格差。

## 先对法向选开集

设 $0\ne f_i$ 为非负有界紧支体窗，$F_{W_i}(f_i)\le1$，$|f_i|\le A$。取任意一枚 $\lambda_{j_i,Z_i}(f_i)\to1$，令
$$
      \alpha_i(E)=D\log\lambda_{j_i,Z_i}(f_i)[f_i\mathbf1_E] .
$$
这是概率。可换成对同一窗的任意近端排名加权的凸组合，只须所用倒根下确界仍趋一。取场对和局部弱极限
$$
       f_i\,dx\ \rightharpoonup\ \sigma,\qquad
              \alpha_i\rightharpoonup \alpha .
$$
不要求紧，允许极限质量丢失。对任何开集 $O$，有
$$
    \boxed{\quad
       \alpha(O)>0\quad\Longrightarrow\quad
             F_{Z_i}(f_i\mathbf1_O)\longrightarrow1 .
       \quad}                                                     \tag{1}
$$
事实上反设某子列左侧的首根倒数至多 $1-\delta$，取紧盒 $D\Subset O$ 使 $\alpha(D)>0$ 且边界 $\alpha$ 零测。取其一枚稍大开盒 $D'\Subset O$，也取零边界，并令 $\alpha(D'\setminus D)<\delta\alpha(D)/4$。令
$$
      h_i=f_i\mathbf1_D+(1-\delta) f_i\mathbf1_{(D')^c}.
$$
每个固定充分小的盒至多遇到一份，故局部阈值至多 $1-\delta$。但 $D\log\lambda_{j_i}(f_i)[h_i]$ 的下极限至少为 $1-\delta+\delta\alpha(D)/2$，与[外方向稿 (7)][convex]矛盾。关键是盒大小先固定再送 $i$。

## 公共质量周围的冷盒

设 $\alpha,\sigma$ 有非零公共部分，即存在非零 $\nu\le\alpha,\sigma$。只需要在极限上有公共部分，不要求各行共同密度有任何正下盖。则可再取一列，存在一枚固定开盒 $Q$ 满足
$$
   \boxed{\qquad
       \nu(Q)>0,\qquad
            \sup_i J_{W_i}(f_i\mathbf1_Q)<\infty .
     \qquad}                                                       \tag{2}
$$
在此 $F_{W_i}(f_i\mathbf1_Q)<1$，可舍去有限项。可要求 $Q$ 内原窗质量有正下盖，且对一份正 $\nu$ 质量的点集，其中每点的每个开邻域都满足 (1)。

为证明，先取 $t_i\uparrow1$，使对前 $i$ 枚有理开盒，只要对应限制窗在 $W_i$ 的首根前，其 $t_i$ 倍的荷至少为原荷的一半。若限制窗恰在根上，要求其 $t_i$ 倍的荷至少为 $i$。这由[单根][simple]、[局部余量下的磁荷留数][boundary]和正系数成立。每份固定有界密度的局部首根倒数一致变小，可先用正磨光传递该留数下盖。沿子列使每枚有理开盒上的 $J_{W_i}(t_i f_i\mathbf1_O)$ 都在扩充非负实轴有极限。记 $E$ 为全部具有有限极限的有理开盒之并的补集。每个碰到 $E$ 的开集内都含一枚碰到 $E$ 的有理开盒，故 $E$ 的每个紧子集都是[同时发散集][feedback]。

由[球质量上盖][energy]，$\sigma(Q_r(x))\le C/g_W(r)$，可先对开盒传递再略扩。因而 $\nu(E)=0$，否则限制在一枚紧子集再归一即违反[同时发散障碍 (1)][feedback]。这给 (2)。若不希望使用根上严格性，取任何预定 $t_i\uparrow1$，则同一证明直接给 $t_i f_i$ 的 (2) 和 (1)，原法向概率不变。

令 $\mu_i$ 为 $W_i$ 中 $f_i\mathbf1_Q$ 的[均分磁荷测度][trim]，取其在闭盒上的弱极限 $\mu$，有限性由 (2)。$\sigma|_Q\le\mu$ 且对任何子盒 $D\Subset Q$，
$$
              J_{W_i}(f_i\mathbf1_D)\le\mu_i(D).
$$
存在常数 $C_0<\infty$、集合 $A_0\subset Q$，$\nu(A_0)>0$，使对每个 $x\in A_0$，任意充分小的 $r$，只避开 $\mu+\sigma$ 充电的边界，就有
$$
 \boxed{\begin{aligned}
  &F_{Z_i}(f_i\mathbf1_{Q_r(x)})\longrightarrow1,\\
  &\limsup_i\frac{J_{W_i}(f_i\mathbf1_{Q_r(x)})}
                         {|f_i|_{Q_r(x)}}\le C_0,\qquad
    \lim_{r\downarrow0}\limsup_i
           g_{W_i}(r)J_{W_i}(f_i\mathbf1_{Q_r(x)})=0 .
 \end{aligned}}                                                    \tag{3}
$$
确实对 $\nu$ 几乎处处，$\mu(Q_r(x))/\sigma(Q_r(x))$ 有有限极限，由局部有限测度的微分定理和 $\nu\le\sigma$。另在 $\sigma$ 几乎处处，$g_W(r)\sigma(Q_r(x))\to0$，由[三点能量][energy]的局部有限性及二幂层求和。该能量可先在固定盒上沿格点距离截断传递，再令截断距离趋零。限制到 $\nu$ 的支撑及比值上盖固定的一份正质量子集，得到 (3)。每个固定这样的盒中，原质量有正下界，且大侧谱的负一次矩 $\int(1-\lambda^2)^{-1}\,d\eta_{W_i,f_i|_{Q_r}}/|f_i|_{Q_r}$ 也由同一个 $C_0$ 上盖于上极限。故所选盒内两侧首根都趋一，而大侧的端点原子比例在这些盒上也消失。

## 允许删去高磁荷站的条件

若另有 $\alpha_i$ 在 $Q$ 内相对 $f_i\,dx$ 一致绝对连续，给定任意 $C_i\uparrow\infty$，可选子窗 $v_i$ 支于 $Q$，使
$$
        F_{Z_i}(v_i)\to1,\qquad
               J_{W_i}(u)\le C_i |u|\quad(0\le u\le v_i).
                                                                    \tag{4}
$$
确实从 $f_i\mathbf1_Q$ 中去掉 $d\mu_i/d(f_i\,dx)>C_i$ 的部分。所去质量至多 $\mu_i(Q)/C_i\to0$，故所去法向趋零。在 (1) 证明的 $D$ 内用删后的限制，远端补窗不变，仍有同一矛盾。$\mu_i$ 的密度可由正系数逐阶给出，最后 (4) 用 $u$ 在原窗上的比例积分这一密度，由各次磁荷对非负方向导数的单调性。若只知极限测度有公共部分，不应把微观站上被删比例当成极限上的同一比例。(3) 也没有断言全部子窗都满足一个固定的 $C_0$。

[convex]: convex.md
[feedback]: ../terminal/feedback.md
[trim]: ../terminal/trimming.md
[mass]: ../rank/mass.md
[energy]: ../../20261211-ising-c4-09/limit.md
[simple]: ../terminal/measure.md

## 软化首根的符号勘误

讨论中曾把下式的 $H_\epsilon$ 误作 $F_W$ 的下界，相关的极值推论须撤回。正确结论如下。对非零正窗和 $0<\epsilon<1$，以首根前的解定义
$$
                 J_W(f/H_\epsilon)=\frac{|f|}{\epsilon H_\epsilon}.
$$
写 $M=|f|$，单腿正分式给
$$
         \frac1{\epsilon}
          =\frac1M\int\frac{H_\epsilon^2}{H_\epsilon^2-\lambda^2}
                                                \,d\eta_{W,f}(\lambda),
     \qquad F_W(f)<H_\epsilon\le\frac{F_W(f)}{\sqrt{1-\epsilon}} .
                                                                    \tag{5}
$$
积分从首根右侧的无穷严格降到一。故最大化 $F_Z/H_\epsilon$ 倾向选择大侧磁谱端较轻的方向。设 $v=f/H_\epsilon$，$\gamma(E)=D_{v\mathbf1_E}J_W(v)/D_vJ_W(v)$，$A=D_vJ_W(v)/J_W(v)>1$。隐函数求导得
$$
        D_{f\mathbf1_E}\log H_\epsilon
              =\frac{A\gamma(E)-|f|_E/M}{A-1}.
$$
若改为最大化 $(F_Z+H_\epsilon)/F_W$，在允许双向重加权的驻点，记 $\alpha_U(E)=D_{f\mathbf1_E}\log F_U(f)$，则
$$
        F_Z(f)\alpha_Z(E)+H_\epsilon D_{f\mathbf1_E}\log H_\epsilon
                              =(F_Z(f)+H_\epsilon)\alpha_W(E).
$$
因此不能从后一驻点推出 $\alpha_Z=\gamma$。这些是条件恒等式，不断言极值存在。

还有一条判断何时能应用 (2) 的简单检验。先对光滑窗用[双窗单标 (2)][marker]，再以同核正磨光传递到有界密度。对 $v\mathbf1_E,v\mathbf1_{E^c}$ 作分块，令标向量为 $b$，$u=(I-T)^{-1}b$。两块的 $\|u_j\|^2$ 正是两份剂量导数，$\|b_j\|^2$ 是两份裸质量。由 $J_W(v)=\langle b,u\rangle$ 分块 Cauchy，
$$
     \frac{J_W(v)}{\sqrt{|v|D_vJ_W(v)}}
       \le \sqrt{\gamma(E)\,|v|_E/|v|}
                     +\sqrt{\gamma(E^c)\,|v|_{E^c}/|v|}.
$$
若左端有正下界，取 $E$ 为 $\gamma$ 相对裸质量概率密度不超过一的部分，即得两概率公共部分有正下界。要传给 (2)，仍需把该公共部分与 $\alpha_Z$ 联系起来，并在质量单位内保留非零局部极限。直接对所有近触窗取大侧端点磁谱比例的下确界还会受稀释。给近触窗添一份支在极远处、总质量任意大而首根倒数至多 $1/2$ 的宽窗，两窗的交叉二点可任意小，首根由[两窗式 (1)][block]保持近触。对固定次数的磁荷，用实磁荷一次上盖即可将旧窗的影响按新质量归一后消去。具体地，在正虚参数上增量由剂量乘旧窗质量上盖，单位小盘内由单腿正分式取正规族，故所有固定阶的归一差趋零。宽窗的极限谱支在 $[0,1/2]$，全窗再同除以大侧首根倒数只改趋一因子。这个零下确界本身不能排除真正的局部接触。

[marker]: ../polar/marker.md
[block]: ../rank/block.md

[boundary]: boundary.md
