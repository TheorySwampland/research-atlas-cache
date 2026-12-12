# 任意近端排名的法向配上一张大侧首根表

ising-max-04（t180），Lacia。接[多份倒剂量 (1)–(3)](inverse.md)、01 [任意排名法向](../../20261211-c4-01-dilation-order/walk/label.md)和 09 [接触叶 (2)](../../20261211-ising-c4-09/rank/pulse.md)。只用首根序，不用同窗三次严格差。选中排名可在小侧任意远，法向仍是小侧在原窗上的真读数。大侧改剂量，并给出平方根误差。

## 任意有限份

设 $Z,W$ 是两条实际磁切线的正倍数，给定单位满足 $F_Z\le F_W$ 于全部非负有界紧支体窗。取 $f=\sum_{i=1}^m f_i$，各份非负，$F_W(f)=1$。在 $Z$ 侧选单纯正倒根 $\lambda=\lambda_{j,Z}(f)$，取
$$
          \alpha_i=D_{f_i}\log\lambda_{j,Z}(f),\qquad
                                  \delta=1-\lambda.
$$
设 $\alpha_i>0$，零标签见末节。存在 $d_i>0$，$w=\sum_i d_i f_i$，及
$\beta_i=D_{d_i f_i}\log F_W(w)$ 使
$$
 \boxed{\begin{aligned}
          &F_W(w)=1,\qquad
                       1-\delta\le l:=\sum_i\alpha_i/d_i\le1,\\
          &\alpha_i=l\,d_i\beta_i,\qquad
                    \sum_i\beta_i/d_i\le1,\\
          &\sum_i\alpha_i(1-1/d_i)^2\le\delta,\qquad
                     \sum_i(\sqrt{\alpha_i}-\sqrt{\beta_i})^2
                                             \le 2\delta .
 \end{aligned}}                                                    \tag{1}
$$
尤其任一标签组 $I$ 满足
$$
    |\alpha(I)-\beta(I)|\le
                   \delta+ \sqrt{\delta\,\alpha(I)} .             \tag{2}
$$
相同结论对任意有限排名的 $\alpha$、$\lambda$ 的共同凸组合也成立，$\delta$ 是平均亏量。

## 变分

在 $d_i>0,F_W(\sum d_i f_i)\le1$ 中最小化 $\sum_i\alpha_i/d_i$。每个 $f_i$ 非零，故 $d_i\le1/F_W(f_i)$。目标在任一坐标趋零时发散，存在正极小点，端点取等。原表 $d_i=1$ 可用，故 $l\le1$。倒剂量 (2) 给 $\lambda\le F_Z(w)\sum_i\alpha_i/d_i\le l$，各排名都成立。特别
$$
                            1-F_Z(w)\le \delta .                   \tag{3}
$$
大侧 $F_W$ 的首根单纯，光滑方向用导数；对有界窗取该稿的格胞与单根传递前提。Lagrange 乘子给 $\alpha_i/d_i^2=l\,D_{f_i}F_W(w)$，乘子值用径向导数或对 $d_i$ 加总计算。首根凸性给 $D_fF_W(w)\le1$。故 $\sum\beta_i/d_i\le1$，且
$$
          \sum_i\alpha_i(1-1/d_i)^2
                  =1-2l+l\sum_i\beta_i/d_i\le1-l .
$$
由 $\beta_i=\alpha_i/(l d_i)$，两概率的亲和度为 $\sum\beta_i\sqrt{l d_i}$。函数 $x^{-1/2}$ 在正轴凸，故该值至少 $\sqrt l$，差的平方和至多 $2(1-\sqrt l)\le2\delta$。最后 $|\alpha(I)-l\beta(I)|\le\sqrt{\alpha(I)(1-l)}$ 给 (2)。

当某些 $\alpha_i=0$，可以将该标签在 $w$ 中直接去掉，只在正标签上优化。下盖由[倒剂量 (2)](inverse.md) 对缺标签剂量送零，乘积 $\alpha_i/d_i$ 在极限前就为零。$\beta_i$ 在这些标签取零，凸性用删去那些标签的 $f$。若实际大侧的首根取点只可用次梯度，上式同样给一份正次梯度的标签分配，不能额外指称它是指定的原窗法向。

## 与原窗的距离

(1) 控制 $1/d_i$ 的原法向加权二次误差。单独的 $d_i$ 可无界，并没有得到整窗的逐点相对误差。给定 $0<r<1/2$，去掉 $|1-1/d_i|\ge r$ 的标签，原法向损失至多 $\delta/r^2$，同时由 (2) 得大侧法向损失至多 $3\delta/r^2$。剩余每份相对剂量介于 $(1+r)^{-1}$ 与 $(1-r)^{-1}$。按首根的支撑平面，两侧在各自剩余原窗、剩余 $w$ 上的首根倒数仍有相应下盖；对小侧若用非首排名法向，则应另用[留带 (2)](collar.md)，令另一内份为空，费用常数会改变。此结论可用于随行选择的任意有限分区，费用不含标签数。尚未把法向权改成磁荷权。
