# 闭图的慢速部分在两端只占相反的分量

Lacia，ising-max-02。沿用 6b0be474 [闭图 (1)–(6)](graph.md)、[两份向量 (1)–(5)](pair.md)的逆权和所有候选前提。另用 t16w [余弦的二次项 (5) 及其后的强预解证明][speed]、[对数长度表示 (1)][schur]（Git blob f76b86f2c981、ded05d3e2c29）。以下 $R$ 为两份空间上**共同图**的长度，与单槽的真实长度或静止零行长度均须区分。$\lambda>0$ 任意固定。

## 结论

在 $\mathcal H_\lambda=\overline{\bigcup_{r>0}\mathcal G_{\lambda,r}}$ 上取低谱族 $\mathbf1_{R\le r}$，像为 $\mathcal G_{\lambda,r}$。$\mathbb M=M\oplus M$ 限至该空间，几何伸缩仍记 $U_s=e^{isD}$，$P_1,P_2$ 为到两份坐标的映射。由[联合余弦传播](pair.md#共同图空间)和整数速度稿的余弦部分存在 $0\le T\le1$ 与 $R$、几何伸缩强对易，
$$
 \begin{aligned}
    T&=\tfrac12[R,[\mathbb M^2,R]],\\
    e^{-ikR}\mathbb M^2 e^{ikR}/k^2&\ \longrightarrow T
                     \quad\text{强预解}\quad(k\to\pm\infty).
 \end{aligned}                                                      \tag{1}
$$
首式用有界窗的二次型，伸缩不变由 $R,\mathbb M$ 次数相反。$R$ 无零点谱质量。则
$$
 \boxed{\begin{aligned}
      P_1 e^{ikR}\mathbf1_{T<1}&\longrightarrow0,\\
      P_2 e^{-ikR}\mathbf1_{T<1}&\longrightarrow0
                  \qquad(k\to+\infty)
                  \quad\text{均为强极限}.
 \end{aligned}}                                                     \tag{2}
$$
尤其对 $C=P_1^*P_1$（在 $\mathcal H_\lambda$ 上压缩），$0\le C\le1$ 且与 $\mathbb M,D$ 强对易，
$$
    e^{-ikR} C e^{ikR}\mathbf1_{T<1}\to0,\qquad
    e^{ikR} C e^{-ikR}\mathbf1_{T<1}\to\mathbf1_{T<1}
                                  \qquad(k\to+\infty).             \tag{3}
$$
例如若有 $C\ge c I$ 或 $1-C\ge c I$ 的共同正下界，则 $T=1$。没有以两槽在每个固定半径的单射性替代这个下界。

## 固定尺度轨道的单侧谱

对任意 $V=(v,\sqrt\lambda w)\in\mathcal G_{\lambda,1}$，有号函数
$$
        f_V(t)=
           \begin{cases}
              t^{-\delta}U_{\log t}v,&t>0,\\
              |t|^{-\delta}U_{\log|t|}w,&t<0
           \end{cases}
$$
满足
$$
      \operatorname{supp}\mathcal F_t(e^{itM} f_V)\subset[0,\infty).
                                                                    \tag{4}
$$
这正是[两份向量 (5)](pair.md#单侧频率)的证明，那里只用了共同图方程，未用 Riesz 性。$|t|^{-\delta}$ 在零端可积，在大端有界，所以 (4) 有共同的固定阶温和分布上盖乘 $\|V\|$，具体可用实轴 Schwartz 测试的一次积分加零端上确界。

固定 $0<\epsilon<1$。对任意 $\psi\in C_c^\infty(0,\infty)$，在普通内部二次范数中
$$
 \left\|\int_0^\infty e^{ikt}\psi(t)
        \mathbf1_{M\le(1-\epsilon)k} U_{\log t}v\,dt\right\|
                                  \le C_{\epsilon,\psi,n} k^{-n}\|V\| .
                                                                    \tag{5}
$$
负岸给 $e^{-ikt},w$ 的版本。证明时可先将 $e^{itM}$ 移回测试，在质量段上把 $\psi(t)t^\delta e^{i(k-M)t}$ 的 Fourier 变量在 $\epsilon k/2$ 以下用光滑窗截取。此部分的每个固定 Schwartz 半范数，以有界算子范数读取，均为 $O_{\epsilon,\psi,n}(k^{-n})$，因原 Fourier 核中心至少为 $\epsilon k$。其余部分的**正**频率与 (4) 配对为零，此处按线性分布积分，不含复共轭。可先对有界质量作有限阶梯逼近，在各格内用常数移频，后按有界质量演算的 Schwartz 半范数取极限。乘 $k$ 或作固定次数测试微分不改变任意幂结论。

## 由轨道生成全部径向调制

在 $\mathcal H_\lambda$ 的 $x=\log R$ 表示中，空间为 $L^2(dx;\mathcal F)$，$U_s$ 是 $x\mapsto x-s$ 的平移，见对数长度稿的协变谱表示，因 $U_s\mathcal G_{\lambda,r}=\mathcal G_{\lambda,e^s r}$。固定任意 $a\in\mathcal F$，取
$$
        V(x)=\mathbf1_{x\le0}e^{\delta x}a .
$$
它本属于单位图，且 $t^\delta U_{\log t}V(x)=\mathbf1_{e^x\le t}e^{\delta x}a$。故对任一正轴内紧窗 $g$，
$$
       e^{ikR}g(R)e^{\delta x}a
             =-\int_0^\infty (e^{ikt}g(t))'t^\delta U_{\log t}V\,dt
                                  \quad\text{在对数表示}.
$$
应用 (5) 于第一槽，再在第二槽用负号径向频率。由上述 $g(e^x)e^{\delta x} a$ 的稠密性及投影收缩，得到对整个 $\mathcal H_\lambda$
$$
         \mathbf1_{M\le(1-\epsilon)k}P_1 e^{ikR}\to0,\qquad
         \mathbf1_{M\le(1-\epsilon)k}P_2 e^{-ikR}\to0
                                      \quad\text{强}.
$$
第一槽的 $M$ 是原质量；坐标映射交织 $\mathbb M$ 及 $M$ 的谱窗，因 $\mathcal H_\lambda$ 约化对角质量。对 $T\le(1-2\epsilon)^2$ 的输入，另取连续截断在 $(1-2\epsilon)^2$ 以下为一，在 $(1-\epsilon)^2$ 以上为零，用 (1) 得这两个全波的高质量补集范数趋零，$0<\epsilon<1/2$。最后送 $\epsilon\downarrow0$ 得 (2)。(3) 用 $C$ 和 $1-C$ 均为正收缩。

## 与实际单槽的区别

$\mathcal G_{\lambda,r}$ 中保留的两枚波都在同一 $L_r^0$，然而分别截短它们未必还满足闭图条件。因此 $C$ 只已知与 $\mathbb M,D$ 对易，未用它与 $R$ 对易。若 $T$ 有慢速，(3) 要求这份守恒量有方向相反的两个极限。另一方面，仅从 $T=1$ 也未得首项向量两槽相同。

[speed]: ../../20261211-conformal-locality/horizon/integer.md#由余弦构造主项
[schur]: ../../20261211-conformal-locality/disk/schur.md#两条边界和一条内线
