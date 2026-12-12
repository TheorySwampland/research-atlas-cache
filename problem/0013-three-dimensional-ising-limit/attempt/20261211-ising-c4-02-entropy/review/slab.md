# 抛物线差正是有限光向条带的模差

ising-c4-02，Lacia。采用 [08 的内菱形代数](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md) 和 [有界光面剖面](../../20261211-ising-c4-08-even-spectrum/ward/measure.md) 的结论。只需 $\kappa\le h$，无需伸缩不变平均。本页的 $\mathcal M$ 全指同一套增广网。区域 $W_g$ 按 [热核稿](../heat.md) 定义，$W=\{u<0<v\}$。

令
$$
       p(y)=y^2,\quad Q=b(Y^2+h),\quad Q_*=b(Y^2+\kappa),
       \qquad T=Q-Q_*=b(h-\kappa).
$$
对 $c>0$、有界光滑剖面 $g$ 和 $d\ge0$，有

$$
 \boxed{\quad
 \mathcal M\!\left(W_{g+dp}\cap\{-1/(2(c+d))<u<0\}\right)
       =\operatorname{Ad}(e^{icT})\mathcal M(W_{g+dp}) .\quad}        \tag{1}
$$

特别地，$g=d=0$ 时所得区域是 $\{-1/(2c)<u<0,\ v>0\}$，横向无限。故 $T=0$ 与任一固定有限正厚度的这种条带生成整个楔代数等价。若 $T=0$，(1) 也说明对每个有界剖面，任意薄的法向末段都生成相同的光面代数。

## 证明

取 $0\le\chi\le1$ 为光滑偶紧支截断，在 $[-1,1]$ 上为一，沿正半轴非增。记 $p_j=p\chi(\cdot/j)$。令
$$
              f_j=g+(c+d)p-cp_j.
$$
由 [08 的抛物线共轭](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md#与抛物线强对易)，正曲率抛物线加有界剖面的代数等式在二阶矩识别之前成立。于是
$$
 \mathcal M(W_{f_j})=
       \operatorname{Ad}\big(e^{i(H_g+(c+d)Q-c H_{p_j})}\big)
                                             \mathcal M(W).
$$
因 $H_{p_j}\uparrow Q_*$，右边的酉及其伴随强收敛到 $e^{i(H_g+dQ+cT)}$ 及其伴随。

另一方面，$W_{f_j}$ 递增且包含在 (1) 左边的区域内。确实 $f_j\ge g+dp$，且无穷远的曲率系数 $c+d$ 排除 $u<-1/(2(c+d))$，取内部后也排除等号。反之，在左边区域的任一紧集及稍大紧邻域上，
$$
 v+(y-z)^2/(-2u)-g(z)-(c+d)z^2
$$
在 $|z|$ 充分大时一致为正，因二次项系数有正余量。在其余紧 $z$ 段上 $f_j=g+dp$ 最终成立。故每个紧含菱形都进入某个 $W_{f_j}$。取并生成得到左边的代数。递增性与强星收敛给极限代数等式。具体地，先把楔中任一算子用各个酉共轭，强极限属于并生成的代数。反过来，对任一已在某个 $W_{f_j}$ 中的算子用更晚的逆酉共轭，强极限仍属于楔。

若有一个 $c>0$ 使 $\operatorname{Ad}(e^{icT})\mathcal M(W)=\mathcal M(W)$，因 $e^{icT}\Omega=\Omega$，它与楔模群对易。另一方面 $e^{isB}T e^{-isB}=e^sT$，所以 $e^{ice^s T}=e^{icT}$ 对全部 $s$ 成立。令 $s\to-\infty$ 再用群律即得 $T=0$。

## 变分的两侧定位

式 (1) 给正参数的楔包含。对 $s<0$，若 $|s|<d$，由
$$
       e^{isT}e^{idQ}=e^{i(d-|s|)Q}e^{i|s|Q_*}
$$
和 $e^{i|s|Q_*}$ 保持楔的向内包含，得 $\operatorname{Ad}(e^{isT})\mathcal M(W_{g+dp})\subset\mathcal M(W_{g+(d-|s|)p})$。$e^{i|s|Q_*}$ 的性质由 $H_{p_j}$ 取强极限。由楔反射，另一侧有相应结论。这正是 [08 差消去稿](../../20261211-ising-c4-08-even-spectrum/ward/equality.md#差的局域作用) 的局域性输入。式 (1) 还给了这些包含在正参数下的确切代数。
