# 真面两侧正报告的平方根和整张量检验

固定本题任一实际切线。采用 05 [预测链式 (1)–(2)][chain]、[直缝 (1)–(2)][slit]，t16w [自由壁臂 (1)][arm]，本端[实场赔率 (3)][odds]、[单面条件传递 (2)–(3)][plane]与 03 [双面传递][slab]及其共同候选前提。真面为 $\xi=\xi_0$，律为 $\pi$，$\mathcal H=L^2(\pi)$，真空 $\Omega=1$，物理半群 $P_s=e^{-sA}$，$\mathcal E(u)=\|\sqrt A u\|^2$。用 $\xi_s$ 记高度 $s$ 的平行面。以下常数对实际切线一致。内积右线性。

本页给两条不同的结论。第一条将高度 $s$ 的任意两份分割搬到**严格位于各自一侧**的零时乘子，保留平方根的整体逼近。第二条用两枚有界算子及低能带算子范数控制**任意有界表**的态误差。两处上盖都与表的行列数无关。高阶图对偶上的无界算子暂不在该假设内。

## 两侧的正测量

面坐标记作 $(x,y)$，取
$$
  L\ge1,\quad 0<d\le1,\quad 0<t\le c_0 d,\qquad
  D_\pm=\{|x|,|y|<L,\ \pm x>d\},\quad H_\pm=\{\pm x>d/2\}.
$$
取 $1<p<3/2$ 为一枚严格自由壁臂幂，允许略减。先固定 $L,d,t$。存在 $s\in[t,2t]$，可同时用于两侧矩形上预先选取的两列逐次细化的有限分割。这些列各自可以生成整张矩形记录。对列中任意两份分割，用 $a_i$、$b_j$ 表负、正矩形的指标函数。令
$$
   q_i=P_s a_i,\quad h_j=P_s b_j,\qquad
   f_i=E[q_i\mid\xi|_{H_-}],\quad g_j=E[h_j\mid\xi|_{H_+}].
$$
各族非负且各自和为一。置 $D_*=L t^{-3/2}$、$\eta=L t^{p-1}d^{-p}$。有
$$
 \boxed{\begin{aligned}
    &\sum_i\mathcal E(\sqrt{q_i})
      +\sum_j\mathcal E(\sqrt{h_j})
      +\sum_{ij}\mathcal E(\sqrt{q_i h_j})\le C D_*^2,\\
    &\sum_i|\sqrt{q_i}-\sqrt{f_i}|^2+
           \sum_j|\sqrt{h_j}-\sqrt{g_j}|^2\le C\eta^2,\\
    &\sum_{ij}|P_s(a_i b_j)-f_i g_j|\le C\eta .
 \end{aligned}}                                                     \tag{1}
$$
第二、三行是 $\pi$ 几乎处处的上盖。也可把每个 $H_\pm$ 换成包含相应 $D_\pm$ 的 $d/3$ 邻域的同侧有界开矩形。**不在** $f_i,g_j$ 上使用任何导数。若要给全部有限可测分割同一 $s$，可再按生成分割在一次空间逼近任意有限分割，平方根在二次空间连续，能量用下半连续性。

### 时间的选择

任意 $u\in[t,2t]$ 时，$\xi_u|_{D_-}$ 与底面联合密度对边际乘积的对数绝对值至多 $C(L/t)^2$。确实切成 $O((L/t)^2)$ 枚直径至多 $t/4$ 的块，给出同一张上面先前各块，逐块用[单面条件比较][plane]即可。也可在原格用相同计数再传分离面。正侧、两侧合并亦然。

先对一枚固定分割，忽略零概率格。令 $q_i(u)=P_u a_i$，则 $q_i(u)\ge e^{-C(L/t)^2} E a_i>0$，可直接使用光滑链式。记
$$
        I(u)=\sum_i E\!\left[q_i(u)
                          \log\frac{q_i(u)}{E a_i}\right].
$$
这是分割与整张底面的互信息。由预测链式、半群在正时间的可微性及 $E q_i'(u)=0$，
$$
             0\le I(u)\le C(L/t)^2,\qquad
                -I'(u)=4\sum_i\mathcal E(\sqrt{q_i(u)}) .           \tag{2}
$$
具体用 $\log q_i$ 测 $Aq_i$，梯度权为 $1/q_i$。这一步最小概率只用来核对定义域，上盖不含它。把 (2) 在 $[t,2t]$ 上积分。细化时 $\sum_i |D q_i|^2/q_i$ 按 Cauchy 逐点非减，故对两列先同时细化再用单调收敛，能选到所述共同 $s$，两侧能量和至多 $C L^2 t^{-3}$。乘积一项由
$$
     \sum_{ij}|D(\sqrt{q_i}\sqrt{h_j})|^2
                         =\sum_i|D\sqrt{q_i}|^2+\sum_j|D\sqrt{h_j}|^2
$$
得到，因 $\sum_i\sqrt{q_i}\,D\sqrt{q_i}=0$。这些乘子皆为固定正高度有界预测的光滑函数。未将有高度的分割指示本身放在型域中。

### 给出真面后的两笔替换

先在原格。逐块给出高度 $s$ 的 $D_-$，每块直径至多 $t/4$。比较两种条件分布，一种给出完整底面，另一种只给出底面的 $H_-$。两者都保留此前已经读到的上面各块。对当前整块记录，这两种条件分布的对数密度比绝对值至多
$$
                             C(t/d)^p .                             \tag{3}
$$
确实整块包含在以它正下方为心、半径 $4t$ 的半盒内。在半径 $c d$ 以内，底面已完整给出。外部改变的整组记录在这盒外。由共同实场的端点赔率，删去两种条件共有的钉扎站，邻接作用归到共同实场，撤实场后用零场接线二点。将内端扩大到小半盒，外端移到大半盒的侧顶壁，半盒内至底面为自由壁，恢复先前上面各块被删去的站只增大零场上盖。因此严格壁臂给 (3)。也可用 05 [直缝 (2)][slit]中小盒至水平保护半径的第一段，取底面无缝。内端在一张平行面，外端可以是整个底面余部。原格上的交叉比给任意两份外图样的比较，再对一份作条件混合就给上述两种分布。

另一次逐块给出 $D_-$，底面始终完整给出，只改变是否额外给出上面的 $D_+$。两矩形相隔至少 $2d$，同一论证仍给 (3)。全部几何在传到切线前固定。小块只读前面完整块，不能以任意合并后的分割当逐步条件。可用 03 [双面强传递][slab]处理已给底面片和上面先前各块，有限矩形并集的证明同该稿末节，先作有限网格和内缩，再去网线。无界底面用框穷尽。对完整给定记录的非负柱测试传递条件联合表与条件边际之积，按可数生成表和单调类恢复 (3)。这样不需在连续场里固定一份例外底面。两侧可交换。

每次 (3) 的相对熵至多 $C(t/d)^{2p}$，由卡方散度的上盖。以每份共同底面为条件，按这组完整块的链式求和，至多 $C (L/t)^2(t/d)^{2p}=C\eta^2$。具体第一笔是给定完整底面时 $D_-$ 的律相对只给 $H_-$ 时的律，第二笔是给定完整底面后两份高度记录的联合律相对条件边际乘积。分割可在整个和式后任意取粗化。用
$\sum|\sqrt q-\sqrt f|^2\le D_{\rm KL}(q\Vert f)$
得 (1) 第二行。第二笔用 Pinsker，再用 $\sum|q_i-f_i|\le 2(\sum|\sqrt q_i-\sqrt f_i|^2)^{1/2}$ 及另一侧同式，得 (1) 第三行。$p>1$ 保证 $\eta$ 在 $d,L$ 固定而 $t\to0$ 时趋零。

## 不随表宽放大的算子检验

仍取同一真面。令 $C,J$ 是有界算子，$C$ 与 $H_+$ 内有界面乘法对易，$J$ 与 $H_-$ 内有界面乘法对易。设
$$
 \begin{gathered}
    \|C\|+\|J\|\le M,\quad M\ge1,\quad
    \|z\|\le M,\quad \|z-J\Omega\|\le e,\qquad
    T=C-J,\quad K=J^*J-\|z\|^2,\\
    P=\mathbf1_{A\le E},\quad E\ge1,\qquad
      \|T P\|\le\varepsilon_1,\qquad \|P K P\|\le\varepsilon_2 .
 \end{gathered}
$$
这里 $P$ 是物理能带投影，和 $P_s$ 不同。允许两份交换只有总二次误差，上述对易性可替换为
$$
    \left(\sum_i\|[\sqrt{f_i},J]\Omega\|^2\right)^{1/2}
       +\left(\sum_{ij}\|[\sqrt{g_j},C]\sqrt{f_i}\,\Omega\|^2\right)^{1/2}
                    \le e' .                                       \tag{4}
$$
在对易情形取 $e'=0$。则
$$
 \boxed{\begin{aligned}
     \sum_{ij}\Big|
       \langle z,P_s(a_i b_j)\,z\rangle
             -\|z\|^2 E_\pi[a_i b_j]\Big|
      \le C_0\Big\{M(e+e'+\varepsilon_1)+\varepsilon_2
                      +M^2(\eta+D_*/\sqrt E)\Big\}.
 \end{aligned}}                                                     \tag{5}
$$
左侧的 $P_s(a_i b_j)$ 是真面乘法。若对易确切或 (4) 在所选的两列上统一，左侧可换为
$$
     \sup_{|b|\le1}\big|
         \langle z,P_s b\,z\rangle-\|z\|^2 E_\pi[b]\big|
$$
其中 $b$ 读取 $D_-\cup D_+$ 的完整记录。确实先在生成分割的有限有界表使用 (5)，再按条件鞅收敛传递。$P_s$ 是 Markov 收缩，配对时 $|z|^2$ 只需一次可积。

### 平方根分列

取任一组列
$$
       (w_\alpha)=(\sqrt{f_i}\,\Omega)_i
              \quad\text{或}\quad
       (w_\alpha)=(\sqrt{f_i g_j}\,\Omega)_{ij} .
$$
范数平方之和为一。由 (1) 中的未改支撑版本 $\sqrt{q_i},\sqrt{q_i h_j}$ 及 $P$ 的谱定义，
$$
          \left(\sum_\alpha\|(1-P)w_\alpha\|^2\right)^{1/2}
                              \le C(\eta+D_*/\sqrt E).
$$
乘积的更换用两次三角不等式，每次另一组的平方根平方和为一。因此
$$
 \begin{aligned}
      \left(\sum_\alpha\|Tw_\alpha\|^2\right)^{1/2}
                   &\le\varepsilon_1+C M(\eta+D_*/\sqrt E),\\
     \sum_\alpha|\langle w_\alpha,K w_\alpha\rangle|
                   &\le\varepsilon_2+C M^2(\eta+D_*/\sqrt E).
 \end{aligned}                                                      \tag{6}
$$
第二行先把两端截到 $P$，其余两笔用列 Cauchy。不需要 $K P$ 本身的范数小。

记 $A_i=\sqrt{f_i}$、$B_j=\sqrt{g_j}$，都是正乘法。逐项有
$$
 \begin{split}
   A_i B_j z-J A_i B_j\Omega
      ={}&A_iB_j(z-J\Omega)
          + B_j[A_i,J]\Omega - B_j T A_i\Omega\\
         &+[B_j,C]A_i\Omega + T A_i B_j\Omega .
 \end{split}
$$
对 $(i,j)$ 取二次和再开方，首项为 $e$ 的上盖，交换误差由 (4)，两个 $T$ 项分别用 (6)。对只有下标 $i$ 的列添上 $B_j$ 不变二次和。故
$$
    \sum_{ij}\left|\|A_iB_j z\|^2-\|J A_iB_j\Omega\|^2\right|
           \le 2M\,[e+e'+2\varepsilon_1+C M(\eta+D_*/\sqrt E)] .
$$
把 (6) 第二行用在 $A_iB_j\Omega$，即得 (5) 中把 $P_s(a_i b_j)$ 和均值同时换成 $f_i g_j$ 的版本。由 (1) 末行和 $\pi P_s=\pi$，换回只多付 $C M^2\eta$。这说明为什么要先把报告搬到同侧，再在 (6) 用共同真面能带。直接以 $q_i,h_j$ 作交换，未获这种小量。

## 正高度读数

令 $F$ 为体场上一枚 $|F|\le1$ 的有界读数，支在
$|x|,|y|\le K_0,\ a\le x_3\le K_0$，其中 $K_0\ge1,\ 0<a\le1$。取 $t\ll d\ll a$，$L\ge 10K_0$。由 (5) 有
$$
 \boxed{\begin{split}
  \big|\langle z,E[F\mid\xi]\,z\rangle-\|z\|^2 E[F]\big|
     \le C_0\big[ &M(e+e'+\varepsilon_1)+\varepsilon_2
                      +M^2(\eta+D_*/\sqrt E)\\
             &+ M^2\big(L d^{p-1}a^{-p}+(K_0/L)^\alpha\big)\big].
 \end{split}}                                                       \tag{7}
$$
这里 $\alpha>0$ 为体臂幂。若用[直缝稿 (2)][slit]的壁臂需再略减 $p$，在本页开头就取该值。先取 $b=E[F\mid\xi_s|_{D_-\cup D_+}]$。由真面 Markov 性，$E[F\mid\xi]=P_s E[F\mid\xi_s]$。给高度 $s$ 面删去缝宽 $2d$ 的竖条及方框外全部资料。按 05 [有限零段的删缝][line]，在整面上确界中，预测的改变至多
$$
           C[L d^{p-1}a^{-p}+(K_0/L)^\alpha] .
$$
具体先给足够大框内除缝外的记录。宽 $O(d)$ 的每个缝块对预测的改变用直缝稿 (2)，在以该块为心半径 $c a$ 内整面只缺该缝，故代价 $C(d/a)^p$。若只在 $L$ 框内逐块计费，可先给出该框外全部资料，在这份背景下加回 $O(L/d)$ 个缝块，同样保有保护半径。最后由[单面条件比较][plane]给尚未加入外框资料时的代价 $C(K_0/L)^\alpha$，与缝和任意矩形背景无关。用 (5) 的整表版本便得 (7)。

**范围。** (5) 适用于任意有限表，(7) 中的 $s$ 是为给定几何选取的同一时间，无需随 $F$ 改变。若 $C,J$ 只在能量图上有界，低能列本身的平方估计不能直接传给未截断乘子；这里保留 (4) 及算子有界的条件。所有步骤为候选输入上的推导。

[chain]: ../../../20261211-ising-c4-05/energy/chain.md
[slit]: ../../../20261211-ising-c4-05/energy/slit.md
[line]: ../../../20261211-ising-c4-05/energy/line.md
[arm]: ../../../20261211-conformal-locality/surface/arm.md
[odds]: ../../box/posterior.md
[plane]: ../../fk/subplane.md
[slab]: ../../../20261211-ising-c4-03-even-channel/trace/slab.md
