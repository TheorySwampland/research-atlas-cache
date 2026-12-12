# 从应力的单侧测试到调和波

同[应力插入](insertion.md)、[自旋图正则性](regular.md)及[内部型 (1)](../commutator/internal.md)。使用共同的候选输入，特别是[全部正质量自旋的换轴式](../global/vector.md)。内部 Hilbert 空间记 $\mathcal K$，剖面乘子写 $G(f)=\int f(x)\mu(dx)$，此页 $G$ 有函数参数。记 $J=MS$，取[自旋稿](../commutator/spin.md)的物理方向。设
$$
 \mathcal B(f,g)=G(xf'g'-(fg)')+G(f')G(g)+G(g')G(f).
$$

## 结果

对实 $f,g\in C_c^\infty(\mathbb R)$，$f(0)=g(0)=0$，$p,r\ne0$，有
$$
 \begin{split}
   &\langle G(f)Z_p,JG(g)Z_r\rangle+
                  \langle G(g)Z_p,JG(f)Z_r\rangle\\
   &\quad=\langle Z_p,\mathcal B(f,g)Z_r\rangle
        +2i\sigma(p-r)\langle G(f)Z_p,G(g)Z_r\rangle .             \tag{1}
 \end{split}
$$
这里 $\sigma=\pm1$ 由 $J J_t=\sigma\,2i M J_w$ 确定。对应 $J J_w=-\sigma\,2 i M J_t$。本页后文只在 $p=r$ 使用，不依赖这个整体方向。左侧按 $|J|^{1/2}$ 型理解，右侧第一项在正长度上，因 $|\mathcal B(f,g)|\le C\min(1,\kappa)$ 而收敛。后者用每个原点值为零的有界光滑剖面扣去线性项及质心条件。

## 从单侧时空测试生成质量波

先取实或复 Schwartz 函数 $\rho(c)$，支于 $c\ge c_0>0$，满足 $\int c^m \rho(c)dc=0$ 对每个非负整数 $m$。则
$$
       h(u)=i\,\mathbf1_{u<0}\int\rho(c)e^{icu}\,dc
$$
在零处平坦，且为 Schwartz 函数。对 $a\ge0$，
$$
                    \int e^{iau}h(u)\,du=\int\frac{\rho(c)}{a+c}dc .
$$
先在 $u<0$ 乘 $e^{\epsilon u}$ 再去正则项即可。用 $v$ 的非零紧支光滑测试，支在 $v>0$，其 Fourier 波记为 $\eta(b)$；横向用任意 Schwartz 波 $\chi(k)$。允许在 $v$ 上再求任意整数次导数。

令
$$
 T_l=J_t\frac{M^2}{M^2+l},\qquad
 W_l=J_w\frac{M}{M^2+l},\qquad l>0.
$$
$T_l$ 在正长度段上的解释是 $(Z_{\sqrt l}+Z_{-\sqrt l})/2$，$W_l=(Z_{\sqrt l}-Z_{-\sqrt l})/(2\sqrt l)$。由 [08 的三类质量波 (5)](../../20261211-ising-c4-08-even-spectrum/parabola.md#三类独立的质量波) 用应力微分消去适配标架分母，$b^2 J_t M^2$ 和 $b^2 J_w M$ 都是固定有限个应力导数的真空波。具体由 $b^2 M^2 t=M^2T_{vv}+b^2\Theta/2$ 及 $T(n,b e+k n)=b^2 M w$。故在 $b,k$ 表示可使用
$$
             X(b,k)=b^n\eta(b)\chi(k)\int\rho(c)
                                          T_{k^2+2b c}\,dc           \tag{2}
$$
以及 $T$ 换为 $W$ 的版本，取任一充分大固定整数 $n$。额外一份 $b$ 来自 $1/(a+c)=2b/(M^2+k^2+2bc)$，固定常数可改变测试。因为 $\rho$ 有零积分，(2) 的 $T$ 项在整个 Hilbert 空间可直接以 $T_l-J_t1=-J_t[l/(M^2+l)]$ 的二次可积质量波解读。高质量端可继续用消矩取任意阶衰减。

## 去掉推进平均

对 (2) 的 $X$ 及任意实紧支光滑 $f$，有
$$
                       H_f X\in\operatorname{Dom}|J|^{1/2}.        \tag{3}
$$
确实在外变量 $Y$ 下写 $H_f/b=f(Y)I+\big(L_Y(f)-f(Y)I\big)$。第一项只涉及有限自旋和质量迅降。第二项按 $f$ 的 Fourier 反演，是 $-\nu(q)$ 乘外横移 $e^{iqY}$ 的叠加。按[正则性 (1)–(2)](regular.md)，对 $l=k^2+2bc$ 的 $T_l,W_l$，作用 $\nu(q)$ 后在质量和 $J$ 半阶图上有 $C(1+|q|+|k|+b+b^{-1}+c)^m$ 的上界，$c\ge c_0$。先按 $b,k$ 积平方，用 $n$ 预先充分大确保 $b\downarrow0$，再按 $c,q$ 的 Schwartz 界积分。外横移酉与 $J$ 对易，不增加图范数。这证明 (3)，且在固定 $b>0$ 时，横向 $Y$ 纤维的向量可以连续取值。后一条可在 $k$ 的积分用一次绝对收敛，固定 $Y$ 时直接对 $f(Y+x)-f(Y)$ 用同一反演。$b$ 在任意正紧带中也有连续性。对质量与自旋的带截断先检查这些等式，再由图界还原即可。

由[单个应力插入 (1)](insertion.md)，$X$ 的推进 Gaussian 平均允许作真实物理测试，固定任意宽度。因 $J$ 与推进强对易，$H_f e^{isB}=e^{-s}e^{isB}H_f$，故 (3) 给平均宽度趋零时在整个 $|J|^{1/2}$ 图中的收敛。同时 $X$ 在 $J,b^2,G_{\rm ext}=bY$ 图中也能去平均，沿用原始 Schwartz 波的群平滑性。可再各自乘 $e^{it b+i v G_{\rm ext}}$，该酉与 $H_f,J$ 强对易。因此[物理型 (1)](insertion.md)传到两枚任意的未平均 (2) 上。

## 读出任意正质量参数

在 (2) 的一端乘 $e^{itb+iv bY}$，按[内部稿的谱局部化](../commutator/internal.md#谱局部化) 用 Fourier 唯一性，得到逐 $b,Y$ 的内部双对易式。对所选固定测试，上述图连续性给每个 $b>0,Y$ 的等式。取 $Y=0$、固定 $b>0$ 且 $\eta(b)\ne0$。令两枚 $\chi$ 分别在 $k=0$ 作质量一的光滑近似单位，使用 (3) 中 $l$ 离零的图连续性及 $c$ 的多项式上盖，消去 $b^n\eta(b)$。换元 $l=2bc$ 以后，可用内部测试
$$
                   \int_0^\infty\rho(l)\,T_l\,dl,\qquad
                   \int_0^\infty\rho(l)\,W_l\,dl                  \tag{4}
$$
任意相配。$\rho$ 的消矩条件在常数缩放下不变。各次逼近无需有统一算子范数，只有内部图连续性在本段使用。

以下说明如何在双对易式中由 (4) 读出 $T_{l_0},W_{l_0}$。对 $l_0>0$ 先取其邻域内光滑概率峰 $\rho_0$。对任意 $R>2l_0+2$ 可加上支在 $[R,\infty)$ 的 Schwartz 函数 $\rho_R$，使总和的全部非负矩为零且 $\int|\rho_R|\le3$。构造时固定实光滑概率密度 $p$ 支在 $(1,2)$。先减去 $R^{-1}p(l/R)$ 消零阶。对 $k\ge1$，取 $p^{(k)}$ 的归一化倍数 $p_k$ 使其第 $k$ 矩为一，较低矩为零。若当次的第 $k$ 矩为 $b_k$，减去 $b_k R_k^{-k-1}p_k(l/R_k)$，$R_k$ 充分大且各段分离。可同时使此项一次范数及前 $k$ 个半范数（取 $\sup_l(1+|l|)^a |\partial^b f(l)|$，$a,b\le k$）至多 $2^{-k}$，因最差仍得 $R_k^{-1}$。于是级数在 Schwartz 空间收敛，固定矩最终为零，且有所需一次界。

* 对 $G(f) T_l,G(f)W_l$ 及 $g$ 的对应项，(2) [正则稿](regular.md#结论) 给 $\#$ 图范数在 $l\to\infty$ 时趋零。普通项有更好的 $\|G(f)Z_s\|\le C_f |s|^{-3/2}$，由 $|G(f)|\le C_f\kappa$ 及[接触式 (2)](../../20261211-ising-c4-02-entropy/contact.md)。
* 对右侧的 $\mathcal B(f,g)$ 配对，$\|\Lambda T_l\|=O(l^{-1/4})$、$\|\Lambda W_l\|=O(l^{-3/4})$，同样来自接触式。故可在此型上送走 $\rho_R$。
* 对含 $J$ 作用在未乘剖面测试上的项，先移一份 $G(f)$ 到它上面。由真实标签的转动，在 (4) 的积分下
$$
                J T_l=-2i\sigma l W_l,\qquad
                J W_l=-2i\sigma T_l .
$$
第一式已去掉 $\sigma 2 i J_w M$，因零阶消矩在积分中恰为零。第二式按组合后的质量波成立。右侧乘 $G(f)$ 后在无穷处的普通范数分别为 $O(l^{-1/4}),O(l^{-3/4})$。对含 $T_l$ 的组合，这些等式先在消矩后成立，再限正长度谱带；零长度上 $G(f)$ 本身为零。故此项也允许去掉尾部。

由 (4) 先令 $R\to\infty$，再令 $\rho_0$ 趋向点质量。以 $T_{r^2}+rW_{r^2}=Z_r$ 作组合，带一份 $G(f)$ 的 $J$ 作用恰成为 $-2i\sigma r G(f) Z_r$。两端代回[内部稿 (1)](../commutator/internal.md)即得 (1)。

特别地 $p=r$、$f=g$ 时，
$$
 \boxed{\displaystyle
  \langle G(f)Z_r,JG(f)Z_r\rangle
    =\tfrac12\langle Z_r,G(x f'^2-(f^2)')Z_r\rangle
          +\langle Z_r,G(f')G(f)Z_r\rangle .
 }                                                                  \tag{5}
$$
本式不直接涵盖 $f(x)=x^2$。注意 $x f'^2-(f^2)'$ 在 $f$ 恰为二次齐次的开段上为零。这会使一侧用 $x^2$、另一侧截断的检验有相消，仍需防止高自旋的不同符号互相抵消。
