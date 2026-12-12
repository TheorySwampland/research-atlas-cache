# 分离横位置的独立质心

ising-max-03，Lacia。对[纵位 (1)–(3)](reach.md)的实际切线列及同一光面，用本端[分裂振子 (1)](split.md)、08 [真荷谱紧 (1)–(5)][tight]、02 [二阶型 (1)–(3)][mass]及 t16w [两端 (1)–(4)][ends]的候选前件。这里沿**横向**分离，纵位在所取尺度上可以全部等于零。

## 极限空间

固定 $n\ge2$，横中心 $c_{j,i}$ 满足
$$
         |c_{j,i}|\le C R_i,\qquad
         |c_{j,i}-c_{l,i}|\ge c R_i\quad (j\ne l),\qquad
                         R_i\to_\omega\infty .
$$
全横位置 $y$ 包含质心。定义
$$
      d_i(y)=\min_j |y-c_{j,i}|,\qquad V_i=H_{d_i^2},
      \qquad H_g=b\int g(y)\,dp(y) .
$$
$\mathcal P$ 取物理能量谱紧超积中 $V_i$ 也谱紧的部分。取 $1\ll N_i\ll R_i^2$，每个中心用纵位 $\xi=v/N_i$、横位 $x=y-c_{j,i}$ 读两端测量 $\rho_j$，写
$$
       b_j=\rho_j(1),\quad G_j=\rho_j(x),\qquad
       \mathcal P_0=\{z\in\mathcal P:
                    \ \rho_j(\xi\ne0)z=0\ \ (1\le j\le n)\}.
$$
在正紧 $b$ 带读，最后可穷尽。$b_j$ 包含两个无穷纵端，横向只取有限 $x$。在 $\mathcal P$ 有
$$
       \sum_j b_j=b,\qquad \sum_j\rho_j(x^2)\le V,
$$
$V$ 为 $V_i$ 的极限。若 $z$ 有纵位稿 (1) 的制备，则自动在 $\mathcal P_0$。以下不要求 $\mathcal P_0$ 内其它向量仍有此制备。

## 结论

在 $\mathcal P_0$ 上，$b_j$ 与平移及各个 $G_l$ 强对易。以 $G_j(t)=e^{ita}G_j e^{-ita}$ 记 $u$ 演化。则
$$
  \boxed{\quad e^{irG_j}e^{isG_l(t)}
        =e^{-irst\,\mathbf1_{j=l} b_j}
                            e^{isG_l(t)}e^{irG_j}
               \qquad(r,s,t\in\mathbb R) .\quad}                    \tag{1}
$$
在每份非零 $b_j$ 的指标集合固定的谱部分上，存在对应的独立横动量 $k_j$ 和非负自伴 $a_{\rm int}$，满足
$$
 \boxed{\qquad
    k=\sum_j k_j,\qquad
    a=a_{\rm int}+\sum_j k_j^2/(2b_j),\qquad
    a+V/2\ \ge\ \tfrac12\sum_j\mathbf1_{b_j>0} .
        \qquad}                                                     \tag{2}
$$
零份额项不参与除法。$a_{\rm int}$ 与所有 $k_j,G_j,b_j$ 强对易。$k_j$ 两两强对易，
$e^{-ir G_j}k_l e^{ir G_j}=k_l+r\mathbf1_{j=l} b_j$。尚未将 $a_{\rm int}$ 认成原网 $n$ 份内部质量型的和。

## 谱紧与对易

首先 $\mathcal P$ 约化平移和各有限横荷。对真荷谱紧稿的证明，只须把原来的 $y^2$ 换成 $d_i^2$。先以 $g_i$ 光滑非负逼近，满足 $|g_i'|^2\le4g_i$，可将距离平方先按常数截断再卷积，由 Jensen 保持此不等式。若 $A=H_g$，则 $\Gamma_a(A)=[A,[a,A]]/2=H_{(g')^2}/2$，使用质量型加回质心。故 $\chi(V_i/L)$ 的半阶图上盖和与 $a,k$ 的型交换上盖分别为共同常数及 $O(L^{-1/2})$，与真荷谱紧稿 (4) 后相同。先作逼近，再去 $L$，给出约化性。平滑有限横荷的有界演算与这些截断对易，半阶图界由同一式给出。

各中心的有限横荷本来同向强交换。它们也与每个 $\rho_j$ 交换。对移动到其它中心的紧横窗，零面共轭的位移在固定测试支撑上已经为零，故[两端稿 (4)][ends]的证明仍适用。对 $V_i$ 的有界光滑截断，在固定中心紧支撑邻域减去 $x^2$ 的局部部分，其余非负剖面可保 $|g'|^2\le Cg$ 且支撑避开测试。按[真二次荷稿 (1)][true]，远部演算保半阶图且与该测试对易，加回局部部分即得。不同中心的紧纵窗互相对易由下一段给出。以下只须 $\rho_j$ 各自与所有横荷对易，不需要先证不同中心无穷端间的交换。

由于 $d_i$ 在每个固定的中心横窗上最终等于 $|x|$，截在 $V_i\le L$ 时，离开所有半径 $D$ 邻域的总荷至多 $L/D^2$，一次距离矩至多 $L/D$。所以得前述总量等式、二阶矩不等式和一次矩的强截断极限。每个 $b_j$ 与平移强对易，由两端稿的有限横总量结论。$\rho_j(\xi\ne0)$ 亦与平移强对易，故 $\mathcal P_0$ 约化平移和全部中心的有限横荷。

在不同中心，取光滑紧纵横窗。固定任意有限 $u$ 位移差，分别在物理时间作固定小支撑磨光，两测试的时空支撑间有
$$
          2|\Delta u\,\Delta v|=O(N_i),\qquad
                                |\Delta y|^2\gtrsim R_i^2 .
$$
故真实应力交换。按[光滑输出 (2)–(3)][smooth]传递两个磨光算子的乘积，再去磨光，给出任意时间差的对易。在 $\mathcal P_0$ 上，取纵窗在零附近为一，即可将结果用于这两中心的完整有限横荷。再去横截断得到 (1) 在 $j\ne l$ 时的结论。

## 扣去移动原点

不能直接假定减去发散平移量 $c_{j,i} b_j$ 后的一次矩仍按自由公式演化。取光滑非负分割 $\chi_{j,i}$，在每个中心的 $c R_i/5$ 邻域对应一项为一，其余为零，导数为 $O(1/R_i)$。令
$$
              l_i=\sum_j c_{j,i}\chi_{j,i},\qquad
              L_i=H_{l_i},\qquad G^{\rm raw}_i=H_y .
$$
有 $|l_i'|\le C$，且 $l_i'=0$ 除非 $d_i\gtrsim R_i$。所以 $e^{irL_i}$ 及伴随保持 $\mathcal P$，并且在 $\mathcal P$ 的极限酉与 $a,k$ 强对易，任意固定 $r$。没有要求这些极限酉对 $r$ 连续。

具体地，$H_{(l_i')^2}$ 在 $\mathcal P$ 强趋零，因 $b$ 有界且 $V_i$ 谱紧。对半阶图有界且代表 $\mathcal P$ 内向量的两列，$i[a,L_i]$ 型趋零，由
$$
    |i[a,L_i][v]|\le \sqrt{2}\|\sqrt a\,v\|
                                      \sqrt{\langle v,H_{(l_i')^2}v\rangle}
$$
及极化得到。对共轭参数积分可换成 $[a,e^{irL_i}]$，因中间各相位保持半阶图且保持同一尾。取原列能量有界代表，沿任意固定 $u$ 平移段作相同计算，每个时刻仍在 $\mathcal P$，有共同支配。这样的代表给稠密测试，因可对原列能量乘连续紧窗。$k$ 用 $H_{l_i'}$ 直接得到。对 $e^{itk_i}$ 的位移，剖面 $l_i$ 也只在同一远段变化。以上均只用有界的固定平移参数。

$|y-l_i(y)|\le C d_i(y)$，定中心内为 $x$，所以
$$
           [e^{irG^{\rm raw}_i} e^{-ir L_i}]
                                 =e^{irG_\Sigma},\qquad
                      G_\Sigma=\sum_j G_j
$$
在 $\mathcal P$ 成立，由一次矩尾和联合谱即可。各因子保持该空间，第一因子为实零旋转且保持 $V_i$，故保持能量紧性。原列有
$G^{\rm raw}_i(t)=G^{\rm raw}_i+t k_i$，按指数的 Weyl 式读。扣项与 $G^{\rm raw}_i$ 对易，极限还与 $a,k$ 对易，因而
$$
                     G_\Sigma(t)=G_\Sigma+t k .
$$
同时 $[G_j,k]=i b_j$ 按群形式由横移协变得。于是 $e^{ir G_j}$ 与 $e^{is G_\Sigma(t)}$ 的换序相位为 $e^{-irst b_j}$。消去其它中心的因子即证 (1)。

## 正能量

在正份额集合固定、各个 $b_j$ 有正下界的带上，令 $X_j=G_j/\sqrt{b_j}$。每个 $X_j$ 用分裂振子稿 (1) 前后的两时引理，得到 $X_j(t)=X_j+t P_j$，$P_j$ 与 $a$ 强对易。不同指标的整个时间轨道强交换，故 $P_j$ 相互强对易且与其它 $X_l$ 强对易。取 $k_j=\sqrt{b_j}P_j$，求和比较 $G_\Sigma(t)$ 得 $k=\sum k_j$。$a-\sum P_j^2/2$ 与所有 $X_j$ 的群对易，由对 $a$ 的共轭和动量平移公式相减即可。它非负，因为
$a+\sum r_j P_j+\sum r_j^2/2\ge0$ 对任意有理向量成立，在联合谱上优化。最后 $\sum X_j^2\le V$ 由每份位置测量的 Cauchy 不等式。逐轴用 $P_j^2+X_j^2\ge1$，再撤去份额下限得 (2)。

[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md
[mass]: ../../20261211-ising-c4-02-entropy/review/internal.md
[ends]: ../../20261211-conformal-locality/horizon/ends.md
[true]: ../../20261211-conformal-locality/horizon/true.md
[smooth]: ../../20261211-conformal-locality/horizon/split.md
