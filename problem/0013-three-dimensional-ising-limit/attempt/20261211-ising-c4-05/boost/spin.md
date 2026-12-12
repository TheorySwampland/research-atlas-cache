# 用真面单点角动量测单磁波的内部位置

**ising-05，Lacia，条件证明。** 在一条实际磁切线上用[大推进 (1)–(2)](limit.md)、[单点能量](../energy/potential.md)、t16w 的[磁质量与长度支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)和 02 的[逐切线位置概率 (1)](../../20261211-ising-c4-02-entropy/balance/ward.md)。另在读二阶矩时用 02 的[内部长度等式](../../20261211-ising-c4-02-entropy/review/orbit.md)。不用磁质量密度，亦不用先验尺度律。这里的角动量指平面固定标记点上的旋转，和实时间静止标架的自旋不同。

## 结论与单位

采用光坐标 $u=(s-x)/\sqrt2,\ v=(s+x)/\sqrt2$。单磁谱的时间能量为 $E=(n^2+k^2+m^2)^{1/2}$，横动量为 $k$，光动量 $b=(E+n)/\sqrt2$。沿 $x,y$ 平移磁点的相位为 $e^{inx-iky}$。记 $\rho$ 为磁质量测度，使 $K_X(r)=(2\pi/r)\int e^{-rm}d\rho(m)$，磁波内积采用
$$
       \frac{dn\,dk}{E}\,d\rho(m)=\frac{db\,dk}{b}\,d\rho(m).
$$
设 $J:L^2(\rho)\to\mathscr K$ 为此标量扇区到光向内部空间的等距嵌入，$\mu$ 为其上的内部位置概率，$G_g=\int g(Y+z)\mu(dz)$，$Y=i\partial_k$。记 $\mathcal H_0$ 为真面上原点的单点能量空间。存在一族等距映射 $W_r:L^2(\rho)\to\mathcal H_0$，$r>0$ 几乎处处，另有平面旋转在该空间的整数角动量投影 $\Pi_j$，使得下式成立。

对任一 $f\in L^2(\rho)$，任一 $\alpha\ge0$ 光滑紧支于 $(0,\infty)$ 且 $\int\alpha=1$，令
$$
    \nu_{R,f}
      =\int_0^\infty\alpha(s)
          \sum_{j\in\mathbb Z}\|\Pi_j W_{Rs} f\|^2
                             \,\delta_{j/(Rs)}\,ds .
$$
则有有限正测度的弱收敛
$$
       \boxed{\qquad
              \nu_{R,f}\ \Longrightarrow\
                         \langle J f,\mu(dz)J f\rangle
                   \quad (R\longrightarrow\infty).
             \qquad}                                               \tag{1}
$$
右端为对内部空间的单磁压缩。极化也给相应两窗式。特别在 $f$ 为偶 Schwartz 窗时，
$$
 \boxed{\quad
   \|\Lambda J f\|^2=
     \lim_{L\to\infty}\lim_{R\to\infty}
     \int\alpha(s)\sum_j
       \min\left(L^2,\frac{j^2}{R^2s^2}\right)\|\Pi_j W_{Rs} f\|^2\,ds .
 \quad}                                                            \tag{2}
$$
其中 $\Lambda^2=\int z^2\mu(dz)$。必须保留截断次序。$W_r$ 在下文由纯欧氏条件响应给出。

## 真面角分解

把真面每个位置的能量向量按平移送回 $\mathcal H_0$，如[有限余项 (2)](../evolution/defect.md)的表示。得到 $\nabla$，满足
$$
              \|\nabla\psi\|^2_{L^2(dx\,dy;\mathcal H_0)}
                        =\mathcal E(\psi).
$$
对任意有界位置权的极化等式亦成立，先在正高度预测核上用能量测度的均值，再取型闭包。平面平移搬动位置，旋转搬动位置和单点能量向量。旋转作用在 $\mathcal H_0$ 连续，可先在正高度读数上用小窗近似或固定高度留壳后的二次连续性，再取闭包。确切地说，固定小宽度的平方标定在旋转下连续，因正高度读数在场二次空间中连续且近窗的条件协方差连续，标定到单点的误差在固定支撑与上确界下统一。只用磁波时还可限制到由正高度所有磁点生成的可分闭子空间，旋转的强连续性由壳导数直接给出。

对位置作酉 Fourier 变换，相位取 $e^{inx-iky}$，系数为 $1/(2\pi)$。在上述磁谱中，有
$$
     \widehat{\nabla\psi}(n,k)
                   =W(n,k)\psi(n,k,\cdot),
           \qquad W(n,k)^*W(n,k)=1.                               \tag{3}
$$
因能量权 $E$ 消去壳测度分母，梯度给普通 $dn\,dk$ 下两个直积分之间的等距嵌入，且交织平移。可先对紧谱矩形和可数稠密的质量波用谱投影构造 $W$。磁波对能量图稠密的有限段由锐时光滑窗在各正高度的传递生成，固定动量处 $e^{-tE}$ 的全体性由 Laplace 唯一性。对这些波，(3) 可直接按
$$
        W(n,k)e^{-tE}
           =\frac1{2\pi}\int e^{-inx+iky}
                            v_0(X(x,y,t))\,dx\,dy                   \tag{4}
$$
取值，$v_0$ 为正高度磁点在单点空间的像。式 (4) 是把磁点从 $(x,y)$ 平移至标记原点的相对坐标计算。更具体地，源在 $(x,y)$，标记在 $(a,c)$ 时向量为 $v_0(X(x-a,y-c,t))$，对 $a,c$ 作变换即得。正高度上的空间积分绝对收敛，由[远处标定 (1)](../../20261211-ising-c4-03-even-channel/plane/energy.md)的六次平方尾，或[平方稿 (8)](../energy/square.md)。

以 $\mathcal R_\vartheta$ 表平面旋转使 $(n,0)$ 旋向 $(n\cos\vartheta,n\sin\vartheta)$ 时单点向量上的作用。用动量相位确定转向。由旋转协变或 (4)，可以取
$$
     W(n,k)=\mathcal R_{\arg(n+ik)} W_{\sqrt{n^2+k^2}},
             \qquad \mathcal R_\vartheta=\sum_j e^{ij\vartheta}\Pi_j .
                                                                    \tag{5}
$$
两约定反向时 $j$ 换号。关于纵轴的反射保持 $W_r f$，故角质量对 $j\mapsto-j$ 对称。式 (4) 的真面实现按原模型[平方标定](../energy/square.md)的极限给出，不在这里通过模生成元定义 $W$。

## 大推进的条带

取 $h\in C_c^\infty(0,\infty)$，$h_0\in C_c^\infty(\mathbb R)$ 且 $\int|h_0|^2dk=1$，以 $\psi(b,k,m)=h(b)h_0(k) f(m)$ 作磁波，先令 $f$ 有界并有紧质量支撑。置 $R=1/(\sqrt2\epsilon)$。记
$$
        F_R(n,k)=R^{-1/2} h(n/R)h_0(k) W(n,k) f .
$$
则
$$
       \left\|F_R-(\sqrt2\epsilon)^{1/2}
                         \widehat{\nabla\psi_\epsilon}\right\|_2=o(1).
                                                                    \tag{6}
$$
确实经推进后 $h$ 的自变量为 $(E+n)/(2R)$，在两个函数任一非零处 $n\asymp R$，和 $n/R$ 相差 $O(R^{-2})$。用逐点等距即得。故按大推进 (2)，$F_R$ 的逆 Fourier 变换的范数平方测度在纵坐标上集中于 $x=0$，在横坐标上紧。纵向集中意味着对每个常数 $l$，
$$
          \|F_R(n+l,k)-F_R(n,k)\|_2\longrightarrow0.               \tag{7}
$$
横向紧性给对 $k$ 的一致平移连续性，按 $R\to\infty$ 的上极限理解。

先证角频率紧性，不先假设对大 $n$ 的 $W_n$ 有导数。固定 $d>0$，对 $|t|\le d$ 把整个动量窗旋转 $t/R$，只改 $F_R$ 的自变量。所得函数与原函数之差的范数为 $o_d(1)$，含义是先取 $R\to\infty$ 的上极限再令 $d\downarrow0$。证明可在物理位置侧作。取一枚固定光滑轴对称截断支在半径 $2B$ 内、等于一于半径 $B$ 内。截断外的两份误差由位置紧性随 $B\to\infty$ 一致趋小。截断内的转角导数范数由 $C B\|(|n|+|k|)F_R\|_2\le C_B R$ 上盖，故该差在内区至多 $C_B d$。先取 $B$ 再取 $d$ 即可。

按 (5)，旋转自变量将 $W(n,k)$ 精确变为 $\mathcal R_{t/R} W(n,k)$。标量包络 $R^{-1/2}h(n/R)h_0(k)$ 的变化二次范数为 $O(d)$。因此对 $|t|\le d$ 作均匀平均并用 $1-\sin u/u$ 的正下盖，得
$$
   \lim_{L\to\infty}\limsup_{R\to\infty}
        \int |h(s)|^2\sum_{|j|>LR}\|\Pi_j W_{Rs} f\|^2ds=0 .       \tag{8}
$$
确实原积分权是 $dn\,dk\,R^{-1}|h(n/R)h_0(k)|^2$，在固定 $k$ 时改变量 $n\mapsto\sqrt{n^2+k^2}$，Jacobian 与一只差 $O(R^{-2})$，标量权误差二次或一次可积，角频率投影范数与角度无关。也可取 $h$ 在任一所需紧段上为一。

## 径向移动不能留下一份额外相位

有下式于 $L^2(dn\,dk;\mathcal H_0)$，
$$
       F_R(n,k)
       =R^{-1/2} h(n/R)h_0(k)\mathcal R_{k/n} W_n f+o(1).         \tag{9}
$$
先用 (7) 将 $F_R$ 对 $n$ 作固定光滑紧支概率核卷积，误差 $o(1)$，卷积后 $n$ 导数范数一致有界。故在原来支撑及其固定邻域内作 $n\mapsto n'=\sqrt{n^2-k^2}$ 代换只花 $o(1)$。确实 $|n'-n|=O(R^{-1})$，各中间变量的 Jacobian 有统一正界，原卷积误差同样可在代换后使用。支撑外补零，$h$ 的自变量换回 $n/R$ 只花 $O(R^{-2})$。由 (5) 现在径向参数恰好是 $n$，角度为 $\arcsin(k/n)=k/n+O(R^{-3})$。先在 $|j|\le LR$ 使用此误差，再按 (8) 去掉 $L$。即得 (9)。

## 只读横向的一次 Fourier 测试

在[大推进 (1)](limit.md) 的积分中取 $g(y)=e^{ity}$。物理位置的乘法把第二槽 $k$ 换成 $k-t$，因 $Y=i\partial_k$。用 (6)、(9) 及 (5)，右槽与左槽配对后得到
$$
   \int \overline{h_0(k)}h_0(k-t)dk
       \int |h(s)|^2 \sum_j e^{-it j/(Rs)}
                                  \|\Pi_j W_{Rs}f\|^2ds+o(1).
$$
光面一侧则得同一个横窗因子乘
$$
               \int |h(s)|^2 ds\,\langle Jf,\mu(e^{itz})Jf\rangle .
$$
对每个 $t$，横窗可选使其因子非零。角分布的对称性允许将负号改正。取 $|h|^2$ 的一次逼近得到一般 $\alpha$，按特征函数唯一性和紧性得 (1)。由等距对 $f$ 的二次逼近一致，故一般 $f$ 亦可用。式 (2) 则由单调收敛和内部二阶矩识别得到。

## 判据

在 t16w [单切线选择 (2)](../../20261211-conformal-locality/light/selection.md)的整条候选链下，只需对每枚实际切线和每枚偶 Schwartz 质量窗证明 (2) 的右边至少为 $\int|f'(m)|^2d\rho(m)$ 即给完整 C。若只处理 $f(m)=e^{-a m^2}$，$a>0$，并用[回归稿的中点判据](../../20261211-conformal-locality/escape/length/README.md)，则还可缩小测试族。目前只有弱极限识别，尚未证明这份角频率下界。
