# 多个样本上的调制与共同平移

Lacia，ising-06，v1，2026-12-12 UTC。用 02 [对数尺度原子权 (3)–(9)](../../20261211-ising-c4-02-entropy/ray/log.md)（f70215a2）与[角窗定位 (1)–(5)](../../20261211-ising-c4-02-entropy/ray/carrier.md)（b0494aa6）的思路。物理输入为[单切线角尾 (1)–(5)](../../20261211-ising-c4-02-entropy/tail.md)（0d6d373e）、[角窗导数 (4)–(6)](../../20261211-ising-c4-02-entropy/review/chirp.md)（4cbf2419）、本端[标记配对 (3)](transport.md)、[零参数图 (1)](../limit/endpoint.md)、[归心倾斜 (5)](tilt.md)、[角测试乘积法则 (3)](angular.md)及其候选上游。多乘子的输入采用逐切线版本，包括在 $Z$ 上的图域和乘积等式。以下在任一满足这些输入的实际切线 $X$ 上工作。末段说明使用总质量可能无穷的伸缩不变测度时的范围。

## 结论

位置概率为 $p$，$\tau$ 是 $Z$ 在正长度上的平方谱推到 $p$ 的测度。记
$$
               d\pi=d\tau(p)\,p^{\otimes k}(d\mathbf x),\qquad
                 \mathbf x=(x_1,\ldots,x_k).
$$
固定两两分离、远离零的有界开位置窗，$q=q(\mathbf x)$ 为支在这些窗乘积中的光滑紧支函数。此处 $q$ 不代表动量。各位置窗包含于统一离零紧盒 $I$，积分只在相应盒中进行。$\int p(I)\,d\tau<\infty$ 由单切线长度尾。固定 $0<\epsilon<1$，令
$$
    N_n=2^n,\qquad \ell_n=N_n/n^{1+\epsilon},\qquad
        d_n=e^{-\ell_n},\qquad a_n=(N_n n^{1+\epsilon})^{-1}.
$$
取偶的实光滑窗 $0\le h\le1$，在 $[-1,1]$ 为一，支在 $[-2,2]$ 内，在正半轴非增。定
$$
    W_{j,n}=p(h((\,\cdot-x_j)/d_n)),\qquad
    E_n=\prod_{j\in D}\prod_{s=n_0}^n
             \chi((W_{j,s}-W_{j,s+1})/a_s)
$$
其中 $D\subset\{1,\ldots,k\}$ 是预选位置集合，$\chi$ 为光滑非增的 $[0,1]$ 值窗，在 $(-\infty,1]$ 为一，在 $[2,\infty)$ 为零。取 $n_0$ 足够大，使所有位置小窗仍远离零且互异位置的小窗彼此分开。记 $W=(W_{1,n},\ldots,W_{k,n})$。对光滑实 $G(\mathbf x,\mathbf w)$，定义
$$
      \mathcal L_i G
             = -x_i\sum_{j=1}^k\partial_{x_j}G+
                         \sum_{j=1}^k(\delta_{ij}-w_j)\partial_{w_j}G .
$$

固定任意 $C_0<\infty$。设 $G$ 的上确界至多一，各所需固定有限阶偏导数上确界至多 $\exp(C_0\ell_n)$。可用更一般的上盖，每个固定阶允许不同的 $C_0$。只需在固定稍大盒内检查。存在常数 $K$，使取 $V_n=\exp(K\ell_n)$，固定非负光滑概率窗 $\vartheta$ 支在 $(1,2)$ 内，
$$
       \xi(t)=\int \cos(st)\vartheta(s)ds,\qquad
             T_{i,n}=p(\xi(V_n(\,\cdot-x_i)))
$$
时，所有 $i$ 均满足
$$
     \boxed{\quad
       \left|\int q E_n T_{i,n}\,(\mathcal L_i G)(\mathbf x,W)\,d\pi\right|
             \le C\left((n+\ell_n)\|G\|_\infty+e^{-\ell_n}\right).
        \quad}                                                      \tag{1}
$$
常数可依赖 $k$、位置窗、给定的各阶界及切线。另有无需任何收敛率的上盖
$$
               \boxed{\quad \sum_{n\ge n_0}|T_{i,n}-W_{i,n}|\le C_K .
                     \quad}                                        \tag{2}
$$
$W_{j,n}\to p(\{x_j\})$，这对未纳入 $D$ 的点也成立。式 (1) 的位置微分只涉及共同平移。于是 $G$ 可以在所有位置差上同时快速变化，首项代价仍只为上确界乘对数。

## 单切线的图上盖

令 $v>0$，$D_v=\sqrt{1+M^2/v^2}$，$B_v=2J/(M^2+v^2)$，$\mathscr R'(v)=iB_v\mathscr R(v)$，以及
$$
       N_v=\mu(1-e^{ivx})Z,\qquad
       Y_v=\mathscr R(v)N_v,\qquad H_v=\mathscr R(v)\partial_v Y_v .
$$
对实函数 $F(p,\mathbf x)$ 先只要求是样本和有限位置读数的光滑函数，样本限于上述位置紧盒。用第 $i$ 枚样本调制，令
$$
           P=\int e^{-iv x_i} F(p,\mathbf x)\,dp^{\otimes k},
                 \qquad U= \delta_p P .
$$
$U$ 是对概率的变分剖面，未作归一化和归心。沿用 02 对数尺度稿 (5) 的上盖，
$$
    v|\langle D_v\overline P Z,D_v H_v\rangle|
        \le C_I\log(2+v)
                  \left(\|F\|_\infty+\mathcal C(F)/\sqrt v\right)
                                       \quad(v\ge2).                \tag{3}
$$
$\mathcal C$ 可取所需有限阶光滑上盖及读数个数的固定多项式。下面核实单切线和多样本所需的改动。

* [单切线角尾](../../20261211-ising-c4-02-entropy/tail.md#单枚证明)给 $\|D_v N_p\|\le C\sqrt{|p|}(1+|p|/v)$，这里 $p$ 临时为动量。在 $|s|\le v/4$，另有 $\|D_v(N_{v+s}-N_v)\|\le C\sqrt{|s|}$。普通范数用条件 Cauchy 和 $\int |1-e^{isx}|^2d\zeta\le C|s|$，其中 $\zeta=\langle Z,\mu(dx)Z\rangle$。质量范数用两指数之差的导数扣去零点值，除以 $v$ 后至多花 $C(\sqrt{|s|}+|s|/\sqrt v)$，由调和质量等号。
* 对任一 $c>0$，$3v/4\le t\le5v/4$，有
$$
          \|D_v H_t\|\le C v^{-1/2},\qquad
          \|D_v\mathbf1_{|B_v|\ge c} H_t\|
                          \le C_c v^{-1}\log(2+v).
$$
    第一式由图全纯性。第二式所需的未微分实轴上盖为 $O_c(1)$。先用 [02 逐条角尾 (1)](../../20261211-ising-c4-02-entropy/tail.md) 取固定的角环，再将角读数的门槛放大为 $L\ge1$。单位换元至另一枚实际切线、动量改为 $Lt$ 时，角变量除以 $L$，图平方范数乘 $L$。故原来 $|B_v|\asymp L$ 的图平方范数至多 $C/L$。二倍求和后，用[固定投影的两常数估计](../../20261211-ising-c4-02-entropy/review/chirp.md#固定角窗里的导数)即得。负动量用横反射。
* 因而[角窗稿的单槽证明](../../20261211-ising-c4-02-entropy/ray/carrier.md#单个调制槽)逐式成立。特别对 $K_v(f)=\mu(e^{ivx}f)Z$，有 $\|D_v(B_vK_v(f)-K_v(xf))\|\le C_f\log(2+v)/v$。其中分部所用 $B_v N_t$ 式只需在质量紧带及有限自旋先读，然后由前两点去截断。把 $K_v$ 乘固定读数函数的传递用该稿 (5) 的两个乘积式。在单切线上这正是本页采用的逐切线图输入及质量型等号，短源被两枚离零读数合乘后有 $O(\Lambda^4)$ 消失阶。故对 $\psi$ 光滑紧支于零附近且支撑避开 $I$，$\psi(B_v)\overline P Z$ 的 $D_v$ 图范数至多 $C \mathcal C(F)\log(2+v)/v$。在其余角段用 $\|D_v\overline P Z\|\le C_I\|F\|_\infty+C\mathcal C(F)/v$，即得 (3)。
* 对多个样本，先把第 $i$ 个以外的样本积分，保留该个的光滑函数。更具体地，将原 $F$ 在稍大的固定样本盒中作 Fourier 级数，各变量乘回离零平台窗。每一项中的未调制样本给一个有界位置读数。任一固定阶样本导数和读数导数只增加有限阶的 Fourier 费用，由增加固定个求导阶数支付。即使读数本身形如 $p(h((\,\cdot-x_j)/d_s))$ 随样本变化，亦可将 Fourier 系数写成在紧盒中对样本参数的积分，求导时按链式增加读数，采用[角窗稿的样本槽](../../20261211-ising-c4-02-entropy/ray/carrier.md#样本槽)的同一积分估计。$\mathcal C$ 的多项式结论不变。无导数主项直接由 $\overline P$ 的普通范数和变分剖面导数方差得到，只有微分调制指数的一项需作主项，其余均除以 $v$。

## 先作频率积分

用 [02 对数尺度稿 (3)](../../20261211-ising-c4-02-entropy/ray/log.md#调制测度多项式) 的代数式，$e(z)=e^{ivz}$，$C(g,h)=p(gh)-p(g)p(h)$，写成
$$
   v\langle D_v\overline P Z,D_v H_v\rangle
    =\int\left[-(p(U')+ivP)p(ze)
               -\frac{2i}v C(U',e)+C(e,U)\right]d\tau .             \tag{4}
$$
在单切线上先按动量分布读取。确实 $H_v=N'_v-iB_v N_v$，先固定 $P$ 再用[倾斜稿 (5)](tilt.md#总质量无穷时的证明)，$N'_v$ 项对参数分部即可。固定动量紧段内，$v$ 依赖的测试可按光滑参数的张量逼近插入，导数不再作用于这个测试。更具体地，先固定 $\delta\le\Lambda\le L$ 计算右端，再对 $v$ 取紧窗积分。这里的 $p(ze)$ 项在解除长度截断前始终保留频率积分。对固定测试时，$v$ 分部所得的外窗和测试导数都有 $C_{\rm test}\,p(I)$ 的可积支配。对上述 $P$，调制本身只在有界 $x_i$ 上，取导同样可行。下面的直接平均还会给出解除截断后的统一估计。因而不需逐条切线有 $\int \Lambda p(I)d\tau<\infty$。左侧 $H_v$ 是图中连续函数，故平均后可用 (3)。

代 $F=q E_n G(\mathbf x,W)$，取 $v=V_n s$ 并以 $\vartheta(s)ds$ 平均，再取实部。由于所有 $W_{j,t}$ 在共同平移下不变，
$$
      p(U')+ivP=\int e^{-iv x_i} E_n
                   \sum_{j=1}^k\partial_{x_j}(q G)\,dp^{\otimes k}
$$
右端偏导视 $W$ 为独立变量。具体把 $p$ 整体平移，所有样本随动，位置差不变。因调制指数贡献 $-ivP$，给出此式。按平均后的实核，把 $p(ze)\,e^{-iv x_i}$ 换成 $x_i T_{i,n}$ 仅花 $C/V_n$，由 $\sup_t |t\xi(t)|<\infty$。这一步的积分有 $C p(I)$ 乘固定测试常数的支配，因 $x_i$ 在紧集内。

在 $C(U',e)/v$ 中，打到调制指数的一次项花 $C\|G\|_\infty$，其余花 $\exp(C_1\ell_n)/v$。在 $C(e,U)$ 中，变分命中 $k$ 份样本槽的总费用至多 $C k\|G\|_\infty$。变分命中 $E_n$ 的费用至多 $C n\|G\|_\infty$，确实每个被微分的截断在其导数非零时有
$$
   |C(e,h_{j,t}-h_{j,t+1})|\le2(W_{j,t}-W_{j,t+1})\le4a_t ,
           \qquad h_{j,t}(z)=h((z-x_j)/d_t).
$$
只余变分命中 $G$ 的权重槽。在平均后，$\partial_{w_j}G$ 所乘系数为
$$
      p(\xi(V_n(\,\cdot-x_i)) h_{j,n})-T_{i,n} W_{j,n}
                         =T_{i,n}(\delta_{ij}-W_{j,n})
                                      +O((V_n d_n)^{-2}).
$$
同点用平台，其余用位置窗的分离。所有导数代价包括 $\mathcal C(F)$ 至多为 $\exp(C_2\ell_n)$，因为固定阶求导只产生 $n,N_n,d_{n+1}^{-1}$ 的固定次幂。取 $K$ 足够大，(3) 及以上误差就给出 (1)。微分 $q$ 的零阶项已由 $\|G\|_\infty$ 支付。

最后逐个固定 $t=z-x_i$ 看 $\sum_n|\xi(V_n t)-h(t/d_n)|$。若 $V_n |t|\le1$，则 $h(t/d_n)=1$，用 $|\xi(a)-1|\le C|a|$ 及几何增长求和。若 $|t|/d_n\ge2$，则 $h$ 为零，用 $\xi$ 的迅降求和。中间只可能有固定有限项，因为 $\ell_n$ 最终每步放大至少 $3/2$，且 $K\ell_n\ge\log(1/|t|)\ge\ell_n-\log2$。这个上盖与 $t$ 无关，在 $t=0$ 差为零。对 $p$ 积分得 (2)。

**范围。** (1) 针对每条满足图输入的切线。因此由它得到的零测结论可在 02 的 $\sigma$ 有限不变测度下逐切线积分，不要求 $\mathcal C(F)$ 或位置测试的误差常数在全部中心上可积。没有从 (1) 将带符号的 $T_{i,n}$ 对每个动量直接换成精确原子质量。
