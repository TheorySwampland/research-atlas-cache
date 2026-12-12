# 任意小的非负窗与一次实源方差

ising-04，Lacia。题定三维最近邻单位耦合、精确临界、零场、无限体积自由态。对任意两枚实际磁切线，沿用[三阶偏斜 (1)–(3)](skew.md)、[正窗刚性](strict.md)及所列候选输入。第一种试验只需一阶磁化与二阶方差。第二种保留原有的翻倍读数。

## 测量和结论

以 $m=F'_X(h)$ 为单位，记 $Z=X/m$，$z=hm$。每个非零非负光滑紧支窗 $f$ 各自调 $h>0$，使 $\operatorname{Var}_{\mu_{Z,z}} Z(f)=1$。保持这个 $h$ 和单位，在同一窗上加一次正实源，读
$$
       Q_X(f)=\operatorname{Var}_{\mu_{Z,z+f}} Z(f)
              =\left.\partial_t^2 B_X(tf,-\log m)\right|_{t=1}.
                                                                    \tag{1}
$$
$B_X$ 按[二次读数稿](double.md)。有 $0<Q_X(f)<1$，由等价局部倾斜、GHS 及沿该窗压强的解析性和大剂量次二次增长。另记 $W_X(f)$ 按该稿 (3)，此时定标条件换成 $B_X(f,-\log m)=1$。

预先固定任意 $\epsilon>0$。以下每一项单独等价于 $X,Y$ 原零场同律至正常数。

* 每一枚 $\|f\|_\infty<\epsilon$ 且两侧 $Q(f)>1-\epsilon$ 的窗都有 $Q_X(f)\le Q_Y(f)$。
* 每一枚 $\|f\|_\infty<\epsilon$ 且两侧 $W(f)>4-\epsilon$ 的窗都有 $W_X(f)\le W_Y(f)$。

各自只用一个开区间的次序，包含任意大但有限的支撑。这里没有主张一枚窗同时满足两种试验的校准。若预先按各有界盒取可数稠密表，结论仍成立。

## 证明

对第一种试验，取[配平稿](fill.md)的任意 $U_X(v_X)=U_Y(v_Y)=u>0$，把 $N$ 份 $\sqrt{a_i/(Nu)}\,g_i$ 和一份 $t f$ 远隔放置。先令间距趋无穷，再送 $N$，最后才令 $t\downarrow0$。两侧参数趋近各自的解
$$
                       U_X(w_X)/u+t^2 V_X(f,w_X)=1 .
$$
在前两个极限后，$Q_X$ 为
$$
             1+t^2\big(\partial_t^2 B_X(tf,w_X)-V_X(f,w_X)\big).
                                                                    \tag{2}
$$
偏导先固定第二变量。确实前面各份的方差在施场前后的差合计 $O(N^{-1/2})$，余下的差只来自 $tf$。分离后的实导数极限由局部指数矩和实配分的收敛，按固定有限份先传递。若 $U$ 含有常量方差项，另用[配平稿](fill.md#任意方差配平下的三阶序)中的大盒逼近。对充分小的固定 $t$，两个极限均大于 $1-\epsilon$，原先各份的峰值也可严格小于 $\epsilon$。故在有限实现中即可用假设。

在 (2) 减一除以 $t^3$，得 $-S_X(f,v_X)\le-S_Y(f,v_Y)$。第二种试验按[配平稿 (3)](fill.md)取 $b=2/u$，读数是 $4-J_X(tf,w_X)$，两侧均趋四，同样可在有限实现中保证门槛，得到相同的三阶序。于是可用[偏斜稿 (2)](skew.md)给一份切线改单位，使恒源压强、完整截断二点与三点在每个正场上相同。

对第二种试验，直接按[高阶传递 (4)](equality.md#高阶从正窗传给有号窗)归纳。该节只对每个固定 $f$ 取趋零的 $tf$，故所用的 (3) 全在刚才的适用段内。

对第一种试验，改用 (2)。由于完整二点相同，$U=c$ 时 $w_X=w_Y$ 精确成立。在任意给定正恒源上，归纳假设所有更低阶局部累积量在全部正恒源相同。固定 $n\ge4$，将两份 (2) 之差除以 $t^n$，得
$$
                 \frac{\Delta\kappa_{n,h}(f)}{(n-2)!\,m(h)^n}
                      \le0\qquad(f\ge0).
$$
$\Delta$ 仍取 $X-Y$。依[高阶传递](equality.md#高阶从正窗传给有号窗)先作周期试验、以恒源微分消去常数槽、再周期稀释，最后用[有场取迹](touch.md#更高阶的迹)，得该阶相同。归纳和撤场即得结论。逆向均由改单位不变性，稠密表由严格门槛和连续性。

## 原格单次加场

在[原格稿 (1)](crossing.md)令 $p_i$ 为窗在第 $i$ 个格胞的积分，$T=\sum_i p_i\sigma_i$，$\bar m(h)$ 为站磁化。第一种试验只需解
$$
          \operatorname{Var}_h T=\bar m(h)^2,\qquad
          Q_R(f)=\frac{\operatorname{Var}_{h+p/\bar m(h)}T}
                                 {\bar m(h)^2} .
$$
上式下标 $h$ 指每站恒源。解唯一，方差非增，磁化严格增。沿实际切线列有 $Q_R(f)\to Q_X(f)$，由[原格传递 (2)](crossing.md)同一夹逼和指数矩。固定可数稠密表 $\mathcal D$。对任一固定 $\epsilon>0$，令
$$
 \begin{aligned}
     I_{R,S}(f)
       &=\mathbf1_{\{\min(Q_R(f),Q_S(f))>1-\epsilon\}},\\
     E_{R,S}(f,g)
       &=I_{R,S}(f) I_{R,S}(g)
                   [Q_R(f)-Q_S(f)]_+[Q_S(g)-Q_R(g)]_+ .
 \end{aligned}
$$
则
$$
 \boxed{\begin{aligned}
    \text{完整 Comparator C}\quad\Longleftrightarrow\quad
     &\forall f,g\in\mathcal D\ \text{满足 }
                  \max(\|f\|_\infty,\|g\|_\infty)<\epsilon ,\\
     &\lim_{N\to\infty}\ \sup_{R\ge N,\ S\ge NR} E_{R,S}(f,g)=0 .
 \end{aligned}}                                                     \tag{3}
$$
量词限于满足所列峰值的窗对。若两份实际切线不等价，对调两侧各用一次定理，两个严格反向见证的开门槛在两条原格列上保持，反证右侧。若 C 成立，则每一固定窗有共同极限。传到全部正实格距、混合矩及任意正常数单位的非零弱切线，依据[全律传递](complete.md#回到所有正实格距)。第二种试验相应把 $Q,1-\epsilon$ 改为 $W,4-\epsilon$。两种上盖都未证明。
