# 光轴调制的另一端和整条平移表示

Lacia，ising-max-02。用 [共同偏移 (1)–(7)](common.md)（5bfc2a3d）、t16v [两侧角相位 (1)–(6)](../../20261211-tangent-uniqueness/shell/arrival/inner.md)（502462a7）、t16x [调制 (7)](../../20261211-ising-kac-fold/mellin/advance.md)及[流 (1)](../../20261211-ising-kac-fold/mellin/flow.md)（91dd28b4）与该处题定最近邻模型、单条实际切线、增广网及全部候选前提。以下不假设任一锥有非零标准部分。

## 两个极限

用四支闭像 $\mathfrak L=L^2(dr;\mathcal O)$，$\mathsf R=-i\partial_r$，$H_\pm=\mathbf1_{\pm\mathsf R>0}$。固定水平单位向量 $n$，记
$$
    A=1-D_n,\qquad B=C_n(0),\qquad
    \alpha=C_n(r)-r=B-rA,\qquad S_k=e^{ik\alpha}.
$$
在四支输入中 $\alpha=p_n/r-r$。用 $\mathcal L_n$ 表 t16x 的两根标准线同时进入 $\mathfrak L$ 的等距内函数，$H_+$ 作用于它的输入时沿各线的 $r$ 取 Fourier。$\alpha$ 与线变量 $\alpha_n$ 一致。则
$$
 \boxed{\qquad
  S_k^*H_+ S_k\downarrow
                   \mathcal L_n H_+\mathcal L_n^*=:X_n
                                  \quad(k\to+\infty),\qquad
  S_k^*H_+ S_k\uparrow1
                                  \quad(k\to-\infty).
       \qquad}                                                       \tag{1}
$$
两式为强算子极限。第一式和单调性是 t16x 流稿 (1)，现在已是全空间。第二式不需要先判别 $G$ 额外保留的部分。将 $H_+$ 换成 $\mathbf1_{\mathsf R>\ell}$ 时同时将第一式右端的线投影换成同一门槛，第二式仍为一。这由 $e^{i\ell r}$ 共轭得到。

### 先处理第一支

对任一 $F$ 输入的像 $h$，
$$
                    \|H_- S_{-k} h\|\longrightarrow0
                                     \qquad(k\to+\infty).
$$
确实可先去掉 t16v 的上半面乘子 $U(r)$，因其把 $H_+$ 的像送入 $H_+$，剩余负频范数只会更大。按该稿 (2)，在每份静止角 $j$ 和普通角 $m$ 上保留
$$
    T_{m,j}(r)=
       \left(\frac{r-ia}{\operatorname{sgn}(r)\sqrt{r^2+a^2}}\right)^{|j+m|},
                   \qquad a=\sqrt{2M}.
$$
固定 $n=e_1$。取物理输入的 $(r,M)$ 在离零紧带，静止角有限，在 $r$ 光滑紧支，另有角变量 $\varphi$。把 $-i$ 和 $\sqrt{2|r|}$ 都预先吸进振幅。先乘 $S_{-k}$ 的标量相位，再取角系数，最后才乘 $T_{m,j}(r)$。在普通角 $m$ 与频率 $s\le0$ 上，$r$ 积分相位可取
$$
   k\big(r-\operatorname{sgn}(r)\sqrt{r^2+a^2}\cos\varphi\big)
                -sr +\arg T_{m,j}(r).
$$
$r$ 导数至少为
$$
        k\left(1-\frac{|r|}{\sqrt{r^2+a^2}}\right)
                +|s|+\frac{a\,|j+m|}{r^2+a^2}
                  \ \ge\ c(k+|s|+|j+m|).
$$
各阶正阶导数也有相应上盖。两个 $r$ 半轴分别分部，给任意 $N$ 的 $O((k+|s|+|j+m|)^{-N})$。先用质量重数二次向量与固定角和 $r$ 的光滑函数的有限张量和即可，实际质量测度可以奇异。估计可在 $s\le0$ 及所有 $m$ 上平方求和。由稠密性和酉性即证。此处 $T$ 的导数号是必要的。

### 消去只在第二支上的余项

记第二式的补投影极限为 $Y$。其像在 $H_-$ 中，且约化 $S_k$ 全群，因为平移极限参数不改极限。第一支论证使该像只在 $G$ 部分，即 $|C(r)|<|r|$。两部分由 $\mathcal O$ 中的联合谱给出，见共同偏移 (6)。故在 $r>0$ 时该处 $\alpha<0$，在 $r<0$ 时该处 $\alpha>0$。把任意 $Y$ 中的向量按 $\alpha$ 正负切开，得到两个仍在 $H_-$ 的向量，各在一条实半轴为零。由半平面 Hardy 唯一性均为零。也可直接对每个标量槽作 Cauchy 表示，实边在开区间为零时积分可跨此区间，故全纯延拓为零。这里 $\alpha=0$ 无残项。得 (1)。

## 原物理空间中的区分

回到共同偏移 (1) 的四份输入，令 $\mathbb S_k$ 表在四份上乘 $e^{ik(p_n/r-r)}$。对任何固定 $h\in\mathfrak H$ 和有限 $\ell$，
$$
 \boxed{\quad
  \lim_{k\to+\infty}\limsup_{t\to+\infty}
     \left\|\mathbf1_{L>t+\ell} W(t,1)\mathbb S_{-k} h
                          -W(t,1)\mathbb S_{-k}\Gamma h\right\|=0 .
       \quad}                                                        \tag{2}
$$
这里 $W(t,\beta)$ 用[单轴 (1)](axis.md)的次序。由共同偏移 (2)，固定 $k$ 时左侧两项相减的极限范数为
$\|(1-E_\ell-\Gamma)\mathbb S_{-k} h\|$。$\Gamma$ 与 $\mathbb S_k$ 对易，在 $\Gamma$ 上的调制恰为 $S_k$，故 (1) 给零。正向调制则由 t16x 传递稿 (7) 读出 $1-E^1_{\ell,n}$。再令 $\ell\to-\infty$，正向只保两条标准线，反向保全部 $\Gamma$。两者之差可以非零，至少在 $F$ 中对应相应的非标准部分。以上乘积均用四份输入，单独一个符号不直接给有限偏移的正交投影。

还有一份无需先后极限的高侧结论。若 $\beta_t\downarrow1$ 或一般 $\beta_t\to1$ 且 $t(\beta_t-1)\to+\infty$，则
$$
 \boxed{\qquad
     \|\mathbf1_{L\le t+\ell_t} W(t,\beta_t) h\|
              \longrightarrow0\qquad
          (h\in\Gamma\mathfrak H,\ \ell_t\to\ell\in\mathbb R).
       \qquad}                                                       \tag{3}
$$
令 $u=\log\beta$，$\tau=t\sqrt\beta$，与单轴 (3) 相同的推进把低投影换为
$$
       \mathbf1_{\{e^{u/2}U_{-u} L U_u\le\tau+\sqrt\beta\,\ell_t\}}
                          W(\tau,1)\mathbb U_{-u}h .
$$
$U_u$ 是物理推进，$\mathbb U_u$ 为四份直和。左边谱算子随 $u$ 在谱序下递增，由 t16x [单轴积分 (1) 的单调步骤](../../20261211-ising-kac-fold/mellin/ray.md#递减与固定切线)。撤去趋于一的输入推进，固定 $k>0$，对充分大 $t$ 以 $u'=2k/\tau\le u$ 代替 $u$ 得范数上盖。再换回去，所比较的波为 $W(\tau e^{-u'/2},e^{u'})\mathbb U_{u'}h$，门槛为 $\tau e^{-u'/2}+e^{-u'/2}\sqrt\beta\,\ell_t$。令 $t'=\tau e^{-u'/2}$，则 $t'(e^{u'}-1)\to2k$。逐点差商如传递 (7) 给与 $W(t',1)\mathbb S_{-k}h$ 的范数差趋零。共同偏移 (2) 允许门槛变动，最后送 $k\to\infty$ 用 (2) 即得。对 $1-\Gamma$ 尚未取得任意上述双极限的相反结论。

## 平移的完整表示

对光滑紧支 $r$ 的有限张量和 $h$，定义
$$
      (\mathcal D_n h)(s)=
       \frac1{\sqrt{2\pi}}\sqrt A\int_{\mathbb R}
                                    e^{-is(B-r A)}h(r)\,dr .
$$
则此式唯一延成满射 $\mathfrak L\to L^2(ds;\mathcal O)$，核为 $X_n\mathfrak L$，其正交补上等距。精确地
$$
 \boxed{\begin{aligned}
     \mathcal D_n^*\mathbf1_{a<s<b}\mathcal D_n
             &=S_a H_- S_a^*-S_b H_- S_b^*,\\
       \mathcal D_n^*\mathcal D_n&=1-X_n,\qquad
       \mathcal D_n\mathcal D_n^*=1,\\
       (\mathcal D_n S_k h)(s)&=(\mathcal D_n h)(s-k).
 \end{aligned}}                                                       \tag{4}
$$
特别 $H_-\mathfrak L$ 恰酉对应于 $s>0$ 的整份空间。$s<0$ 对应 $H_+\mathfrak L\ominus X_n\mathfrak L$。

证明。$H_-$ 在 $r$ 空间的核为
$\frac12\delta(r-r')-\frac{i}{2\pi}\operatorname{pv}(r-r')^{-1}$。对 $S_s H_- S_s^*$ 关于 $s$ 求导，分子中 $B$ 抵消，因
$(B-rA)-(B-r'A)=-(r-r')A$，所得核为
$$
      -\frac1{2\pi}\, S_s(r) A S_s(r')^* .
$$
可先在 $\operatorname{Dom} B$ 的光滑紧支测试上取强导数。为避免主值换序，可把原核用负半轴上乘 $e^{\epsilon p}$ 的 Fourier 积分 $[2\pi(\epsilon+i(r-r'))]^{-1}$ 代替。交换后分子为 $-i(r-r')$ 乘所列算子，商统一有界，可积 $s$ 后再撤 $\epsilon$。稠密性给 (4) 首行。由 (1)，$a\to-\infty,b\to+\infty$ 时右侧是 $(1-X_n)-0$。这给有界延拓及第二行第一式，平移交织直接由定义。

其像闭，且被每个区间投影约化，因为区间投影的压缩在等距部分仍为正交投影，等价于向正交补的剩余范数为零。因此像投影是逐 $s$ 的乘法，由平移交织必为常投影。这里也可对可数稠密基取矩阵元，由实平移不变的有界函数几乎处处为常数即可。原式对紧支测试在 $s=0$ 连续，取值张成含 $\sqrt A$ 的稠密像。确实 $D=(D_1,D_2)$ 为可交换的旋转向量，$|D|\le1$，若 $D_n=1$ 有非零核向量（指 $1-D_n$ 的核），转遍圆周将给不可数个相互正交的单位向量，违反可分性。故常投影只能为一。取 $a=0,b\to+\infty$ 给最后的 $s>0$ 论断。

(4) 的方向可在 $A=1,B=0$ 的标量表达上核验正负号，此时 $\mathcal D_n$ 为正号 Fourier。此项核验只检查前三个积分号，不能代替 (1) 对真实 $G$ 部分的结论。
