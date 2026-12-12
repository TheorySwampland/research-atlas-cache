# 同一虚移下的正高度磁检验

使用 10 [特征线 (2)–(4)、(7)–(8)][flow]、本端[水平指数矩 (1)](tube.md)和[单边判据](bound.md)的候选前提。下面的相对误差估计不要求首谱小于 $3/2$，也不要求虚移范数另有上盖。用修正后的 $\mathcal D_Y$。

## 相对误差

固定任意实际切线 $Y$。写 $a=\lambda_Y/2$，$\theta=1-s\in(0,1)$，
$$
       q=\sqrt{(\theta^2-1)/2-\log\theta},\qquad
       Z_s=e^{\theta P}v,\qquad u_q=e^{-qA}\xi(0).
$$
选取特征线恰好经过零端鞍点的正高度 $q$，定义
$$
     \Phi_Y(s)=[(1+q)^2-\theta^2]^a \langle u_q,Z_s\rangle .
$$
对 $s>0$ 充分小，有显式正函数 $c_Y(s)=1+O(s)$，使
$$
 \boxed{\qquad
     |\Phi_Y(s)-c_Y(s)b(Y)|
         \le C s^{1-\beta}s^a\|Z_s\|
         \le C' s^{1-\beta+\alpha/2}\sqrt{\mathcal D_Y(s)} .
        \qquad}                                                     \tag{1}
$$
所有常数一致。故即使 $b(Y)=0$，也有同一检测尺度上的 $\Phi_Y(s)^2/\mathcal D_Y(s)=O(s^{2-2\beta+\alpha})$。固定点上 $\Phi_Y(s)=2^a$ 精确成立，由 $v=2^a u_1$ 及虚平移的幂二点公式。这里两个波均在二次空间里，且首态使用的水平虚移与检测范数完全相同。

关键是不能以 $\|Z_s\|$ 直接上盖更靠近管边的范数。由虚移本征式实部，
$$
   \frac{d}{d\theta}\log\|e^{\theta P}v\|
      =\langle P\rangle_\theta\le\langle A\rangle_\theta
                           \le\lambda_Y/(1-\theta^2).
$$
期望使用单位向量。故对 $0<h\le s$，
$$
        h^a\|Z_h\|
             \le\left(\frac{2-h}{2-s}\right)^a s^a\|Z_s\|.         \tag{2}
$$
这给临界特征线的整段相对上盖。

确实令 $\theta(t)$ 为上面 $q$ 坐标的反函数，$s(t)=1-\theta(t)$，则 $s(t)\asymp t$。令
$$
   B(t)=\frac{a}{t}\left(1-\frac{2t}{1-\theta(t)^2}\right),\qquad
   Y_0(t)=(2t)^a\langle u_t,Z_{s(t)}\rangle .
$$
$B$ 有界。按 10 稿 (4)，$Y_0(0)=2^{-a}b(Y)$，
$$
   Y_0'(t)-B(t)Y_0(t)=
               \frac{(2t)^a}{1-\theta(t)^2}
                              \langle Q u_t,Z_{s(t)}\rangle .
$$
这里 $Q=D^*|y|^2D$。由真点强上盖 $\|Qu_t\|\le C t^{1-\beta}$ 以及 (2)，对 $0<t\le q$ 右端至多 $C t^{-\beta}s^a\|Z_s\|$。从零积到 $q$ 即得 (1)，其中
$$
          c_Y(s)=
              \left[\frac{(1+q)^2-\theta^2}{4q}\right]^a
                       \exp\left(\int_0^q B(t)dt\right).
$$
最后用 $\mathcal D_Y(s)\asymp s^{2a}K_Y(\sqrt s)\|Z_s\|^2$ 及磁滑动下幂。特别有无需非零前提的式子
$$
     \left|\frac{|\Phi_Y(s)|}{\sqrt{\mathcal D_Y(s)}}-
                     \frac{c_Y(s)|b(Y)|}{\sqrt{\mathcal D_Y(s)}}\right|
                         \le C s^{1-\beta+\alpha/2}.                \tag{3}
$$

## 平均判据可以同点测

在[严格代价的平均判据 (3)](detect.md)中，可以对任意固定 $p>0$ 改用
$$
   M_n=\sup_Y
       \left(\frac{\mathcal D_Y(s_n)+s_n^{2\lambda_Y}}
                   {|\Phi_Y(s_n)|^2+s_n^{2\lambda_Y}}\right)^p .
                                                                    \tag{4}
$$
[回归测度的有号平均 (1)–(5)](return.md)中也可用同一比值替换 $R_n$。两处证明中使用磁读数的步骤只有三处。

* 在 $b(Y)=0$ 上，(1) 以及 $\mathcal D_Y(s)\ge c s^{\lambda_Y-\alpha}$ 迫使 (4) 中比值至少以共同正的指数增长。
* $|\Phi_Y(s)|$ 一致有界且一致趋于 $b(Y)$。由 (1) 和[水平上盖 (3)](tube.md)，其绝对误差是 $O(s^{5/4-\beta})$，也可直接用 10 的 (8)。因此历史控制和好项上的极限不变。
* 固定点在每个检测尺度仍给一。这里使用[有限尺度勘误](bound.md#一项待证上盖)。

这一步并未证明平均上盖。它将此前两档水平虚移的比较换成了在一个 $\theta$ 上，虚移范数与正高度真磁点配对的比较。尤其不必先把任意水平频率推到 $s^{-\lambda_Y}$。

[flow]: ../../20261211-ising-c4-10-replica-coupling/orbit/flow.md
