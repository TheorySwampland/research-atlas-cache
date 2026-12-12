# 两枚固定分位的单向序已迫使全律相同

本端 ising-c4-01。候选。可只用正实磁荷，不读零点，不选择方差单位。取任意固定 $0<p<q<1$。本稿先证明两条实际切线之间的序刚性。任意有限表上的精确指定及紧族分离见[排列稿](arrange.md)，不需 c4-07 的无穷测度强版。

## 两种检测各自成立

对任一实际切线 $X$ 及非零非负光滑紧支 $f$，记 $M_f=\int f$。选下列任意一种曲线，
$$
     B_{X,f}(r)=1-\frac{r Q_X(f/r)}{M_f}
           \quad\text{或}\quad
     B_{X,f}(r)=\frac{A_{X,f}(r^2)}{M_f},
                       \qquad r>0 .                                \tag{1}
$$
第一种只用 t13s [远端磁响应][charge]和正实部的[离散表示 (2)][odd]。第二种用[带权热谱 (1)–(2)][magnetic]。均从一严格递减到零，因为
$$
           B_{X,f}(r)=\frac1{M_f}\sum_n b_n
              \begin{cases}
                  (1+r^2 y_n^2)^{-1} &\text{第一种},\\
                  e^{-r^2 y_n^2} &\text{第二种}.
              \end{cases}                                         \tag{2}
$$
定义 $r_X(f,p)$ 为 $B_{X,f}(r)=p$ 的唯一正解，记
$$
                J_X(f)=\log\frac{r_X(f,p)}{r_X(f,q)} .
$$
$B_{\gamma X,f}(r)=B_{X,\gamma f}(r)=B_{X,f}(r/\gamma)$，故 $J$ 同时不依赖场的单位和窗的总量。若窗沿第 $j$ 轴偶且纤维非增，$f_\lambda$ 是保质量轴膨胀，则
$$
                   \lambda^{-1}r_X(f,p)\le r_X(f_\lambda,p)
                                  \le r_X(f,p)\quad(\lambda\ge1).
$$
由[平板稿 (1)][slab]或[带权热谱 (4)][magnetic]。第一种的分位对数速度的相反数正是 $D_j(f/r)/S(f/r)$，$r=r_X(f,p)$，由隐微分得到。整体膨胀时取三轴和。

**单向序。** 若两枚实际切线 $X,Y$ 满足
$$
                  J_Y(f)\le J_X(f)
                        \qquad\text{对每个上述 } f ,                 \tag{3}
$$
则 $Y$ 的全律是 $X$ 的正常数倍。甚至可只检验在所有有号坐标置换下不变的窗。这里没有把上水平集凸或逐轴单调加在 (3) 的测试族上。

## 远隔后按质量相加

将任意固定有限张非负窗表两两平移至无穷，和窗的 $B$ 趋于各项按 $M_f$ 加权的平均。第一种由[多盒加法 (4)][addition]。第二种可直接由第一种推出。写 $u_n=y_n^{-2}$，将概率 $b_n/M_f$ 放在 $u_n$。固定有限张表平移时，方差有共同上盖，故 $u_n$ 都在同一有界闭区间。第一种对所有 $r$ 的值给出 $\int u/(u+r^2)$，决定这份概率，因为大 $r$ 展开给全部矩。第二种仅将被积函数换成 $e^{-r^2/u}$，在零处补零连续。故同一结论成立。这个论证也给两种 $B$ 的窗连续性、切线连续性及沿原格列的传递，固定 $r$ 的收敛在正紧区间局部一致，可用单调性和极限连续性。极限曲线严格单调时，各固定分位也收敛。反过来第一种可由第二种按
$$
               B^{\rm real}_{X,f}(r)
                  =\int_0^\infty e^{-u} B^{\rm heat}_{X,f}(r\sqrt u)\,du
                                                                    \tag{4}
$$
恢复。

若 (3) 只知于立方对称窗，把任一 $f$ 移到远处的一般位置，再取所有有号坐标置换的轨道和。每份的曲线完全相同，远隔极限仍为原曲线，故能去掉此约束。后续所有试验都可先用有限组平移，先送距离到无穷，再变更剂量或组数。

## 一高一低两种剂量

任取 $a\in(p,q)$，记
$$
                   p'=p/a,\qquad q'=(q-a)/(1-a).
$$
给定任意上述窗 $f,g$，用一份 $L f$ 和 $N$ 份 $g$，先送间距到无穷，选 $L=N a M_g/((1-a)M_f)$。所得曲线为
$$
        a B_{X,f}(r/L)+(1-a)B_{X,g}(r) .
$$
令 $N\to\infty$，在 $r=L z$ 处趋于 $a B_{X,f}(z)$，在固定 $r$ 处趋于 $a+(1-a) B_{X,g}(r)$。故高端的 $p$ 分位除以 $L$ 趋于 $r_X(f,p')$，低端的 $q$ 分位趋于 $r_X(g,q')$。对 $Y$ 同理。将 (3) 用于和窗，消去 $\log L$ 后，
$$
             \frac{r_Y(f,p')}{r_X(f,p')}
                    \le\frac{r_Y(g,q')}{r_X(g,q')}
                                 \qquad\text{对所有 }f,g .         \tag{5}
$$
取一枚正常数夹在左侧的上确界与右侧的下确界之间，存在性和正有限性由各固定窗的正分位即得。将 $Y$ 除以该数，便有对所有 $f$ 的
$$
                  r_Y(f,p')\le r_X(f,p'),\qquad
                  r_Y(f,q')\ge r_X(f,q') .
$$

## 单一分位的序推出全部强度的序

若在一个固定 $b\in(0,1)$ 上有 $r_Y(f,b)\le r_X(f,b)$ 对全部 $f$ 成立，则
$$
                         B_{Y,f}(r)\le B_{X,f}(r)
                                  \quad\text{对全部 } f,r .         \tag{6}
$$
事实上固定 $r>0$，记 $H_Z(f)=M_f(B_{Z,f}(r)-b)$，$Z=X,Y$。它在远隔极限下相加，且 $H_X(f)<0$ 蕴涵 $H_Y(f)\le0$。若某枚 $f$ 有 $H_Y(f)>H_X(f)$，可取 $\theta$ 使 $H_X(f)+\theta<0<H_Y(f)+\theta$。共同常数 $\theta$ 可如下实现，取任一质量一的正窗 $g$。

* 若 $\theta<0$，在 $f$ 外加 $N$ 份 $(-\theta/(bN))g$。先取远隔极限，追加量趋于 $\theta$，因为小剂量时 $B\to0$。
* 若 $\theta>0$，取 $N$ 份 $f$ 再加一份 $(N\theta/(1-b))g$。远隔相加后整体除以 $N$，追加量趋于 $\theta$，因为大剂量时 $B\to1$。
* $\theta=0$ 已经矛盾。

两侧严格，故总可在足够大而有限的测试中得到矛盾。于是 (6) 成立。分别用于 (5) 的两个方向，得到全部曲线相等。再用 (1) 或 (4) 以及[磁荷恢复 (5)][charge]，得全律相同，撤回共同单位即得 (3) 的结论。

## 只比较同一窗的硬钉和首根

这一段单独用 t13w [乘积稿 (2)][product]的问题。给非零光滑紧支正窗 $f$，记 $C_X(f)=\lim_{t\to\infty}Q_X(tf)$，$F_X(f)$ 为首根倒数。对固定的整体膨胀 $\lambda>1$，若
$$
       C_X(h_\lambda)F_X(h_\lambda)\le C_X(h)F_X(h)
                            \qquad\text{对所有上述 }h,              \tag{7}
$$
则必有 t13w 的**独立选取**版本
$$
        C_X(\lambda D)F_X(f_\lambda)\le C_X(D)F_X(f)
                         \qquad\text{对所有图样 }D\text{ 和窗 }f.
                                                                    \tag{8}
$$
由[带权热谱 (8)][magnetic]，(7) 仅涉及同一条第二种分位曲线的两个端点。

取光滑紧支 $g$，恰在 $D$ 各立方的内部严格正，在并集外为零。则 $C_X(g)=C_X(D)$。上盖由 FKG 和硬钉极限。下盖先在各立方内部略缩后，用 $t g$ 压住缩小并集上的任意固定均匀正场。送缩小量到零，再让该固定场强趋无穷。前一步用二点可积与局部磁荷上盖，后一步用[硬钉稿 (1)][hard]和[固定盒的正场逼近 (1)][fixed]，在固定远端观测后再送远端即可。对 $\lambda D$ 同理。

令 $h$ 为一份 $f$ 加 $N$ 份远隔的 $\varepsilon g$。$\varepsilon>0$ 取小，使膨胀前后 $\varepsilon g$ 的首根倒数都小于对应 $f$ 的首根倒数。固定 $N$，送副本间距至无穷，特征函数趋于独立乘积，两种和窗的首根倒数分别趋于 $F_X(f)$ 与 $F_X(f_\lambda)$。同时
$$
       C_X(h)\le C_X(f)+N C_X(D),\qquad
       \liminf C_X(h_\lambda)\ge N C_X(\lambda D).
$$
第一式用 GHS 的正源次可加。第二式丢掉 $f_\lambda$，固定强度先用远隔相加，再送强度到无穷。将 (7) 代入，最后除以 $N$ 送 $N\to\infty$，得到 (8)。这里不必对所有 $N$ 统一选择隔离距离，也不必交换强度与间距极限。结合[乘积判据](product.md)的候选输入，在两倍率上 (7) 对全部实际切线成立已经足够 C。

[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[magnetic]: magnetic.md
[slab]: slab.md
[addition]: ../../20261211-scale-rigidity/response/addition.md
[product]: ../../20261211-scale-rigidity/capacity/product.md
[hard]: ../../20261211-ising-kac-fold/extremal/capacity.md
[fixed]: ../../20261211-tangent-uniqueness/box/fixed.md
