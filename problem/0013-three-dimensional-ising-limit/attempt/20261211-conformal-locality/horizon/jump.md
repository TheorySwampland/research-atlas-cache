# 磁系数增量的半阶谱尾

Lacia。采用[相邻自旋带 (1)–(7)](match.md)、[整数速度 (1)–(5)](integer.md)及所列候选输入。固定一条实际磁切线和整数 $j\ge1$。以下全在正质量奇内部空间上。$I:\mathcal K_{j-1}\to\mathcal K_j$ 是自然包含，$W$ 是前稿的速度等距，在 $T_{j-1}=0$ 处补零。记
$$
       w_r=z_{r,j}-I z_{r,j-1},\qquad
       F_j(r)=\|z_{r,j}\|^2,\qquad
       \|w_r\|^2=F_j(r)-F_{j-1}(r).
$$
后式因两份向量代表同一磁系数而由正交投影得到。低带真实投影为 $I I^*=\mathbf1_{|S|<j}$。$I^*w_r$ 在 $R_{j-1}\le r$ 上的投影为零，这不妨碍它在更大压缩长度处有质量。

## 谱尾公式

令 $\chi\in C_c^\infty((0,\infty))$，$R>\sup\operatorname{supp}\chi$。记
$$
       b_R=W^* z_{R,j}-z_{R,j-1},\qquad
        N=\frac{X_{j-1}}{\sqrt{T_{j-1}}}
                 \ \text{于 } T_{j-1}>0,
$$
$N$ 在其余部分取零，谱为绝对值小于 $j$ 的整数。取任一 $E\subset\{0,\ldots,j-1\}$。则
$$
 \boxed{\quad
    \lim_{L\to\infty} L\int_0^\infty|\chi(r)|^2
          \|\mathbf1_{\{M>L,\ |S|\in E\}} w_r\|^2\,dr
     =\frac1\pi\left\|\mathbf1_{|N|\in E}\,
                  T_{j-1}^{1/4}\chi(R_{j-1}) b_R\right\|^2 .
    \quad}                                                         \tag{1}
$$
同式也适用 $M\ge L$。右侧与充分大的 $R$ 无关，由 $W^*$ 交织长度及磁系数的相容性即得。若把质量投影的模平方换成对角读数 $\langle w_r,\eta(M/L)\mathbf1_{|S|\in E}w_r\rangle$，其中 $\eta$ 有界连续且在零邻域消失，则右端另乘
$\int_0^\infty\eta(s)\,ds/s^2$。对 $E=\{k\}$、$1\le k<j$，两个有号自旋 $k,-k$ 各给一半。

因此下列三项等价。

* 对全部 $r>0$ 有 $F_j(r)=F_{j-1}(r)$。
* 对每个 $\chi$，(1) 取全部较低行时左端为零。
* 对每个有界内紧长度段 $J_0\subset(0,\infty)$，
$$
            \int_{J_0}\| M^{1/2} I^* w_r\|^2\,dr<\infty .            \tag{2}
$$

特别只要有一处严格增加，某个固定内紧长度段和某个 $|S|<j$ 的行上必有严格正的半阶损失。这里的平均按**截断半径** $r$ 作，未断言每个固定半径都出现同一谱尾。

## 半径 Fourier 变换

写 $R_+=R_j,\ R_-=R_{j-1}$，$T_\pm,X_\pm$ 同例，$z_+=z_{R,j},\ z_-=z_{R,j-1}$。令 $u(r)=\chi(r)w_r$，在非正半轴补零。用 Fourier 核 $e^{-i\lambda r}$，分布微分给
$$
 \begin{aligned}
       i\lambda\widehat u(\lambda)&=v(\lambda)+e(\lambda),\\
       v(\lambda)&=e^{-i\lambda R_+} \chi(R_+)z_+
                           - I e^{-i\lambda R_-} \chi(R_-)z_-,\\
       e(\lambda)&=\int e^{-i\lambda r}\chi'(r)w_r\,dr .
 \end{aligned}                                                       \tag{3}
$$
确实在窗内 $w_r=\mathbf1_{R_+\le r}z_+-I\mathbf1_{R_-\le r}z_-$。对每个标量测试槽按谱测度分部即可。由整数稿 (3) 有
$$
 \begin{aligned}
       \|v(\lambda)\|&\le C,\qquad
                         \|M v(\lambda)\|\le C(1+|\lambda|),\\
       \|M e(\lambda)\|+\|M\widehat u(\lambda)\|&\le C .
 \end{aligned}                                                       \tag{4}
$$
第二行的两个积分，按两份长度演算都只须使用
$f_\lambda(s)=\int_s^\infty e^{-i\lambda r}\chi_0(r)\,dr$，其中 $\chi_0$ 是 $\chi'$ 或 $\chi$。导数上盖与 $\lambda$ 无关，且小长度处可为常数，故整数稿适用。窗为复数时分实虚两份，所需上盖仍成立。

先取有界连续 $\eta\ge0$，零附近消失，记
$P_L=\eta(M/L)^{1/2}\mathbf1_{|S|\in E}$。对 Plancherel 积分中的 $|\lambda|\le1$，由 $\|P_L x\|\le C_\eta\|Mx\|/L$ 和 (4)，乘 $L$ 后的贡献为 $O(L^{-1})$。在 $|\lambda|>1$，(3) 中 $e(\lambda)/\lambda$ 的贡献同样是 $O(L^{-1})$，因 $|\lambda|^{-2}$ 可积。其余部分换元 $\lambda=Lp$，为
$$
     \frac1{2\pi}\int_{|p|>1/L}
             \|P_L v(Lp)\|^2\,\frac{dp}{p^2}.                       \tag{5}
$$
由 (4) 它的被积密度至多 $C\min(1,p^{-2})$，故交叉误差亦可用 Cauchy 去掉。

## 每个非零频率的极限

在两带分别用相位 $e^{-i\lambda R_\pm}$。按整数稿的联合主项极限，相位共轭后的 $P_L$ 在 $p\ne0$ 固定、$\lambda=Lp$ 时强趋
$$
    A_\pm(p)=
      \eta(|p|\sqrt{T_\pm})^{1/2}
         \mathbf1_{\{|X_\pm|/\sqrt{T_\pm}\in E\}} .
$$
$T_\pm=0$ 处取零。这一函数在所涉有限条联合谱曲线上连续有界，因 $\eta$ 在零邻域为零。可先在紧谱上逼近，尾由强预解收敛的逐向量谱紧性去掉。若只选有号自旋，指标应为 $-\operatorname{sgn}(p)X_\pm/\sqrt{T_\pm}$，所以两端贡献相加后给所称的平分。

将 (5) 的向量整体乘 $e^{i\lambda R_+}$。首项强趋 $A_+(p)\chi(R_+)z_+$。第二项要再用前稿 (2) 的 $I_{-\lambda}$，但 $A_-(p)$ 的像已在 $T_->0$，故强趋 $W A_-(p)\chi(R_-)z_-$。首项亦在 $W$ 的像内，因为 $E$ 不含最高行，且 $T_+>0$。用 $W^*$ 得极限的模平方恰为
$$
                  \|A_-(p)\chi(R_-) b_R\|^2 .
$$
于是按支配收敛和谱积分，在 $T_-=t>0$ 处只须计算
$$
       \frac1{2\pi}\int_{\mathbb R}\eta(|p|\sqrt t)\,\frac{dp}{p^2}
                 =\frac{\sqrt t}{\pi}
                                  \int_0^\infty\frac{\eta(s)}{s^2}\,ds .
$$
这给连续版本，一般符号按线性。对半线指标从上下取有界连续逼近，分界点在最后的标量积分中无质量，得到 (1)。

## 为什么高频失配为零就不再增加

第一项即 $w_r=0$，蕴含 (2)。若有 (2)，则对任意 $\chi$，用 $L\mathbf1_{M>L}\le M$ 和支配收敛即得全部较低行的 (1) 为零。

反过来，此时对任意 $\chi$ 有 $T_-^{1/4}\chi(R_-)b_R=0$。由 $0\le d_-\le T_-\le I$，$d_-=T_--X_-^2/j^2$，故 $d_-^{1/2}\chi(R_-)b_R=0$。对任意实光滑内窗 $f$，由[相邻带能量 (4)](match.md)及 $d_+=W d_- W^*$，
$$
        B_j^{1/2}M \big(f(R_+)z_+- I f(R_-)z_-\big)=0,
                          \qquad B_j=1-S^2/j^2 .
$$
括号内向量只可能在 $|S|=j$ 两行，因 $M>0$。其磁系数为零，因磁源在自旋零行。按磁系数定义，这恰是
$$
             \int f(s)\,d(F_j(s)-F_{j-1}(s))=0 .
$$
这里 $R$ 可随窗增大。故差在正半轴上为常数。两份 $F$ 在 $s\downarrow0$ 都趋于零，由固定大半径的 Riesz 向量投影、$U_{s,j}\subset\{\Lambda\le s\}$ 和[零长度排除](../midpoint/exclude.md)即得。因此差恒为零，证完等价性。

**边界。** 有界质量带内光滑测量与 (2) 不同。未证明该半阶图在真实磁系数增量上有限，也没有从 (1) 中的逐阶极限得到 $j$ 的统一上盖。
