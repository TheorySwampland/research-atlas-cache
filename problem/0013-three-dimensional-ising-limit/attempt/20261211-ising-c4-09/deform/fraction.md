# 正源迭代的分数幂剂量

采用[幂次复合](cascade.md)与[最佳比稿](bound.md)的候选输入，另用[三次能量 (2)](../limit.md)和[磁荷正谱](../coefficient/kernel.md)。本页保留输入窗的总质量，改变微观剂量分布，得到主端[平方平移](../cascade.md)在正实轴上的分数幂版本。下文没有把该分数幂极限在原点当成解析函数。

## 读数

固定非负光滑紧支概率窗 $f$。对任意实际切线的正倍数 $Z$ 置
$$
 \begin{aligned}
     q_{Z,f}(t)&=Q_Z(tf),\qquad A_{Z,f}(t)=q_{Z,f}(t)/t,\\
     D_{s,Z}(f)&=\int_0^\infty [1-A_{Z,f}(t)]\,t^{-1-s}dt,
                                           \qquad 0<s<2 .
 \end{aligned}
$$
这里 $A_{Z,f}$ 为剂量函数，三次系数另记 $a_Z(f)=-[t^3]q_{Z,f}(t)>0$。由磁荷正谱，有概率 $\nu_{Z,f}$ 支在首根倒数平方以内，
$$
  A_{Z,f}(t)=\int\frac{d\nu_{Z,f}(\lambda)}{1+t^2\lambda},
 \qquad
  D_{s,Z}(f)=c_s\int\lambda^{s/2}\,d\nu_{Z,f}(\lambda),\qquad
  c_s=\int_0^\infty\frac{u^{1-s}}{1+u^2}\,du .                     \tag{1}
$$
故 $0\le1-A_{Z,f}(t)\le\min(1,a_Z(f)t^2)$。所有 $D_{s,Z}$ 有限且严格正。

## 分数幂极限

设 $X,Y$ 依[幂次复合 (1)](cascade.md)有共同短距列及共同单位，极限为 $U_X,U_Y$。取固定宏观非负光滑紧支概率窗 $g$，$L>0$。存在同一列非负光滑紧支概率窗 $g_j$，支撑在 $\operatorname{supp}g$ 的趋零邻域，作为测度弱收敛到 $g\,dx$。对 $Z=X,Y$ 同时有
$$
  \boxed{\quad
    Q_Z(t g_j)\longrightarrow
        Q_Z(S_Z(t)g),\qquad
      S_Z(t)=\frac{t}{\big(1+sL D_{s,U_Z}(f)t^s\big)^{1/s}}
                       \qquad(t>0).\quad}                          \tag{2}
$$
同时可传递三个量。

* [对数积分](../coefficient/entropy.md)中的 $E_Z(g_j)$，用 $Q_Z(S_Z(t)g)$ 替换被积项的磁荷。
* $D_{r,Z}(g_j)$，$0<r<s$，用 $Q_Z(S_Z(t)g)/t$ 替换 $A$。
* [最佳比稿](bound.md)中的 $H_{n,r,Z}(g_j)$，任意实 $n>0$，$0<r<n$，同样以极限磁荷替换。

弯曲量 $D_s$ 使用微观切线。同一份 $g_j$ 可对上述全部固定阶数同时适用。

## 一次混合

先取有限表 $w_\ell,b_\ell>0$，$\sum w_\ell=1$。按[幂次复合 (3)](cascade.md)用宏观窗 $h$，微观窗 $f$，系数 $c_\ell=w_\ell/b_\ell$。可在 $\operatorname{supp}h$ 的趋零邻域选择中心，按共同趋一因子精确调整总质量。所得 $h_\delta$ 为概率窗且作为测度弱收敛到 $h\,dx$，有效剂量为
$$
                     \psi_Z(t)=\sum_\ell w_\ell
                                 q_{U_Z,f}(b_\ell t)/b_\ell .
                                                                    \tag{3}
$$
对每张固定有限表，$a_Z(h_\delta)$ 一致有界。详述如下。记短距磁单位 $a_\delta$，中心数为 $O(a_\delta)$，间距至少 $c a_\delta^{-1/3}$，各小窗质量至多 $C/a_\delta$。三次能量核为直径处的二点。三标同窗部分每小窗至多 $C a_\delta^{-3} a_\delta^2$，用本窗尺度归一二点的滑动幂上盖及近对角可积性。若任两窗不同，任选一对不同窗的标，直径处二点以上述两标间二点的固定倍作上盖。固定其中一标，余一标在距离 $r\gtrsim a_\delta^{-1/3}$ 内的候选质量至多 $Cr^3$，按二幂层与 $r^{-2\beta}$ 上盖求和。第三标的总质量至多一。由此得到所称上盖。因此 (1) 直接支配每个固定有限表的对数积分与 $D_r$。$H_{n,r}$ 只用线性上盖和共同支撑上盖。

(3) 可按任意固定次数复合。最细格先送极限，随后逐层向外。对固定次数、固定表，若已代入若干步的函数 $\psi$，则 $0\le\psi(t)\le t$，在原点 $1-\psi(t)/t=O(t^2)$。用
$$
       0\le1-Q_Z(\psi(t) h)/t
                 \le 1-\psi(t)/t+a_Z(h)t^2                         \tag{4}
$$
核对下一层积分即可。外层窗在内层取极限时固定，随后依次使用刚才的三次上盖，不要求对所有层数统一。最后令某一档 $b_\ell\downarrow0$，便可在 (3) 中把该项换成 $w_\ell t$，由 $1-A\le a t^2$ 传递积分。

## 迭代与两端

先限定 $b$ 在 $[1/M,M]$。用正表 $\theta_\ell$ 在此区间逼近测度 $b^{-1-s}db$，各小区间取其真实质量及内部一点，最大对数长度至多一并趋于零。对每张表取 $\eta=L/N$，$N$ 大到 $\eta\sum\theta_\ell<1$。在 (3) 取各档质量 $\eta\theta_\ell$，剩余质量用线性档。故一步恰为
$$
   t\mapsto t-\eta t\,d_Z(t),\qquad
   d_Z(t)=\sum_\ell\theta_\ell[1-A_{U_Z,f}(b_\ell t)] .
$$
连做 $N$ 次后令 $N\to\infty$。在每个正紧区间及其下方，右侧速度局部 Lipschitz，路径非负且不超过初值。一次 Euler 逼近给常微分方程 $\dot y=-y\,d_Z(y)$ 在时刻 $L$ 的解。固定表时下界也可用 $y(L)\ge t e^{-L\sum\theta_\ell}$。再将表加密，最后送 $M\to\infty$，有
$$
         d_Z(t)\longrightarrow
            \int_0^\infty[1-A_{U_Z,f}(bt)]b^{-1-s}\,db
                      =t^s D_{s,U_Z}(f).
$$
收敛在每个 $[0,T]$ 一致，按 $C\min((bt)^2,1)$ 及两端积分看出。极限速度局部 Lipschitz，用极限速度的 Lipschitz 常数及速度的一致误差作 Grönwall 比较即可。极限方程 $\dot y=-D_{s,U_Z}(f)y^{1+s}$ 的解即 (2)。

穿过这几次极限时，每份表都有 $d_Z(t)\le Ct^s$，常数与表及 $M$ 无关。因为每个 Euler 步都不增加剂量，$N$ 步有效剂量 $\psi$ 满足
$$
                            0\le1-\psi(t)/t\le C L t^s .
$$
由 (4) 可对 $r<s$ 的 $D_r$ 和对数积分统一支配。$H_{n,r}$ 在大段用 $Q_Z(tg)\le C_g$。抽取对角列时先保留可数稠密剂量与阶数，并使 $D_r$ 在趋近 $s$ 的一列阶数上逐一收敛。后者控制一切较低阶及对数积分在原点附近的尾，剂量收敛用保序和连续性扩展至全部正值。无穷远处始终有共同支撑盒、质量一。故可取得 (2) 所述的一列。

## 最佳比连续排成一侧

回到[最佳比稿](bound.md)的共同回返、二点核双向可比的前提。对 $0<s<2$ 定
$$
                d_s=\frac1s\log\sup_f\frac{D_{s,Y}(f)}{D_{s,X}(f)},
      \qquad d_0=d,\qquad d_2=c
$$
其中 $d,c$ 是该稿的磁荷对数积分和三次最佳差。则
$$
          \boxed{\quad
                  d_0\ge d_r\ge d_s\ge d_2
                           \qquad(0<r<s<2).
                 \quad}                                            \tag{5}
$$
上确界有限性也由以下证明给出。固定 $s,f$，应用 (2) 形成 $g_j$，先在每个固定 $L$ 送 $j\to\infty$，再送 $L\to\infty$。写 $B_Z=s L D_{s,Z}(f)$。在 $D_r$ 的极限中，把 $Q_Z(S_Z(t)g)$ 换成 $S_Z(t)$，误差至多
$$
   C_g\int_0^\infty S_Z(t)^3 t^{-2-r}\,dt
                                     =O_{g,r,s}(B_Z^{(r-2)/s}).
$$
余下的积分为 $B_Z^{r/s}$ 乘只依赖 $s,r$ 的正数，即
$$
        \int_0^\infty [1-(1+u^s)^{-1/s}] u^{-1-r}\,du .
$$
取两边比得 $d_r\ge d_s$。在 $E_Y-E_X$ 中同一替换用 $r=0$ 的误差，剩余
$$
       \int_0^\infty\left[(1+B_X t^s)^{-1/s}
                         -(1+B_Y t^s)^{-1/s}\right]\frac{dt}{t}
                      =\frac1s\log(B_Y/B_X).
$$
得到 $d_0\ge d_s$。最后对每枚固定 $f$，$(2-r)D_{r,Z}(f)\to a_Z(f)$ 当 $r\uparrow2$，故 $d_s\ge d_2$。不必在趋向二的极限与上确界间作交换。

还有一个端点连续性。对固定 $f$，
$D_{s,Z}(f)=s^{-1}+E_Z(f)+o_f(1)$ 当 $s\downarrow0$，直接分开 $0<t<1$ 与剩余部分。于是
$$
              \lim_{s\downarrow0} d_s=d_0 .                         \tag{6}
$$
因此把[最佳比 (1)](bound.md)插入 (5)，得到从硬钉、任意正幂积分、对数积分、磁荷谱零至一次正矩、三次项的一串单向界。仍未把其中的两端压成同一常数。
