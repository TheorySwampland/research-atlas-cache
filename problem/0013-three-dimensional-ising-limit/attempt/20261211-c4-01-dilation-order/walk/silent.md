# 小侧磁荷的高阶系数在所有位置和尺度上一致消失

`ising-c4-01` · Lacia。候选，接[删图压强差 (8)](budget.md)及[慢网格代换 (3)–(5)](contact.md)。用[全排名代换][transfer]的场族，$m(X,Y)=1$，$D=m(Y,X)>1$。共同短距极限对记 $(Z,W)$，两侧 $g$ 全尺度一致可比，取 $g_Z(1)=1$。允许取共同平移、缩放后再按相同规则改单位的闭包。

## 结论

对非负紧支正窗 $a$，设 $F_W(a)\le1$。允许[固定测度稿](charge.md)意义的任意非负紧支测度。写
$$
     J_Z(t a)=\int_{[0,1]}\frac{t}{1-\lambda^2 t^2}\,d\eta_{Z,a}(\lambda),
       \qquad P_{2k+1,Z}(a)=\int\lambda^{2k}\,d\eta_{Z,a}(\lambda).
$$
这里的正测度由[单腿表示][odd]和 $F_Z(a)\le F_W(a)$ 得到，总质量为 $|a|$。若 $a$ 支在 $B_r(x)$，则
$$
 \boxed{\begin{aligned}
       &\lim_{\delta\downarrow0}\sup_{Z,W,x,r,a}
              g_Z(r)\,\eta_{Z,a}([1-\delta,1])=0,\\
       &\lim_{k\to\infty}\sup_{Z,W,x,r,a}
              g_Z(r)\,P_{2k+1,Z}(a)=0,\\
       &\lim_{t\uparrow1}\sup_{Z,W,x,r,a}
              g_Z(r)(1-t) J_Z(t a)=0 .
 \end{aligned}}                                                    \tag{1}
$$
例如 $a$ 可任取一枚大窗 $f$ 在任意球内的子窗，只需 $F_W(f)\le1$。无需在两侧假设局部首根的余量，也不要求任何倒根幂和有界。

## 固定盒中的极限

先在固定单位盒上取任意一列光滑窗 $f_i$，$F_{W_i}(f_i)\le1$。质量有共同上盖，由[三点能量][energy]。故可抽子列使两场和两份磁荷正测度均收敛，记后者给出的商为 $L_Z(t),L_W(t)$。两份测度都支在 $[0,1]$，所以也有每个 $0<t<1$ 及每个固定阶系数的收敛。

按[单侧集中稿](contact.md#选网格)作慢网格与重铺，照用[该稿的代换](contact.md#有效磁荷的正测度系数)。这里不取局部首根余量，改用两侧每一格的首根倒数都至多一。于是两边 $\nu_{U,k}\le\nu$，仍有
$$
 \begin{gathered}
    j_U(t)=\sum_{k\ge0} t^{2k+1}\nu_{U,k},\qquad
    t\nu\le j_Z(t)\le j_W(t),\\
    L_U(t)=\sum_{l\ge0}P_{2l+1,U}(j_U(t)),\qquad
    F_W(j_W(t))\le1\qquad(0<t<1).
 \end{gathered}                                                     \tag{2}
$$
只用 $0<t<1$，该稿的有限阶输入传递和正系数求和均原样成立。由于 $F_W(j_Z(t))\le1$，固定盒的三点能量下界使 $|j_Z(t)|$ 在 $0<t<1$ 上一致有界。因此
$$
              \sigma=\lim_{t\uparrow1}j_Z(t)=\sum_k\nu_{Z,k}
$$
是有限正测度，且由[从下单调传递](charge.md#磨光和半径)有 $F_W(\sigma)\le1$。非负系数给 $j_Z(t)\le t\sigma$，于是
$$
                         L_Z(t)\le J_Z(t\sigma).
$$
若 $L_Z$ 在一有正原子，即 $\lim_{t\uparrow1}(1-t)L_Z(t)>0$，则 $J_Z(t\sigma)$ 在一也有正原子。此时按磁荷半径公式必有 $1=F_Z(\sigma)\le F_W(\sigma)\le1$，与[压强差 (8)](budget.md#两场在固定测度上取等时不能有正原子)矛盾。故任何这样的极限都在一没有原子。

## 一致性与换尺度

上述任意子列极限的结论给出第一行的固定盒版本。否则取违例列，对每一固定 $\delta>0$ 用闭区间 $[1-\delta,1]$ 的弱极限上半连续性，再令 $\delta\to0$，即得单位正原子。后两行由分段积分，离开一的固定邻域时两核一致趋零。对一般紧支正测度，在稍大固定盒内磨光，$F_W$ 不增。后两行按固定的 $k,t$ 传递，第一行可从第二行取 $k=\lfloor1/\delta\rfloor$ 得到。

最后将 $B_r(x)$ 化为单位球，$U'=U(x+r\,\cdot)/g_Z(r)$，$a'$ 为 $g_Z(r)a$ 在新坐标的推前。则 $F_{U'}(a')=F_U(a)$，由[磁荷的规范][odd]和远端二点同尺度平移缩放可得 $J_{U'}(t a')=g_Z(r)J_U(t a)$。按各侧的正测度表示或系数比较，(1) 得证。

这里没有把幂和系数的一致趋零提升为指数衰减。若有 $g_Z(r)P_{2k+1,Z}(a)\le C(1-\epsilon)^{2k}$，则磁荷半径公式直接给出首根统一严格序。目前 (1) 仍允许有间距趋零且磁荷质量也趋零的前端谱列。

[transfer]: ../rank/transfer.md
[energy]: ../../20261211-ising-c4-09/limit.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
