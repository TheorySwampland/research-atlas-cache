# 不同扫面方向的同面记录耦合

ising-03，Lacia。采用[扫面 (1)–(7)](sweep.md)、[有序场耦合 (1)–(5)](order.md)、[真面切向公式 (1)](../plane/joint.md)及所列候选输入。和[端点弦](chord.md)相比，这里保留任意多份不同磁窗的读数。取同一条实际磁切线 $X$，真面 $P=m^\perp$，$\xi=X|_P$，面内单位方向 $e$。

## 两枚端点与记录范围

取 $a<b$，$f\in C_c^\infty(P)$ 非负非零，支在 $a<e\cdot p<b$。令
\[
           D=D_-\cup D_+,\qquad
           D_-=\{p:e\cdot p<a\},\quad D_+=\{p:e\cdot p>b\}.
\]
取 $g\in C_c^\infty(D_+)$ 非负非零。固定偶光滑紧支概率密度 $\varphi$。写
\[
        h_\epsilon(p+s m)=h(p)\epsilon^{-1}\varphi(s/\epsilon),
        \qquad \xi_\epsilon(h)=X(h_\epsilon).
\]
$n=\lambda e+\kappa m$ 是任意单位法向，$\lambda>0$。用[双端测度](sweep.md)取有限正测度
\[
       d\nu_{n,\epsilon}^g
           =\lambda^{-1} f_\epsilon(x)g_\epsilon(z)\,d\mathcal B_n,
       \qquad \eta_\epsilon(h)=\widehat X(h_\epsilon),\quad h\in C_c^\infty(D).
\]
先用可数非负生成测试并补有理线性关系。只要求 $\epsilon/\lambda$ 足够小，使 $f_\epsilon$ 在扫面方向严格介于两个外半面加厚后的时间之间。门槛由支撑间隔和 $\varphi$ 决定。允许法向随 $\epsilon$ 变。

本页比较的真面参考测度是
\[
  d\nu_0^g(\xi)= 2\iint f(p)g(q)\,e\cdot(q-p)\,
                           k(p,q)M_1(dp)M_1(dq)\,d\pi(\xi)
 \tag{1}
\]
用[同面双端](../plane/chain.md)的单位。取 $\eta_0=\xi$。

**结论**

* $\nu_{n,\epsilon}^g$ 的总质量与 $\eta_\epsilon(g)$ 的推前都与 $n$ 无关，且分别趋于 $\nu_0^g$ 的总质量及 $\xi(g)$ 推前，后一收敛在全变差下成立。极限质量严格正。
* 在 $\nu_{n,\epsilon}^g$ 下，$\eta_\epsilon$ 在 $D$ 上有分布版本。在任意 $H^{-\sigma}_{\rm loc}(D)$，$\sigma>1$，其律随 $\epsilon\downarrow0$ 紧。对任一子列极限 $\nu$，可以在同一耦合中保留 $s=\eta(g)$，使
\[
 \boxed{\begin{gathered}
    X^-\le\eta\le X^+ \quad\text{于 } D_+,\qquad
          X^+\le\eta\le X^- \quad\text{于 }D_-,\\
    \operatorname{Law}(s,X^\pm)
      \le {\bf1}_{\{\pm(\xi(g)-s)>0\}}\,
                      (-\xi(\partial_e f))_\pm\,ds\,d\pi(\xi) .
 \end{gathered}} \tag{2}
\]
  这里两份 $X^\pm$ 是整个 $P$ 上的分布。两边的上盖对所有角度及子列相同。$\nu_0^g$ 在 $D$ 的限制也有同样结论。
* 对可数多份所述极限，包括不同倾角和不同趋零列，各自除以总质量后，可同一份普通真面记录 $\xi$ 及一份归一化的 (1) 同时耦合，使每份记录在 $D$ 上与 $\xi$ 只相差一份局部有限有号测度 $\nu'$，且对每个 $K\Subset D$、每个 $\delta>0$，
\[
                |\nu'|(B_r(p))\le C_{K,\delta} r^{2-\beta-\delta}
 \tag{3}
\]
  对 $p\in K$、充分小 $r>0$ 成立。允许各份常数不同。这里多份耦合不要求所有 $s$ 的取值相同，(2) 是另一项带 $s$ 的逐份断言。

## 有正厚度时的精确消去

给定 $k$ 枚面窗 $h_j$，每枚支在 $D_\pm$ 之一且非负，记 $\tau_j=\pm1$ 为其所在半面的符号。取 $Y_\epsilon=\xi_\epsilon(g)$、$\rho_\epsilon=-\xi_\epsilon(\partial_e f)$。对任何有界、偏导有界的 $C^1$ 实函数 $F$，有
\[
 \begin{aligned}
 E[\rho_\epsilon F(Y_\epsilon,(\tau_j\xi_\epsilon(h_j))_j)]
  ={}&\int F_0\,d\nu_{n,\epsilon}^g
                    +\sum_j\int F_j\,d\nu_{n,\epsilon}^{h_j}.
 \end{aligned} \tag{4}
\]
右边在 $\eta_\epsilon$ 上用同样的有号坐标。$h_j$ 在 $D_+$ 时用 $g$ 的定义换成它。在 $D_-$ 时交换前后两端，即正权 $\lambda^{-1}(h_j)_\epsilon(x) f_\epsilon(z)$。这条式子是[扫面 (2)](sweep.md)的直接结果。负侧位置的负号被测试的负号抵消。还须对左侧核对除以 $\lambda$，有
\[
 \partial_n f_\epsilon=
        \lambda(\partial_e f)_\epsilon+
        \kappa f(p)\epsilon^{-2}\varphi'(s/\epsilon).
\]
第二项在关于 $P$ 的反射下奇，其余全部原场读数不变，故配对为零。这是每个允许的正厚度下的精确等式，不能先对第二项按绝对值计费。

按[有序耦合 (2)](order.md)，在正厚度下便得到 (2) 对应的夹逼，普通记录换成 $\xi_\epsilon$，上盖密度使用 $\rho_\epsilon$。可保留普通场全平面的坐标，在 $D$ 内给出有序条件即可。特别
\[
   (\eta_\epsilon(g))_*\nu_{n,\epsilon}^g(ds)
             =E[\rho_\epsilon{\bf1}_{Y_\epsilon>s}]\,ds,\qquad
   \nu_{n,\epsilon}^g(1)=E[\rho_\epsilon Y_\epsilon].
 \tag{5}
\]
后式也可由 (1) 所用的无权双端均值核直接算。按[端点弦末节](chord.md#压到另一张面)的增量估计，$Y_\epsilon,\rho_\epsilon$ 各与 $\epsilon=0$ 的对应读数只差 $O(\epsilon^{1-\beta})$ 于二次空间。由两份 $\rho$ 均值零，在每个密度的指示内减去 $\mathbf1_{0>s}$。于是两密度的一次差至多
\[
          E[|\rho_\epsilon-\rho_0||Y_\epsilon|]
                    +E[|\rho_0||Y_\epsilon-Y_0|]
                         = O(\epsilon^{1-\beta}).
\]
由 $K_0(d)=-K_X'(d)/d>0$，极限质量为
$\iint f(p)g(q)\,e\cdot(q-p)K_0(|q-p|)\,d^2p\,d^2q>0$。

## 直接在真面核对

取面内光滑紧支速度 $v$，在 $f$ 支撑邻域恒为 $e$，在所用外部各窗支撑邻域为零。在[真面切向公式 (1)](../plane/joint.md)取
\[
      \Psi=\xi(f)\, F(\xi(g),(\tau_j\xi(h_j))_j).
\]
切向作用只留 $E[\xi(\partial_e f) F]$。双端分部式中只留第一窗与其余各窗的两种次序，因 $v$ 在所有外部支撑上恒零。对 $p$ 在 $f$ 内、$q$ 在外窗内，权恰为 $e\cdot(p-q)$，所以移一个负号得到 (4) 的 $\epsilon=0$ 式，各端的正权为 (1) 或用 $h_j$ 且把 $e\cdot(q-p)$ 换成绝对值。可先取截断的 $\xi(f)$ 和光滑 $F$。截断项的同窗二阶权因 $v$ 常值为零，其余混合项只用一致有界一阶导及分离核。故由支配收敛允许所述 $F$。这证明 (5) 的零厚度版本及其有序夹逼，无需识别桥在薄片上的多窗极限。

## 取子列与共同耦合

在正厚度的 (2) 中，普通端点相对于 $\xi_\epsilon$ 的密度有一致所有有限阶上盖。用的是有序耦合稿的分段插值，$Y_\epsilon,\rho_\epsilon$ 的普通律高矩由 Wick 及同窗二点给出。对任意支在固定紧片的实测试 $h$，只要 $|h|\le1$，则
\[
       \sup_{\epsilon,n}\int |\eta_\epsilon(h)|^q\,d\nu_{n,\epsilon}^g
                   \le C_{K,q},\qquad 1\le q<\infty .
 \tag{6}
\]
非负测试直接用 (2) 的厚度版及普通端点二次密度上盖。一般测试可在每侧分别加减固定非负光滑上盖，拆成有限个非负窗。用包括这些窗的可数族即可。局部化取三角基的实虚部，按[面记录稿 (2)](window.md)同样的可和平方权，得在所有所述负阶空间紧。对 $\xi_\epsilon$ 的普通读数也可这样处理，配合面增量即有 $\xi_\epsilon\to\xi$ 的分布收敛。$D$ 外的普通端点局部紧性同样由密度上盖得到。

三份记录及 $s$ 联合取子列。有序性在光滑测试拓扑下闭。上盖测度可先对 $s$ 取连续紧支测试，再把包含指示的 $ds$ 积分先算，界面 $s=\xi(g)$ 不留原子。普通记录的收敛及密度的一致高矩给出上盖测度的极限，得到 (2)。两份普通边际对 $\pi$ 绝对连续。因此按[有序耦合 (4)](order.md)的球质量证明，$\eta$ 与 $X^+$ 在两侧都满足 (3)。再按该稿 (5) 在整面将 $X^+$ 与普通 $\pi$ 耦合，按共同边际拼接。对可数多份用同一普通场作条件独立拼接即得 (3)。若需要比较相反的平面方向 $-e$，先交换端点与时间方向。

## 固定正厚度的体版本

更简单地，在同一方向取任意非负非零光滑紧支体窗 $F,G$，在时序上有正间隔，$F$ 较早。用 $F(x)G(z)\mathcal B_n$ 作为记录律。在 $F$ 时间支撑的最小闭区间以外，同时取早侧负窗、晚侧正窗，直接以 $\rho=-X(\partial_n F)$、$Y=X(G)$ 用[扫面 (2)](sweep.md)。得与 (2) 相同的两侧有序夹逼。以 $G$ 为锚改用反向时间也成立。故在任一组上述开区上，标记记录可与普通体场耦合，差为 (3) 中换成 $3-\beta-\delta$ 次幂的局部测度。两种锚各自给出一份耦合，未主张可保留同一对全体场端点。

这些结论没有给 $\nu_{n,\epsilon}^g$ 全部坐标的极限唯一性。它们在各实际切线内部给出共同耦合及其误差类型，不含跨伸缩的同类耦合。
