# 用稀疏正源作剂量幂的复合

采用[磁荷平方稿](dual.md)、t13s [硬钉次序的小块替换](../../20261211-tangent-uniqueness/defect/order.md#用逼近下确界的硬钉图样作小块)、t13v [相对投影](../../20261211-ising-kac-fold/extremal/order.md)及[稀疏替换 (4)–(7)](../../20261211-ising-kac-fold/extremal/capacity.md)。以下是对两份**正实软源**作同一批小窗的复合。它也适用于同一磁切线在固定倍率的两个单位下。不要求任何场律已经伸缩协变。

## 复合式

对任一实际磁切线的正倍数 $Z$，非负非零光滑紧支窗 $f$ 及实数 $0<r<n$，$n=1,2$，写
$$
        W_{r,Z}(f)=\int_0^\infty Q_Z(t f)t^{-1-r}\,dt
                            \qquad(0<r<1),
   \qquad
        H_{n,r,Z}(f)=\int_0^\infty Q_Z(t f)^n t^{-1-r}\,dt .
$$
故 $H_{1,r}=W_r$，$H_{2,1}=\mathcal H$。若 $Z$ 乘 $c>0$，则 $H_{n,r}$ 乘 $c^{r-n}$。对 $Z=X,Y$，假定有一列 $\delta\downarrow0$ 及共同的 $a_\delta>0$，使
$$
           Z_\delta=Z(\delta\,\cdot)/a_\delta
                   \Longrightarrow U_Z
              \quad(Z=X,Y)                                      \tag{1}
$$
均为非零实际切线的正常数倍。比如 $Y=X(\lambda\,\cdot)$，可先用 $X$ 的固定探针选 $a_\delta$ 并抽列，此时 $U_Y=U_X(\lambda\,\cdot)$。由滑动幂，
$c\delta^{-\alpha}\le a_\delta\le C\delta^{-\beta}$。

取 $0<s<1$。对固定 $f,g$ 如上，存在同一列非负光滑紧支窗 $v_j$，在共同的固定大盒内，满足
$$
 \boxed{\begin{aligned}
     Q_Z(t v_j)&\longrightarrow Q_Z(t^s W_{s,U_Z}(f)\,g)
                                                &&(t>0),\\
     H_{n,rs,Z}(v_j)&\longrightarrow
                 \frac1s W_{s,U_Z}(f)^r H_{n,r,Z}(g)
                                                &&(0<r<n).
 \end{aligned}}                                                    \tag{2}
$$
两层使用同一个 $v_j$，所有参数 $t,n,r$ 可以同时传递。窗密度可增大。第一式是配分倾斜后**磁荷**的换算，未将微观场本身当成确定的幂次变换。

## 单次有限表

先固定 $b_\ell,c_\ell>0$ 的有限表。用所在位置 $z$ 作中心，放一枚
$$
          \frac{b_\ell}{a_\delta}\,\delta^{-3}f((x-z)/\delta)
$$
的小窗。按磁荷单位和 (1)，加上剂量 $t$ 后的小窗荷为
$$
        a_\delta^{-1}Q_{Z_\delta}(b_\ell t f)
            = a_\delta^{-1}(Q_{U_Z}(b_\ell t f)+o(1)).
$$
固定 $t>0$ 时主项系数严格正。可将各类中心从等分大盒的子盒中心中选出，互距至少 $c a_\delta^{-1/3}$，使
$$
     a_\delta^{-1}\sum_{z\text{ 属于类 }\ell}\delta_z
                           \Longrightarrow c_\ell g(x)\,dx .
$$
具体取每轴分为 $N$ 份，$N^3/a_\delta\to M$，$M$ 大于盒体积乘 $\|g\|_\infty\sum c_\ell$。在每个中心按各类密度占容量的比例独立抽类别或留空，各固定连续测试的方差为 $O(a_\delta^{-1})$，可按可数稠密测试取确定实现。令 $v_\delta$ 为全部小窗之和，则
$$
       Q_Z(t v_\delta)\longrightarrow
          Q_Z\left(\left[\sum_\ell c_\ell Q_{U_Z}(b_\ell t f)\right]g\right).
                                                                    \tag{3}
$$

核对替换。小窗的指数权先除以自身均值，减一后的绝对一阶矩至多二。支撑半径 $O_f(\delta)$，与分隔面距离为子盒边长固定倍。相对投影中，原硬钉稿为指示权所用的误差估计只用这些事实和磁荷量级。对本小窗，全格先在固定 $\delta$ 下取趋零格距再作以下比较，磁荷单位归一后为 $q\asymp_{t,f,\ell} a_\delta^{-1}$。在原格应用投影时，支撑半径的磁单位与 $a_\delta$ 可比，由 (1) 中缩小窗的方差及滑动幂。因此相对投影的误差除以 $q$ 为 $O((N\delta)^\xi)$，$\xi>0$。比较软源取子盒中心边长占比 $\eta$ 的均匀正源，质量为 $(1\pm\epsilon)q$。它的相对误差为
$$
                O\big(\eta^\xi+ q(N/\eta)^\beta\big),
$$
按稀疏替换 (4)–(5) 的同一式。先固定 $\eta$，第二项趋零，$N\delta\to0$。取 $\epsilon=C\eta^\xi$，逐盒以有序似然比夹逼远端响应，其余正场保留 FKG。对每个固定 $\delta,\eta$，有限个小窗可先在充分细的格上操作，再取格距极限。固定 $\eta$ 的软源密度有共同上盖，格胞和给弱收敛，按两点核近对角可积、Wick 及磁荷泛函连续性，磁荷也收敛。最后送 $\eta\downarrow0$ 即得 (3)。这些极限只用于固定的剂量和有限表，不要求投影误差常数对 $t$ 的两端一致。

## 连续剂量表

对所有 $t>0$ 恒有
$$
      \int_0^\infty Q_{U_Z}(b t f)b^{-1-s}\,db
                               =t^s W_{s,U_Z}(f).
$$
在 $[2^{-j},2^j]$ 对测度 $b^{-1-s}db$ 取分割求和，每个小区间用其质量作 $c_\ell$，用内点作 $b_\ell$，最大对数长度趋零且不超过一。由 $Q_{U_Z}(bt f)\le C\min(bt,1)$，对每个 $t$ 表和有上述极限，且
$$
                  \sum_\ell c_\ell\min(b_\ell t,1)\le C_s t^s .
$$
对第 $j$ 张表选充分小的 $\delta$，使每类点数不超过 $2a_\delta c_\ell\int g$，且 (3) 在前 $j$ 个正有理剂量上对两层同时精确至 $1/j$。按单调性和极限连续性，第一式在全部 $t>0$ 成立。由 GHS 的次可加、小窗独立计算时的线性和局部荷上盖，以及所有窗在同一紧盒内，
$$
                        Q_Z(t v_j)\le C\min(t^s,1).
$$
这里 $Q_{Z_\delta}(b t f)\le C\min(bt,1)$ 对充分小的 $\delta$ 一致，由 (1) 及滑动幂的单位比较得到。故按 $t^{-1-rs}$ 积分可支配收敛，换元得 (2) 第二式。

## 最佳常数的迭代

令
$$
       B_{n,r}(X,Y)=\sup_f H_{n,r,X}(f)/H_{n,r,Y}(f),
$$
窗取所有非负非零光滑紧支窗。由 (2)，
$$
       \boxed{\quad
          B_{n,rs}(X,Y)\ \ge\
             B_{1,s}(U_X,U_Y)^r\,B_{n,r}(X,Y).
                  \quad}                                          \tag{4}
$$
若分别在所有窗上 $H_{n,p,X}=b H_{n,p,Y}$，固定 $0<p<n$，则 (2) 还给每个 $p<r<n$ 上的 $H_{n,r,X}/H_{n,r,Y}$ 为常数，对 $W_{p/r,U_X}/W_{p/r,U_Y}$ 同样。这里须有 (1) 的一对共同非退化极限。把交叉相乘后的两窗等式按 $r$ 在 $0<\Re r<n$ 全纯延拓，再送实 $r\downarrow0$，由
$$
                   r H_{n,r,Z}(f)\longrightarrow Q_Z^\infty(f)^n
$$
可知全部非负光滑窗的硬场磁荷成比例。最后一式是按 $t=1$ 分段，低段用线性界，高段用有界单调极限。对等大分离立方图样，取恰在各立方内部为正的光滑紧支函数，上盖用支撑包含，反向用单调极限覆盖内盒，再用软场指示窗的均方逼近。由[同尺寸硬钉恢复](../../20261211-ising-kac-fold/extremal/capacity.md)得两律只差正常数。

式 (4) 的右侧确有有限上盖的例子。若两层二点核双向可比，按 t13s [非负源最小磁荷比 (1)](../../20261211-tangent-uniqueness/defect/order.md)与调换两层，所有剂量的 $Q$ 比均有共同上下盖，积分即可。这尚未使上确界达到场单位变换的等号。
