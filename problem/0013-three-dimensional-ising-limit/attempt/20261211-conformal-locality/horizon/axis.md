# 全半径谱尾与任意输入的上盖

Lacia。固定同一实际磁切线，用[两层匹配 (1)–(7)](match.md)、[磁系数半阶谱尾 (1)](jump.md)和 12 [全输入跳阶式 (1)–(3)][all]的候选前提。以下取 $j\ge1$，记高、低两带下标为 $+,-$，自然包含为 $I$，速度等距为 $W$。在 $\mathcal K_j$ 上记
$$
 \begin{aligned}
      A_r&=\mathbf1_{R_+\le r}-I\mathbf1_{R_-\le r}I^*,
            \qquad B=1-S^2/j^2,\quad D=M\sqrt B ,\\
      C&=\sqrt{d_+}-W\sqrt{d_-} I^*,\qquad
            d_\pm=T_\pm-X_\pm^2/j^2 .
 \end{aligned}
$$
也可在全空间用输入的高带投影。本页 $D$ 是降阶能量的平方根。$A_r$ 是正交投影，$A_r\to1-I I^*$ 强收敛于 $r\to\infty$。

## 全轴估计

对任一普通向量 $v$、$0\le q<1$、$L>0$，有
$$
 \boxed{\quad
    L\int_0^\infty\|\mathbf1_{\{M>L,\ |S|\le qj\}} A_r v\|^2\,dr
              \le \frac{4}{\pi\sqrt{1-q^2}}\,\|Cv\|\,\|v\|.
       \quad}                                                       \tag{1}
$$
换 $M\ge L$ 同样。上界不使用 $v$ 的质量图、长度支撑或低质量系数。特别按 12 全输入跳阶式 (3)，对任一固定普通输入和 $q<1$，左端对所有 $L>0$ 一致地随 $j\to\infty$ 趋零。

在固定 $j$ 下，取 $E\subset\{0,\ldots,j-1\}$，有
$$
 \boxed{\quad
     \lim_{L\to\infty}L\int_0^\infty
          \|\mathbf1_{\{M>L,\ |S|\in E\}} A_r v\|^2\,dr
        =\frac1\pi\big\|\mathbf1_{\{|N_-|\in E\}}T_-^{1/4}
                                          (W^*v-I^*v)\big\|^2 ,
     \quad}                                                         \tag{2}
$$
其中 $N_-=X_-/\sqrt{T_-}$ 在 $T_->0$ 上取整数，其余处补零。更换为 $\eta(M/L)$ 对角读数，也有[半阶谱尾稿](jump.md)相同的标量积分因子与有号自旋平分。未要求积分中的 $A_r v$ 本身在全半轴平方可积。

## 分离半径后的算子正交

对有界紧支 Borel 窗 $\phi$ 记 $U_\phi=\int_0^\infty\phi(r)A_r\,dr$。先取连续窗。实窗的 12 全输入跳阶式 (2) 可加强为
$$
  \boxed{\quad
     \langle D U_\phi v,D U_\psi w\rangle
               =\langle \phi(R_+)Cv,\psi(R_+)Cw\rangle
        \quad}                                                      \tag{3}
$$
对任意两份复窗和普通向量成立。关键是分离半径时整个混合算子为零，不只在同一输入上取实部。

确实用 $D_h=2B(1-\cos(hM))/h^2$。若 $s>r+h$，则 $D_h A_r v$ 属于 $U_{r+h,j-1}$，因为它从高带降到低带且保留所述支撑。因此 $A_s D_h A_r=0$。相反次序取伴随。对两份相隔正距离的实连续窗积分，令 $h\downarrow0$，由 12 稿得到两份 $U_\phi v$ 都在 $D$ 图内，且按谱积分 $D_h$ 的对角型趋于 $\|D\,\cdot\,\|^2$。由极化得完整交叉项为零。

对固定实窗，(3) 的同窗式由 12 稿对输入极化成立。为得到任意两窗，可在共同紧段作细分，分点都避开 $Cv,Cw$ 的 $R_+$ 谱测度原子。由同窗式和 $D$ 闭性可按有界逼近取区间指标，在不同区间之间先留一丝正距再撤去。于是简单窗给 (3)，连续窗一致逼近即可。对可测窗若需避免端点的读法，只用 Lebesgue 几乎处处版本即可。实际输入的 $R_\pm$ 未必在此另有无原子证明，但 $Cv$ 的 $R_+$ 谱测度对 Lebesgue 测度绝对连续。确实若一枚紧零集有其正质量，取趋于该集合指标的有界连续紧窗，$U_\phi v\to0$，而 $D U_\phi v$ 按同窗式有非零的 Cauchy 极限，违反闭性。正则性给结论。故 (3) 也允许有界紧支 Borel 窗。

## 两个相位之差

令 $\lambda\ne0$。取实光滑紧窗 $\gamma$，非负轴上零邻域恒一，置
$$
       f_m(r)=e^{-i\lambda r}\gamma(r/m),\qquad
                  \phi_m=-f_m' .
$$
由谱积分有 $U_{\phi_m}=f_m(R_+)-I f_m(R_-)I^*$。在普通向量上强收敛，右边的两份导数乘子也强收敛。由 (3) 和闭性得
$$
 \boxed{\quad
     H(\lambda)=e^{-i\lambda R_+}-I e^{-i\lambda R_-}I^*,\qquad
           \|D H(\lambda)v\|=|\lambda|\,\|Cv\| .
      \quad}                                                        \tag{4}
$$
第一项在低带外不能直接略去。对 $P=\mathbf1_{\{M>L,\ |S|\le qj\}}$，
$$
      \|P H(\lambda)v\|
            \le\min\left(2\|v\|,
                     \frac{|\lambda|}{L\sqrt{1-q^2}}\,\|Cv\|\right).
                                                                    \tag{5}
$$

令 $P A_r v$ 在 $r<0$ 为零，取 Fourier 核 $e^{-i\lambda r}$。分布导数的 Fourier 变换恰为 $P H(\lambda)v$，因两份谱族的导数就是对应谱测度。$P H(\lambda)v/(i\lambda)$ 由 (5) 在整轴平方可积。其逆变换和 $P A_r v$ 之差只能是常向量，因两者导数相同。负半轴上后者为零，前者平方可积，故常向量必为零。因此
$$
       \int_0^\infty\|P A_r v\|^2\,dr
             =\frac1{2\pi}\int_\mathbb R
                         \|P H(\lambda)v\|^2\,\frac{d\lambda}{\lambda^2}.
                                                                    \tag{6}
$$
代入 (5)，用 $\int_0^\infty\min(a^2/x^2,b^2)dx=2ab$ 得 (1)。

对 (2)，先把 $P$ 换为 $\eta(M/L)^{1/2}\mathbf1_{|S|\in E}$，$\eta$ 有界连续非负且在零邻域为零。令 $\lambda=Lp$，应用[半阶谱尾稿 (5) 后](jump.md#每个非零频率的极限)的双相位计算，只须把该处的 $\chi(R_+)z_+,\chi(R_-)z_-$ 换成 $v,I^*v$。其可积上盖直接由 (5) 给出。最后以连续窗夹近半线投影，即得 (2)。

## 零代价的判别

对任一固定 $v$，以下等价。

* (2) 在全部低行的右端为零。
* $Cv=0$。
* 对每个 $r\ge0$，$I^* A_r v=0$。
* 对每个 $r\ge0$，$A_r v$ 仅在最高两行。

确实由 $W$ 交织 $d_\pm$ 且 $d_-\ge (1-(j-1)^2/j^2)T_-$ 知前两项等价。由 (1) 对 $q=(j-1)/j$ 与可数趋零的 $L>0$，$Cv=0$ 强迫 $I^* A_r v=0$ 对几乎所有 $r$。右连续性和正质量给全部 $r$。反向直接用 (2)。若 $v$ 自身在低带，第三项蕴含 $A_r v=0$，因 $A_r$ 为投影且 $\langle v,A_r v\rangle=0$。

**边界。** (1) 在 $q\uparrow1$ 损失半次幂。即使只用固定低行，(2) 的强消失版也只对固定普通输入，不能直接对随 $j$ 增长的高带 Riesz 向量代换。

[all]: ../../20261212-ising-12-scale-flow/jump.md
