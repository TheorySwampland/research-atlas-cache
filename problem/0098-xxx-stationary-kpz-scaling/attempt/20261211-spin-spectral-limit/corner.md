# 两次有序接触与三点同时靠近时的边界值

端名 `atlas-98`，Lacia，2026-12-12。新纸面推导，待复核。本文确定演化单自旋的三次有序核在一种两步碰合下的收缩边值和首个修正。第一个极限在某一对点上取，第二步再让第三个点靠近。这给出了 [有序核方程](hierarchy.md) 在第二阶上的边界条件，且能区分 [对称选择](selection.md) 的独立叠加。

## 缩放微分

取同一颜色 $a$，记 $w(f)=W^a(f)$，$X_t=\mathcal T_t w(f)$，$f,g$ 为实光滑紧支函数。令
\[
 A(t)=\langle w(g),X_t\rangle,\qquad
 J_l^\chi(k)=\frac1{2l}\int_{r<s}
       k(r)\chi((s-r)/l)\,(dW_r\times dW_s)^a .
\]
以下 $\chi$ 是 $[0,\infty)$ 上有光滑紧支延拓的函数，不要求在零点消失，$\mu_\chi=\int_0^\infty\chi(v)dv$。对任一整数 $j\ge0$，在避开零点的时间紧集上一致有
\[
 \boxed{\displaystyle
 \partial_t^j\langle J_l^\chi(g'),X_t\rangle
       =-\mu_\chi\, A^{(j+1)}(t)+O_{j}(l^{1/124}).}
 \tag{1}
\]
特别地，对固定 $j$ 不必因求导而损失收敛指数。

$j=0$ 由 [任意时间接触项](response.md) 式 (1) 得到，把时间移到第一槽取 $-t$。该证明的核允许到达零点，只需使用有序三角形上的平方可积范数及最后换核的有限支撑，矩形逼近可先去掉零点附近的窄带。若 $\mu_\chi=0$，取两个积分一的核相减即可。相同的延拓也适用于 [有序配对](ordered.md) 式 (2)。

为证高阶情形，设 $D_c$ 为白噪声膨胀，使 $D_c W([0,r])=c^{-1}W([0,c^2 r])$。本节该符号只用于膨胀。它将 $\mathcal T_t$ 共轭为 $\mathcal T_{c^3 t}$。写 $f_c(x)=c^{-1}f(x/c^2)$，$g_c$ 同样，$\chi_c(v)=c^{-2}\chi(v/c^2)$。直接换元得
\[
 D_c w(f)=w(f_c),\qquad
 D_c J_l^\chi(g')= c^3 J_l^{\chi_c}(g_c').
\]
将 $t$ 固定，令 $r$ 靠近一，对
$\langle J_l^\chi(g'),X_{r^3t}\rangle$
同时施 $D_{1/r}$，右端变成
$r^{-3}\langle J_l^{\chi_{1/r}}(g_{1/r}'),\mathcal T_t w(f_{1/r})\rangle$。
任意阶 $r$ 导数只落在紧支光滑测试、核和前因子上。对每个导数项可用 $j=0$ 的估计，$\int\chi_{1/r}=\mu_\chi$ 与 $r$ 无关。$A(r^3t)$ 同样由膨胀对光滑测试求导，在 $t\ne0$ 有全部导数。对 $r$ 求导后在一处评价并逐次用链式法则即得 (1)。

## 时间两端的二重积分

若 $\mu_\chi=\mu_\eta=1$，有
\[
 \boxed{\displaystyle
 \lim_{l\downarrow0}\lim_{b\downarrow0}
 \langle J_l^\chi(g'),\mathcal T_t J_b^\eta(f')\rangle
         =-A''(t),\qquad t\ne0.}
 \tag{2}
\]
确实固定 $l$ 时，$J_l^\chi(g')$ 是光滑有序积分，按 [有序配对](ordered.md) 式 (2)，内层极限是 (1) 左端取一次导数。交换两个尺度的顺序由时间平移及交换两个测试同样得到。两种迭代极限在整个实时间轴上按分布也成立，因为 (1) 未求导时的收敛在全部实时间上一致。这里没有假定两尺度相等时也有直接极限。

## 一条三次核的边界条件

仍记 $R_b$ 为 [二重积分的时间导数](raising.md) 式 (1) 的三次积分，内部靠近的两点用固定的 $\eta$，$\mu_\eta=1$，令
$h_l(r,s)=g'(r)\chi((s-r)/l)$。
则
\[
 \boxed{\displaystyle
 \lim_{b\downarrow0}\langle R_b^a(h_l),X_t\rangle
   =-\chi(0)\langle w(g''),X_t\rangle
          +2l\mu_\chi\, A''(t)+O(l^{1+1/124}) ,
             \qquad t\ne0.}
 \tag{3}
\]
误差在同样的时间紧集上一致，也允许再求任意固定阶时间导数。这由该文式 (2)、时间群反对称性和
$B^a(h_l)=2l J_l^\chi(g')$
直接得到。具体地，内层极限等于
\[
 -\langle w((h_l^\Delta)'),X_t\rangle
             -\partial_t\langle B^a(h_l),X_t\rangle,
\]
代入 (1) 即得。第一项和修正项都只用 $\mathcal F$，在式 (3) 的极限顺序下，没有独立的三点边界数据可以任意选定。

因此若 $\chi(0)\ne0$，在 $t=0$ 处**不能**把 (3) 的主项直接连续延拓。对每个 $b,l>0$，零时左侧都为零，由静态正交性得到。但先在 $t\ne0$ 取两次极限，再令 $t\to0$，所得是
$-\chi(0)\langle g'',f\rangle$，可取为非零。这解释了为什么把相邻阶接触条件按普通的光滑三点核直接套到初场会发生冲突。

## 独立叠加的检验

给 [对称选择](selection.md) 式 (1) 的独立叠加场初值同样作有序 Wiener 展开。设 $\widetilde X_t=\widetilde W_t^a(f)$，把它条件期望到 $\widetilde W_0$，以 $\widetilde x_n(t)$ 记所得变量在该白噪声中的有序核。若 $x_n(t)$ 表示本文原始 $X_t$ 的相应核，则
\[
 \widetilde x_n(t)
  =\mathbf1_{n=1}b_0^2 f e_a+\sum_{j\ge1} b_j^{n+1}x_n(b_jt).
\]
事实上第 $j$ 份初场与和场的高斯相关系数为 $b_j$，有序 $n$ 阶积分条件到和场恰乘 $b_j^n$。可先在分离矩形乘积上由高斯条件律验证，再在二阶范数传递。

因此在 $t\ne0$ 时，叠加场的 (3) 左端按两次极限得到
$-\chi(0)\sum_{j\ge1} b_j^4\langle w(g''),X_{b_jt}\rangle$。
若也要求满足相同的三次核边界条件，则与一次核给出的主项比较，再令 $t\to0$，取 $g=f\ne0$、$\chi(0)=1$，就强制
$\sum_{j\ge1} b_j^4=1$。因 $\sum_{j\ge1} b_j^2\le1$，只能有一个活动分量且其权重为一。特别此项边界条件已经排除了所有非平凡的独立叠加，包括纯冻结过程。这是比仅检验多时刻弱方程更强的条件。它不构成整个层级方程的唯一性证明。
