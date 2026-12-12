# 单条切线时间轴实图的外函数

ising-03，Lacia。版本 1，2026-12-12 UTC。只取一枚实际切线 $X$，磁场二点 $G(r)$ 在单位距离为一。采用 t16w [磁质量 (1)](../../20261211-conformal-locality/light/scalar.md)、[严格滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md) 和 02 [时间轴实图](../../20261211-ising-c4-02-entropy/axis.md)的实时间网及其上游候选。所读磁质量、时间轴稿的 Git blob 是 `5064b9292`, `9d6f5617c`。下面只用磁场自身的网。允许 $\rho_X$ 有奇异部分，不预设 $X$ 的二点有纯幂或属于任何磁权概率的支撑。

## 结论

记 $\psi_r=\phi_X(ir e_0)\Omega$，$\|\psi_r\|^2=G(2r)$。令 $M$ 为全部紧含开未来锥的磁窗生成的代数，$R$ 是 02 轴稿的真空图投影第一对角块。即在 $\mathcal H\oplus\overline{\mathcal H}$ 中投到

$$
 \mathcal G=\overline{\{(A\Omega,\overline{A^*\Omega}): A\in M\}} .
$$

写

$$
 \begin{gathered}
  S(E)=2\pi\rho_X([0,E]),\qquad G(r)=\int_0^\infty e^{-rE}S(E)\,dE,\\
  P_\theta(t)=\frac{\sin\theta}{2\pi}
       \left(\frac1{\cosh t-\cos\theta}
                         +\frac1{\cosh t+\cos\theta}\right)
                   \qquad(0<\theta<\pi).
 \end{gathered}
$$

$P_\theta$ 是偶概率密度。对 $0<\theta<\pi/2$ 有

$$
 \boxed{\begin{aligned}
 M_X(\theta,r)
   &:=\left\langle\psi_r,
                  \left(\frac{1-R}{R}\right)^{\theta/\pi}\psi_r
                                                \right\rangle\\
   &\le N_X(\theta,r)\\
   &:=\int_0^\infty e^{-2r E\cos\theta}
           \exp\left(\int_{\mathbb R}P_\theta(t)
                          \log S(e^t E)\,dt\right)dE<\infty .
 \end{aligned}}                                                     \tag{1}
$$

左边是谱积分，$R=1$ 时取零，$R=0$ 时取正无穷。若等号，则 $R\psi_r=R_0\psi_r$，其中 $R_0$ 是下文时间轴比较图的第一块。不要求真空预先分离。后续[整锥判据](cone.md)将 (1) 封闭成仅用二点的上界。

## 质量累计量

第二个 $G$ 公式由磁质量公式换序。记 $\delta_-=\alpha-1/2,\ \delta_+=\beta-1/2$，则 $0<\delta_-\le\delta_+<1/4$，并且

$$
   S(E)\asymp E^{-1}G(E^{-1}),\qquad
   c h^{2\delta_-}\le S(hE)/S(E)\le C h^{2\delta_+}\quad(h\ge1).
                                                                    \tag{2}
$$

确实 $E^{-1}G(E^{-1})$ 是 $2\pi\rho_X$ 在 $E$ 单位的指数积分，先给 $S(E)$ 的上盖。在质量 $>aE$ 的尾至多为 $e^{-a/2}(2E)^{-1}G((2E)^{-1})$。滑动幂允许固定大 $a$ 使该尾不到原积分的一半，故 $S(aE)$ 有相同量级下盖。将 $E$ 换为 $E/a$ 再用滑动幂，得 (2)。

## 上半平面函数

取实偶边值 $b(t)=\tfrac12\log S(|t|)$。对 $\Im z>0$ 置

$$
 O(z)=\exp\left\{
      \frac1{\pi i}\int_{\mathbb R}
           \left(\frac1{t-z}-\frac{t}{1+t^2}\right)b(t)\,dt\right\}.
$$

由 (2) 至多有对数增长，故积分局部一致绝对收敛。$O$ 无零点且 $O(-\bar z)=\overline{O(z)}$。实部的 Poisson 积分在正负实轴分别换元 $|t|=E e^u$ 给

$$
         \log |O(E e^{i\theta})|^2
            =\int_{\mathbb R}P_\theta(u)\log S(Ee^u)\,du .           \tag{3}
$$

取常数边值即知 $P_\theta$ 归一。$|u|>1$ 的核有一致指数尾，故 (2) 给全开上半平面的 $|O(z)|^2\asymp S(|z|)$。

几乎处处有非切向边值且 $|O(E)|^2=S(E)$。这里可直接验证。$b$ 在避开零点的任一紧段有界变差，因而几乎处处 $E$ 有

$$
       \int_{|v|<\epsilon}
                  |b(E+v)-b(E)|\,\frac{dv}{|v|}<\infty
$$

对某 $\epsilon>0$ 成立，先用局部平移的一次范数差至多是总变差乘平移量，再用 Fubini。近点减常数后非切向极限可支配收敛，常数项直接积分，远处由对数界支配，实部则取连续点的边值。

## 比较图的包含

以 $\mathcal L$ 记所有 $\psi_r$ 的闭复张成。按 Gram 核及 Laplace 唯一性，

$$
    \mathcal L\simeq L^2(\mathbb R_+,S(E)dE),\qquad
                        \psi_r\longleftrightarrow e^{-rE}.
$$

由 $U:f\mapsto O f$ 将它酉地写成 $L^2(\mathbb R_+,dE)$。对 $f\in C_c^\infty(0,\infty)$ 记 $\widehat f(z)=\int f(t)e^{itz}dt$。同 02 轴稿，时间轴测试 $\widehat f$ 在 $\mathcal L$ 中，且 $(\widehat f,\overline{\widehat{\bar f}})$ 落入 $\mathcal G$。空间近似及点波边界仍适用，因为 (2) 给能谱多项式增长。将两槽作 $U,\bar U$ 变换，图中因而包含 $O(E)\widehat f(E)$ 及 $O(E)\widehat{\bar f}(E)$ 对应的向量对。

现在证明图中也包含每个未乘 $O$ 的标准测试对。给定 $f\in C_c^\infty(0,\infty)$，令

$$
               B(z)=\widehat f(z)/O(z).
$$

它在上半平面全纯，按 (2)–(3) 在小端至多 $C |z|^{-\delta_+}$，在大端以任意幂衰减。对 $\epsilon>0$，$B(E+i\epsilon)$ 是实轴上的 Schwartz 函数，由稍大开带的 Cauchy 估计即知导数界。逆 Fourier 变换支在 $[0,\infty)$，对负时间把实线积分向上推即可。故该逆变换可按 Schwartz 拓扑用 $C_c^\infty(0,\infty)$ 逼近，因零点处所有导数为零。乘 $O$ 后在整条实轴的二次范数仍然收敛。最后

$$
           O(E) B(E+i\epsilon)\ \longrightarrow\ \widehat f(E)
                                 \qquad\text{于 }L^2(\mathbb R,dE).
$$

由边值及上述上盖支配，零点只需 $\delta_+<1/2$。由于 $O(-E)=\overline{O(E)}$，全轴逼近同时给图的伴随槽逼近。这一步的目标是图包含，单在正轴作 Hilbert 范数逼近不足以代替。

在未加权正半轴上取

$$
   (e^{isD_0}v)(E)=e^{s/2}v(e^s E),\qquad J_0v=i\bar v.
$$

上述标准测试对是 $\xi\mapsto\overline{J_0e^{-\pi D_0}\xi}$ 的图核，证法同 02 轴稿 (2)，此处参考维数为 $1/2$。具体由伸缩参数移到 $i\pi$ 得作用式。测试族在底空间稠密且伸缩不变，沿实伸缩用 Gaussian 卷积使任意底空间逼近成为图逼近，再用有限和逼近卷积即可。因此把这张图用 $U$ 搬回，得到 $\mathcal G_0\subset\mathcal G$，进而

$$
       R\ge R_0,\qquad
       R_0|_{\mathcal L}=U^{-1}(1+e^{-2\pi D_0})^{-1}U ,
                     \quad R_0|_{\mathcal L^\perp}=0 .
$$

## 分数次幂

对 $0<\theta<\pi/2$，

$$
       e^{-\theta D_0}U\psi_r
          = e^{i\theta/2} O(e^{i\theta} E)e^{-r e^{i\theta}E}.
$$

右边来自伸缩的复参数延拓。由 (2)–(3) 和非切向边值，在每个 $0\le\Im s\le\theta$ 的带中对有界 $\Re s$ 是二次范数连续、内带全纯的函数。以 $D_0$ 紧谱带测试，在实边界用唯一性，再穷尽谱带即可得上式。其范数平方是 $N_X$。

对 $\lambda>0$ 令 $f_\lambda(u)=u/(1+(\lambda-1)u)$。$0\le R_0\le R\le1$ 给 $f_\lambda(R_0)\le f_\lambda(R)$，可直接由预解的序验证。对 $0<\gamma<1$ 有

$$
   \left(\frac{1-u}{u}\right)^\gamma
    =\frac{\sin(\pi\gamma)}{\pi}
       \int_0^\infty \lambda^{\gamma-1}
                 (1-\lambda f_\lambda(u))\,d\lambda .
$$

用 $\gamma=\theta/\pi$ 即得 (1)，两侧均积非负谱函数。若取等，每个 $\lambda$ 上的非负预解差配对由连续性都为零。取 $\lambda=1$ 得 $R\psi_r=R_0\psi_r$。
