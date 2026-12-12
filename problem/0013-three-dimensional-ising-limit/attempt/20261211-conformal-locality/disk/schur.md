# 有限自旋之间的伸缩乘子与磁增量

Lacia。采用[逆权 (1)–(3)](inverse.md)、[有限自旋闭包与匹配 (1)–(2)](../horizon/match.md)、12 [逐级降阶 (1)–(5)][ladder]及各自候选输入。全篇在逆权 $\tau$ 的奇正质量直积分，$0<\delta<1/4$。$B_j$ 专指逆权平均的磁系数平方，和一次铅笔中的两份角算子分开。$I_{jk}$ 表第 $k$ 层向第 $j$ 层的自然包含，$0\le k\le j$。

## 两条边界和一条内线

取 $R_j$ 的谱族为 $\mathbf1_{R_j\le r}=P_{r,j}$，其空间为 $|S|\le j$。以 $y=\log R_j$ 和几何伸缩平凡化，得 $L^2(dy;\mathcal N_j)$，伸缩 $U_t$ 的作用为 $v(y-t)$，Fourier 核为 $e^{-ipy}$。有角向量 $a_j\in\mathcal N_j$ 和上半平面解析收缩 $V_{jk}(z):\mathcal N_k\to\mathcal N_j$，满足
$$
 \boxed{\begin{gathered}
     z_{r,j}(y)=\mathbf1_{y\le\log r}e^{\delta y}a_j,\qquad
     \|a_j\|^2=2\delta B_j,\\
     \widehat{I_{jk}v}(p)=V_{jk}(p)\widehat v(p),\qquad
     V_{jk}(p)^*V_{jk}(p)=1\quad\text{几乎处处},\\
     V_{j\ell}(z)V_{\ell k}(z)=V_{jk}(z),\qquad
     V_{jk}(i\delta)^*a_j=a_k .
 \end{gathered}}                                                     \tag{1}
$$
这里 $V_{jj}=1$。另有一份全部层共用的 $\eta>0$，使
$$
  v_j(z)=V_{j0}(z)a_0
         \quad\text{全纯延至}\quad \Im z>-\delta-\eta,\qquad
  \boxed{\qquad v_j(-i\delta)=a_j .\qquad}                            \tag{2}
$$
延拓针对这一个输入，常数可依赖 $j$。没有在下半平面给 $V_{jk}$ 的全算子延拓。

先证 (1)。取[逆权稿](inverse.md)的几何单位换元，令
$$
        (U_t u)_X=e^{-dt}g_X(e^t)^{-1}
                T_{e^t,X}u_{\sigma_t X}.
$$
由逆权式这是酉，且 $U_t P_{r,j}U_t^*=P_{e^tr,j}$。强连续性在共同磁测试乘连续中心标签上由单位换元得到，再用稠密性。按协变谱的平移表示得上述对数坐标，和 [02 标量换元][scalar] 的同类分解一致，仅中心权不同。具体也可将谱测度与一份严格正的实轴概率密度卷积，得到等价的 Lebesgue 谱型，再以平移酉的乘法恒等式共同识别各纤维。$R_j$ 没有零原子，因为 $P_{r,j}\le\mathbf1_{\Lambda\le r}$。由逆权稿 (3) 前的换元，
$$
                U_t z_{r,j}=e^{-\delta t}z_{e^tr,j}.
$$
故由相容性，$e^{-\delta y}z_{r,j}(y)$ 在 $y<\log r$ 上为共同常向量。计算范数得首行。

$I_{jk}$ 是等距，交织平移，且将每条左半线的支撑仍送入同一左半线，因 $U_{r,k}\subset U_{r,j}$。故 Fourier 边值为等距乘子，上半平面是解析收缩。具体对左半线作 Fourier 后得到上半平面 Hardy 空间，在其点求值核上取乘法算子的伴随即可，亦见 [02 伸缩乘子 (1)][symbol]。复合律由边界唯一性。因为 $P_{1,k}z_{1,j}=z_{1,k}$，在 $z=i\delta$ 处对点求值核取伴随即给 (1) 末项。

## 由内区多项式越过反射高度

令 $\eta$ 小于 06 [短长度主项][short]的余幂。对任意 $T\ge 2$，在普通向量范数中有
$$
       \big\|P_{1,j} I_{j0}z_{T,0}-z_{1,j}\big\|\le C_j T^{-\eta}.
                                                                    \tag{3}
$$
确实在一条切线上，以 $w\in U_{1,j}$ 单位向量测试，按 [12 降阶 (4)][ladder]，
$\langle z_{T,0},\mathbf1_{S=0}\cos(TtM)w\rangle$ 在 $|t|<1/2$ 为次数至多 $2j-2$ 的偶多项式。以该稿证明中的固定光滑内窗测试时，与 $\mathfrak c_X(w)$ 相应矩的差至多 $C_{j,\phi}T^{-\eta}$。取有限组窗恢复常数项，代价可依赖 $j$，对 $X,w,T$ 一致。$j=0$ 直接相容。按纤维积分得 (3)。没有对随 $j$ 变化的多项式使用一致点值上盖。

写 $Q_0$ 为输出 $y\le0$ 的投影，$R>0$ 时
$$
             H(R)=Q_0 I_{j0}
                     (\mathbf1_{(0,R]}(y)e^{\delta y}a_0).
$$
由 (3)，$H(R)$ 指数趋于 $H_\infty=z_{1,j}-I_{j0}z_{1,0}$，误差至多 $C_je^{-\eta R}$。设 $\lambda=iz-\delta$，则
$$
 Q_0 I_{j0}(\mathbf1_{y>0}e^{izy}a_0)
     =H_\infty-\lambda\int_0^\infty e^{\lambda R}
                                  (H(R)-H_\infty)\,dR .             \tag{4}
$$
左边先取 $\Im z>0$，由 $L^2$ 积分或分部得式。右边向量值全纯于 $\Re\lambda<\eta$。加上来自 $y\le0$ 的输入时，只需在任一有界输出区间 $(-b,0)$ 加 $(-b,0)$ 的相应输入，因更左的输入不能向右移动。这部分整全纯。合起来在 $(-b,0)$ 上正是 $e^{izy}v_j(z)$，初始开带可用 [02 的右尾测试][symbol] 平移至 $-b$ 得到。在 $(-b,0)$ 上乘 $e^{-izy}$ 后取平均，就得到 (2) 的全纯列。在 $z=-i\delta$ 时 (4) 只剩 $H_\infty$，加回原左输入恰为 $z_{1,j}$。这证明 (2)。

## 一次增长的精确代价

置 $E_j=\operatorname{ran}P_{1,j}$，全体空间统一包含在原直积分中，$E_j\ominus E_k$ 为正交差。$w_{jk}=z_{1,j}-I_{jk}z_{1,k}$ 在其中。以下恒等式不要求统一的 $C_j$，
$$
 \boxed{\begin{aligned}
     B_j-B_k
       &=\|w_{jk}\|^2
         =\int_{\mathbb R}
                \frac{\|a_j-V_{jk}(p)a_k\|^2}{\delta^2+p^2}
                       \,\frac{dp}{2\pi}\\
       &=\int_{\mathbb R}
          \frac{\|(1-V_{jk}(p)V_{jk}(p)^*)a_j\|^2
                 +\|V_{jk}(p)^*a_j-a_k\|^2}{\delta^2+p^2}
                       \,\frac{dp}{2\pi}.
 \end{aligned}}                                                     \tag{5}
$$
第一行由 $\widehat z_{1,j}(p)=a_j/(\delta-ip)$ 得到。第二行按每个实频率的像空间作正交分解。第一项是 $w_{jk}$ 的真实 $k<|S|\le j$ 部分的模平方，第二项是低自旋投影在旧长度 $R_k>1$ 的尾量。

再定义向量值函数
$$
  W_{jk}(z)(p)=\frac{v_j(z)-V_{jk}(p)v_k(z)}{-i(p-z)}
                \quad(\Im z<0)
$$
作为 $\mathcal N_j$ 值的实频二次函数，分母的符号按
$\int_{-\infty}^0 e^{i(z-p)y}dy=1/(i(z-p))$。它是将左半线函数 $\mathbf1_{y\le0}e^{izy}v_j(z)$ 正交投到 $E_j\ominus E_k$ 的 Fourier 变换。这是因为
$$
                  V_{jk}(\bar z)^*v_j(z)=v_k(z)
$$
在下开带成立。实边由等距及 (1) 得到，边界唯一性给上述延拓，局部有界即可。于是 $W_{jk}(-i\delta)=\widehat w_{jk}$。其 Gram 核可写为
$$
 \boxed{\quad
 \langle W_{jk}(w),W_{jk}(z)\rangle
       =\frac{\langle v_j(w),v_j(z)\rangle-
                      \langle v_k(w),v_k(z)\rangle}
                   {i(z-\bar w)} .
       \quad}                                                       \tag{6}
$$
先取 $-\delta-\eta<\Im z,\Im w<0$，式 (6) 由左半线的两个积分和正交分解得到。实际上 $W_{jk}$ 全纯延至整个 $\Im z>-\delta-\eta$。在上半平面，同一商式是
$$
    Q_0 I_{jk}(\mathbf1_{y>0}e^{izy}v_k(z))
           = Q_0 I_{j0}u_z-I_{jk}Q_0 I_{k0}u_z,\qquad
                    u_z=\mathbf1_{y>0}e^{izy}a_0
                                                                    \tag{7}
$$
的 Fourier 变换。首式须从整个输出中减去右半线上的 $e^{izy}v_j(z)$，所以分子按上面顺序出现。第二式由支撑与包含的复合得到。右边两项按 (4) 延拓。在下开带，(4) 加回左输入的公式给
$$
      Q_0 I_{j0}u_z=\mathbf1_{y\le0}e^{izy}v_j(z)
                        -I_{j0}(\mathbf1_{y\le0}e^{izy}a_0)
$$
于整个左半线，因为此时左输入平方可积。第 $k$ 层同式相减即为左端正交差，故两种公式确为同一延拓。于是 (6) 在全带成立，分母为零处按可去点读取。

特别地令 $k=j-1$，在上半平面取 $z=w=it$，得到
$$
       \sum_{j=1}^\infty\|W_{j,j-1}(it)\|^2
                        \le \|a_0\|^2/(2t) \qquad(t>0).
$$
在 $z=-i\delta$，同一列的平方和有限恰是[逆权判据 (4)](inverse.md)。若全一，则此列在上半平面局部有界，于反射点却不能平方求和。单项共同的开带宽度还不足以交换求和和延拓。

[ladder]: ../../20261212-ising-12-scale-flow/cone/ladder.md
[finite]: ../../20261212-ising-12-scale-flow/finite.md
[scalar]: ../../20261211-ising-c4-02-entropy/scalar.md
[symbol]: ../../20261211-ising-c4-02-entropy/loss/symbol.md
[short]: ../../20261211-c4-06-exterior-response/disk/short.md
