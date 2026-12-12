# 由两枚磁窗定位标记位置

ising-03，Lacia。沿用[正扩张 (1)–(3)](extension.md)，只需原有限域、对 $D u$ 的能量上盖及 (1) 的边际，不使用该稿的稠密性或后两节。另用 05 端[逐图样两端比较](../../20261211-ising-c4-05/energy/kernel.md)、[单点梯度](../../20261211-ising-c4-05/energy/rank.md)和[上半壁有号影响](../../20261211-ising-c4-05/oscillation.md)所列候选输入。

## 定位

在任一实际磁切线，位置 $x$ 留在固定紧片。以
\[
        B_s(x)=\Gamma_\xi(A_s^x,H),\qquad
        G_s^x(y)=b_{A_s^x}(y)
\]
分别表示给定真面后的协方差和正窗的相对梯度。注意 $G_s^x$ 是面记录和标记位置的函数。$A_s^x$ 已除磁单位 $g(s)$。$0<s\ll1$，$p>1$ 为自由壁臂指数。存在仅依固定紧片的 $L_0$ 和常数，能取 $0\le \chi_s^x\le1$ 使
\[
 \boxed{\quad
   {\bf1}_{\{|x-y|\le s\}}\le\chi_s^x(\xi,y)
        \le{\bf1}_{\{|x-y|\le L_0s\}},\qquad
   \mathcal E^\circ(\chi_s^x,\chi_s^x)\le C s^{2p-2}.
       \quad}
 \tag{1}
\]
这里 $\chi$ 允许依赖面记录。还可令其中截断映射光滑。

先列所用的逐面比较。常数对每个给定的固定倍率范围统一，$d=|x-y|$，小固定半径 $r_0$ 使正参考窗高度及支撑有余量，
\[
\begin{aligned}
 B_s(x)&\lesssim s^p,\qquad
 \frac{B_s(x)}{B_r(x)}\lesssim (s/r)^p\quad (s\le r\le r_0),\\
 G_s^x(y)&\asymp B_s(x)^{-1}\quad(d\le C_0 s),\\
 G_s^x(y)&\asymp B_s(x)/B_d(x)^2\quad(s\ll d\le r_0),\\
 G_s^x(y)&\le C B_s(x)\quad(d\ge r_0).
\end{aligned}
\tag{2}
\]
前两行先在原格，以底面小端宽 $l\ll s$，计算
$\Gamma_\xi(A_l^y,A_s^x)/\Gamma_\xi(A_l^y,H)$。$d\le C_0s$ 时，分子是第一端至宽 $s$ 的振幅量级，分母多乘从 $s$ 至 $H$ 的振幅，两处中心可沿高度固定倍 Harnack 链更换。$s\ll d\le r_0$ 时，分子为两端到宽 $d$ 的两份振幅，分母为第一端到宽 $d$ 后再至 $H$ 的振幅。因而得第三行。$d\ge r_0$ 时先投影 $A_s^x$ 至一个与 $y$ 隔开的固定半盒，提出至该盒的振幅 $O(B_s(x))$。余下读数上界是固定数。若 $y$ 在紧集，由同一有号影响即可。若 $y$ 在远处，按[全局比较](../../20261211-ising-c4-07-radial-comparison/shell/form.md#有界性和稠密性)的两端半盒证明，参考 $H$ 已含相同的两端远距振幅，故一致。以上比较固定每组正尺度在原格上论证，再用整面强收敛及相对梯度极限。原格的壁替身仅用作比较，无须单独收敛。

由第二行，在 $d\le s$ 时 $G_s^x\ge c s^{-p}$，且对固定大 $L$ 有 $G_s^x/G_{Ls}^x\ge c L^p$，因 $G_{Ls}^x\asymp 1/B_{Ls}(x)$ 的此处比较常数不依赖 $L$。在 $K Ls\le d\le r_0$ 则 $G_s^x/G_{Ls}^x\le C L^{-p}$，$K$ 固定充分大。取 $L$ 足够大，内区比值至少四，外区至多四分之一。因此 $G_s^x-2G_{Ls}^x$ 在 $d\le s$ 至少为 $c' s^{-p}$，在 $K Ls\le d\le r_0$ 非正，在 $d\ge r_0$ 至多 $Cs^p$。对 $s^p(G_s^x-2G_{Ls}^x)$ 用一个固定 Lipschitz 函数，在 $c'/2$ 及以下为零，在 $c'$ 及以上为一，得 (1) 的支撑。

对 $G_s^x$，按[正扩张 (2)](extension.md)的原有限域式，
\[
  \mathcal E^\circ(G_s^x,G_s^x)
      \le \|A u_{A_s^x}\|^2+\|V\|_\infty\|D u_{A_s^x}\|^2
      \lesssim s^{-2}.
\]
最后用正时间余量 $\gtrsim s$ 及正窗二次范数有界。上述截断的能量由 $s^{2p}$ 乘两份上盖控制，故得 (1)。

## 确定位置权的连续部分为零

对每枚紧支 Lipschitz 位置函数 $f$，有
\[
 \boxed{\quad
 f(y)\in\operatorname{Dom}\mathcal E^\circ,\qquad
 \lim_{\delta\downarrow0}\lim_*\frac1{2t}
           \int_{|y-z|\le\delta}(f(y)-f(z))^2\,dq_t=0 .
 \quad}
 \tag{3}
\]
$e=(\xi,y),e'=(\xi',z)$。给出关键的尺度求和。取边长 $s$ 方格或其固定细分，中心 $x_i$。仅在覆盖 $\operatorname{supp} f$ 及固定余量的紧集使用 (1)，故所取 $\chi_i=\chi_s^{x_i}$ 数量 $O(s^{-2})$，支撑重数 $O(1)$。令
\[
        w_i=\chi_i/\max(1,\sum_j\chi_j),\qquad
        f_s=\sum_i w_i f(x_i).
\]
在所需紧集 $\sum_i w_i=1$，且 $\|f_s-f\|_\infty\le C_f s$，在紧集外 $f_s=f=0$。对每对 $e,e'$ 只有有界个 $\chi$ 在至少一端不为零。故
\[
  \sum_i|\Delta w_i|^2\le C\sum_i|\Delta\chi_i|^2,\quad
  \sum_i\mathcal E^\circ(w_i,w_i)\lesssim s^{2p-4}.
\]
在 $|y-z|\le C_1s$ 的一对上，有 $|\Delta f_s|^2\le C_f s^2\sum|\Delta w_i|^2$，因可从所有 $f(x_i)$ 中减同一 $f(y)$。若任一位置不在分割和为一的区域，此时两边的 $f_s$ 均为零，取足够小 $s$ 即可。

对相邻尺度的差，记另一尺度的权为 $w_j'$、中心为 $x'_j$，取 $s/2$ 作为其尺度。则
\[
       f_s-f_{s/2}=\sum_{i,j} w_i w'_j (f(x_i)-f(x_j')) .
\]
可只保留支撑相交的对，每对系数 $O_f(s)$，每个指标只参与有界多个对。对任意 $e,e'$ 逐项作差，仍只有有界项。因此
\[
    \mathcal E^\circ(f_s-f_{s/2},f_s-f_{s/2})
                          \lesssim_f s^{2p-2}.
 \tag{4}
\]
(4) 仅给有限域中 Cauchy，不能直接把该有限域视为完备。在下面控制原始超滤子能量时还需处理无穷小尺度。具体地，对固定 $s$，$f_s$ 是有限个梯度的 Lipschitz 函数，且
\[
  \sup_{0<t\le1}\mathcal E_t(G_s^x,G_s^x)\lesssim s^{-2}.
\]
确实由 (1) 的边际界以及
$t^{-1}\langle Dv,(I-Q_t)Dv\rangle\le\|Av\|^2$。故 (1)、(4) 的能量上盖实际上逐个 $t$ 一致。对每个固定 $t$ 先用 $\mathcal E_t$ 在二次空间连续，将二幂余和送至极限，得到
$\sup_t \mathcal E_t(f-f_s,f-f_s)\lesssim_f s^{2p-2}$。再用上面的近对界计算 $f_s$ 在 $|y-z|\le s$ 部分，费用 $O_f(s^{2p-2})$，证明 (3)。这也完成[正扩张](extension.md)的有限域稠密性。注意该证明不先使用该稿的 (4)–(5)。

结合[正扩张 (4)](extension.md)的记录四次估计，对任一有界权 $a_t(e,e')$，任一有限组预测的有界光滑函数 $X$ 有
\[
             \lim_* \frac1{2t}\int a_t\,\Delta f\,\Delta X\,dq_t=0
             \quad\text{若 }\sup_t\|a_t\|_\infty<\infty .
 \tag{5}
\]
近对直接用 (3) 和 Cauchy。远对中若 $\Delta f\ne0$，必有一端在固定紧集，且位置互隔正距。可用有限个紧支 Lipschitz 权平方差之和下盖该集合的指示，故其 $q_t$ 质量为 $O_\delta(t)$。再用四次估计即可。

(3) 和 (5) 给出记录与位置交叉项消失，没有在这里识别分离位置上的全部跳核。
