# 有限自旋长度的质量图极限与归一化角速度

Lacia，ising-12。三维单位键最近邻临界零场无限自由态任一实际磁切线，取正质量磁翻号奇内部空间。使用本端[有限自旋交 (1a)](finite.md)、t16w [整数速度 (1)–(5)](../20261211-conformal-locality/horizon/integer.md)、[真实长度截断 (3)](../20261211-conformal-locality/horizon/confined.md#长度截断)、02 [内部二次型 (3)](../20261211-ising-c4-02-entropy/review/internal.md)、[长度无正原子](../20261211-ising-c4-02-entropy/front/slope.md#稠密性)及 t16w [无零长度](../20261211-conformal-locality/midpoint/exclude.md)各自的候选输入。写 $J=MS$，$M$ 为质量，$S$ 为有号静止自旋。

## 结论

令 $P_{r,j}$ 为 $E_{\Lambda\le r}\mathcal K\cap E_{|S|\le j}\mathcal K$ 的正交投影，$\Pi_j=\bigvee_r P_{r,j}$。在 $\Pi_j$ 的值域用 $E_{R_j\le r}=P_{r,j}$ 定义长度。用 t16w 的
$$
       X_j=i[J,R_j],\qquad T_j=\tfrac12[R_j,[M^2,R_j]],
             \qquad 0\le T_j\le 1,\quad X_j^2\le j^2 T_j .
$$
两份速度与 $R_j$ 两两强对易。所有在 $\Pi_j$ 值域定义的算子在正交补取零，尤其 $f(R_j)$ 在补上取零。则
$$
 \boxed{\begin{aligned}
      &T_j\longrightarrow I,\qquad X_j/j\longrightarrow0
                                                 &&\text{强},\\
      &f(R_j)v\longrightarrow f(\Lambda)v
              &&\text{于质量一阶图，}\quad v\in\operatorname{Dom} M .
 \end{aligned}}                                                       \tag{1}
$$
第二行适用于任意 $f\in C_c^\infty((0,\infty))$，还适用于实相位 $f(r)=e^{itr}$，$t$ 固定。若记 $N_j$ 为 $T_j>0$ 上的整数速度 $X_j/\sqrt{T_j}$，在其它处补零，则
$$
       \mathbf1_{|N_j|\ge\epsilon j}\longrightarrow0
                         \qquad(\epsilon>0)\quad\text{强}.          \tag{2}
$$
这两条也对普通范数紧的向量集一致。相位版本在有界参数段内一致，证明见下。这里没有给出 $N_j$ 的未缩放谱尾紧性。

## 质量速度取等

由有限自旋交，逐个 $r>0$ 有 $P_{r,j}\uparrow E_{\Lambda\le r}$ 强，特别 $\Pi_j\uparrow I$ 强。各 $\Pi_j$ 约化 $M,J$，见整数速度稿或用 $\cos(tM)$ 的传播和 $J$ 的局域微分。故对任意有界连续 $f$，$f(R_j)\to f(\Lambda)$ 强。

先取实 $f\in C_c^\infty((0,\infty))$。对 $v\in\operatorname{Dom} M^2$，用整数速度稿 (2) 的型式得
$$
     \|M f(R_j)v\|^2
          =\Re\langle M^2v,f(R_j)^2v\rangle
                    +\langle f'(R_j)v,T_j f'(R_j)v\rangle .         \tag{3}
$$
真实长度的同式将 $R_j$ 换为 $\Lambda$、$T_j$ 换为一。右边上极限至多为真实长度的右边。左边下极限至少为真实长度的左边，由闭型的下半连续性。这给 $M f(R_j)v\to M f(\Lambda)v$ 强，且
$$
             \|(I-T_j)^{1/2} f'(\Lambda)v\|\longrightarrow0 .
$$
$f'(\Lambda)v$ 的线性张成稠密，因为每个正紧区间可以取 $f'=1$，且没有零长度原子。于是 $T_j\to I$ 强。由整数速度稿 (5) 的根号界及 $f$ 的 Fourier 积分，$f(R_j)$ 在质量一阶图上一致有界。由图核逼近及实虚分开得第二行紧支版本。

对实数 $t$，有
$$
   \frac12\sum_\pm\|M e^{\pm it R_j}\Pi_jv\|^2
         =\|M\Pi_jv\|^2+t^2\langle v,T_jv\rangle .                 \tag{4}
$$
这是整数速度稿的相位式。真实长度的 (4) 右边为 $\|Mv\|^2+t^2\|v\|^2$。详细说，取光滑实相位角 $g_l(r)$，近零及无穷端为常数，$g_l(r)\to tr,\ g_l'(r)\to t$ 在各正点，$|g_l'|\le |t|$，可直接积分光滑截断后的常导数。对余弦和正弦用真实长度截断式。若相位函数在两端取不同常值，减去无穷端常数，再在含零点的小邻域保持原常值即可。对 $v\in\operatorname{Dom}M^2$，由同型式用于两次近似之差，支配收敛给质量图 Cauchy，故可去窗。再由 (4) 的一致上盖延至一阶图。两符号相加消掉的是一阶项，未预设此项为零。

由 $T_j\to I$，(4) 的右边趋真实值。两份左项分别下半连续，故各自范数收敛。亦允许 $t_j\to t$，因为有界连续函数演算在固定紧谱内允许这种变动，原向量的谱尾一致紧。由闭图和范数收敛得相位版的 (1)，并有参数紧段上一致性。

## 角速度

对 $v\in\operatorname{Dom}J\cap\operatorname{Dom}M$，取紧支 $f$，有
$$
       \frac{X_j}{j} f'(R_j)v
            = i\frac{S\Pi_j}{j} M f(R_j)v
                        -\frac{i}{j} f(R_j)Jv .                    \tag{5}
$$
$S\Pi_j/j$ 为收缩，强趋零。事实上 $\Pi_j$ 约化 $M,J$，$M>0$，故也约化 $S$，可先在有限静止自旋带验证。右侧首项中质量图的强收敛不可改为有界性。由 (1) 的质量图结论，右侧两项强趋零。再按 $f'(\Lambda)v$ 稠密及 $X_j/j$ 有共同上盖，得第一行。$T_j<1/2$ 的投影强趋零，余下 $|N_j|/j\le\sqrt2|X_j|/j$，证 (2)。

未缩放时，(5) 给出一份双槽极限。在两槽 $u,v\in\operatorname{Dom}J$ 上，
$$
     \lim_j\langle u,X_j f'(R_j)v\rangle
         =i\big(\langle Ju,f(\Lambda)v\rangle
                   -\langle u,f(\Lambda)Jv\rangle\big)             \tag{6}
$$
对实 $f$。此处只取有定义的两项；去掉 $f'$ 后不认为右边已有全域有界实现。

## 若真实二次角项非零

以下只用条件式。取实 $f$ 和 $v\in\operatorname{Dom}M^2\cap\operatorname{Dom}J$，设 $g=f(\Lambda)v\in\operatorname{Dom}J$。令
$$
       b=\langle g,Jg\rangle-\Re\langle Jv,f(\Lambda)^2 v\rangle ,
                           \qquad g_j=f(R_j)v .
$$
因整数速度强交，$\langle g_j,Jg_j\rangle=\Re\langle Jv,f(R_j)^2v\rangle$。若 $b\ne0$，则
$$
      \liminf_j j\|g_j-\Pi_jg\|\,\|M(g_j-\Pi_jg)\|\ \ge\ |b|.       \tag{7}
$$
确实展开左槽与右槽，$\langle\Pi_jg,J\Pi_jg\rangle\to\langle g,Jg\rangle$，交叉项由 $\|J\Pi_jg\|\le\|Jg\|$ 与普通范数收敛趋零。因此差向量自身的 $J$ 二次型趋 $-b$。在此带用 $|J|\le j M$ 即得。该判别不预设存在满足这些图条件且 $b\ne0$ 的向量。

**范围。** $j$ 增大时原向量固定。对[逐级降阶 (7)](cone/ladder.md)的变动峰值波没有得到同一结论。上述结果也没有把 $\Lambda$ 的二次角项与有限自旋截断的零二次项相等同。
