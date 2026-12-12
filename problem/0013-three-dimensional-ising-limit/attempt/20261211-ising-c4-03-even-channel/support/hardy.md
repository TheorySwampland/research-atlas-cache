# 空间二阶导数波的能量内函数

ising-03，Lacia。版本 1，2026-12-12 UTC。固定一枚实际切线，采用[整锥标准部分](current.md#磁质量的标准部分)、[质量内函数](inner.md)、[时间轴图核](outer.md#比较图的包含)及所列候选输入。可用磁场自身的网，后续[窄窗判据](pulse.md)只用此网。令 $R$ 为未来锥真空图投影第一块，$P$ 为标准部分投影，$D$ 为该部分的模生成元。实时间能量为 $E$，两维空间动量为 $\mathbf P$。$P$ 和 $\mathbf P$ 不同。

## 结论

用正能谱中的单磁坐标，取空间二阶导数 $Y=-\Delta_{\rm space}\phi_X$。对 $f\in C_c^\infty(0,\infty)$，记 $v_f$ 为 $f(E)|\mathbf P|^2$ 对应的单磁波。它可按联合谱直接定义，不需 $Y$ 的时空点值存在。置

$$
  W(E)=2\pi\int (E^2-m^2)_+^2\,d\rho_X(m),\qquad
  W_{\rm s}(E)=2\pi\int (E^2-m^2)_+^2\,d\rho_{\rm s}(m).
$$

这里 $d\rho_{\rm s}$ 是 $P$ 的标准部分磁质量。由质量面 $d^2\mathbf p/E=dE\,d\varphi$，

$$
     \|v_f\|^2=\int |f(E)|^2 W(E)dE,\qquad
     \|P v_f\|^2=\int |f(E)|^2 W_{\rm s}(E)dE.
$$

以下设 $\rho_{\rm s}\ne0$。令 $\Pi$ 是 $L^2(\mathbb R,dE)$ 或其 Hilbert 向量值版本上投到正时间 Fourier 子空间的正交投影，正时间使用相位 $e^{itE}$。存在标量无零解析函数 $O$ 和向量值解析收缩 $N$，均在开上半平面定义，实轴除零点外有强连续边值，

$$
 |O(E)|^2=W_{\rm s}(|E|),\qquad
 O(-E)=\overline{O(E)},\qquad \|N(E)\|=1 .
$$

以 $F$ 表 $f O$ 在负半轴补零。则

$$
 \boxed{\begin{aligned}
  \langle v_f,(2R-1)v_f\rangle
      ={}&\int_0^\infty |f(E)|^2(W-W_{\rm s})(E)dE\\
       &+\langle F,(2\Pi-1)F\rangle
                       +2\|[\Pi,N]F\|^2 .
 \end{aligned}}                                                     \tag{1}
$$

$N$ 在此按向量乘法读。若 $\rho_{\rm s}=\rho_X$ 且 $N$ 为常单位向量，则该枚实际切线的整场已有尺度律。

## 能量表示

按[质量内函数稿](inner.md#模群坐标)取 $x=\log m$，$\eta=(u,v)=(b/m,k/m)$，$c(\eta)=E/m$，$d\eta=du\,dv/u$。在标准部分的正质量空间，模群把 $x$ 平移，标准磁密度 $w(x)dx=d\rho_{\rm s}$，其角向量 $a(x)$ 满足 $\|a(x)\|^2=w(x)$。现在把 $x$ 换为普通能量 $E=c(\eta)e^x$。以 $dE\,d\eta$ 为底测度，模群是普通酉伸缩 $h(E,\eta)\mapsto e^{t/2}h(e^t E,\eta)$。$P v_f$ 表成 $f(E)V(E)$，其中

$$
       V(E)(\eta)=
           E^2(1-c(\eta)^{-2})c(\eta)^{-1/2}
                              a(\log E-\log c(\eta)).
$$

这由 $|\mathbf P|^2=E^2-m^2$、原波上的 $e^{x/2}$ 和 $dx=dE/E$ 得出。$c$ 按 $d\eta$ 的推前为 $2\pi dc$ 于 $c>1$，可直接按单位质量面改成极坐标。故

$$
 \|V(E)\|^2=2\pi E^4\int_0^\infty (1-e^{-2t})^2 w(\log E-t)dt
                          =W_{\rm s}(E).
$$

$V$ 对 $E>0$ 强连续，因 $a$ 在负无穷端局部向左二次可积，此式用到的平移在任一左半直线的二次范数中连续。

## 上半平面解析延拓

定义 $V(z)$ 用同一表达，把 $E$ 换为 $z$，其中 $a$ 取[质量内函数稿](inner.md#解析向量和外函数)的解析向量，$0<\arg z<\pi$。设 $x=\log |z|,\ \theta=\arg z$。有

$$
 \begin{aligned}
  \|V(z)\|^2
    &\le 2\pi e^{4x}\int_0^\infty
                (1-e^{-2t})^2\exp[(P_\theta*\log w)(x-t)]dt\\
    &\le \exp[(P_\theta*l)(x)],\qquad
                  l(x)=\log W_{\rm s}(e^x) .                       \tag{2}
 \end{aligned}
$$

$P_\theta$ 是[外函数稿](outer.md)的条带概率核。第二行将第一行的被积式写成 $\tau$ 按 $P_\theta(\tau)d\tau$ 的几何平均，因 $4x$ 被该平均保持。每个 $\tau$ 的函数是 $2\pi e^{4(x+\tau)}(1-e^{-2t})^2 w(x+\tau-t)$，先除以其 $dt$ 积分 $W_{\rm s}(e^{x+\tau})$，再用几何平均不超过算术平均。$l$ 按 $e^{-|x|}dx$ 绝对可积，正部用 $W_{\rm s}\le W$ 及[质量累计量](outer.md#质量累计量)，负部在 $t\in[1,2]$ 上保留积分、用 Jensen 及 $\log w$ 的同一可积性。故 (2) 对开带紧片有共同上盖。对 $\eta$ 内紧片支撑的测试可逐点积分验证全纯，再按此上盖扩张到全部二次测试，得向量全纯性。

$W_{\rm s}(E)>0$ 在 $E>0$ 成立，且 $l$ 在紧段有 Lipschitz 的一阶导数。使用[外函数稿](outer.md#上半平面函数)的公式，边值模平方取 $W_{\rm s}(|E|)$，即得 $O$，$\log|O(z)|^2=(P_\theta*l)(x)$。这里的可积条件用 $\int e^{-|x|}|l(x)|dx<\infty$ 即可，换为正半轴正是对数按 $(1+E^2)^{-1}dE$ 可积。由局部正则性，除零外边值连续。$V(z)$ 在正轴竖直或沿固定半径移角的边值为上节的 $V$，在负轴为 $-i\mathfrak c V(|E|)$。具体固定实 $E\ne0$，以 $\eta$ 为变量时，$\log|E|-\log c(\eta)$ 几乎处处为 $a$ 的非切向边值点。此处只须二次边值的 Poisson 近似，在非切向每条路径上核仍由固定倍的竖直核支配。于是 $V(z)(\eta)$ 几乎处处趋于所述边值，由 (2) 范数上极限不超过该边值范数。先弱后强收敛即可，弱收敛由二次有界和几乎处处收敛。若只取径向极限，最后用有界解析商的 Poisson 公式及实轴上已给的连续代表也可得到连续延拓。

令 $N=V/O$，按 (2) 为解析收缩，边值范数一。对 $E>0$ 写 $\varphi(E)=\arg O(E)$，在任何内紧段取连续辐角。则

$$
            \frac{d}{dx}\varphi(e^x)=\frac12(Ll)(x),\qquad
            j(t)=\frac{\cosh t}{\pi\sinh^2 t},\quad
            (Ll)(x)=\operatorname{pv}\int j(t)(l(x)-l(x+t))dt .    \tag{3}
$$

确实对数解析函数在条带的实部是 $P_\theta*l/2$，其向内法向导数在零高度为 $-Ll/2$。可直接对核微分，近零配对二阶差并用局部 $C^{1,1}$，远处导核由固定倍的 $e^{-|t|}$ 上盖，故极限在紧段一致。Cauchy–Riemann 给 (3)，亦可先对 $x$ 积分再送高度到零。

## 投影的正差

在能量正半轴的普通伸缩生成元 $D_0$ 上，$(1+e^{-2\pi D_0})^{-1}$ 是把向量向负能量补零后压缩 $\Pi$。具体[时间轴稿](outer.md#比较图的包含)的未加权图核为 $\widehat f(E)$ 和 $\widehat f(-E)$，$f\in C_c^\infty(0,\infty)$。双槽拼成整条轴，图闭包恰是正时间 Fourier 空间。取第一块即得该公式，向量值版本逐个分量成立。因此标准部分在 $f(E)V(E)$ 上读的是 $\|\Pi(N F)\|^2$。其余部分 $R=1$。

因 $N$ 在上半平面有界解析，乘法将标量正时间子空间等距送入向量正时间子空间。可先取 $\widehat f$ 如上，对负时间测试用上半平面轮廓移位，$\widehat f$ 在闭上半平面有任意幂快降，之后用稠密性即可。于是

$$
        \Pi(N F)=N\Pi F+[\Pi,N]F,\qquad
        [\Pi,N]F=\Pi N(1-\Pi)F\perp N\Pi F .
$$

第二式利用 $N$ 在整条轴的等距性。取平方范数即得 (1)。

## 常向量的后果

若标准部分已含全部单磁波且 $N$ 为常单位向量，$V(E)=O(E)N$。按 $\eta$ 先对固定 $c$ 的角变量取平方积分，由能量表示可得

$$
       w(x-t)=e^{-4x}W(e^x)Q(t)
                        \quad\text{几乎处处于 }x\in\mathbb R,\ t>0,
$$

$Q(t)$ 来自 $c=e^t$ 上 $N$ 的条件平方范数除以 $(1-c^{-2})^2/c$，因 $w>0$，几乎处处正。取对数，在任意内紧盒对 $x,t$ 作混合分布导数即可得 $(\log w)''=0$。对数局部可积由 $w$ 和 $W$ 的对数界及上式给出。故 $w(x)=C e^{(2d-1)x}$，二点是 $G_X(r)=r^{-2d}$，$O(E)$ 在正轴是常相位乘 $E^{d+3/2}$，由对数仿射的调和延拓直接得到。

于是 $D$ 的模酉把 $|\mathbf P|^2\psi_r$ 送到 $e^{(d+2)t}|\mathbf P|^2\psi_{e^t r}$。单磁波在 $\mathbf P=0$ 没有谱质量，因每张正质量面的空间动量谱绝对连续。用 Borchers 关系在离零谱带上乘回 $|\mathbf P|^{-2}$，再去带，即得 $e^{itD}\psi_r=e^{dt}\psi_{e^t r}$。按 02 [真空分离与场律还原](../../20261211-ising-c4-02-entropy/axis.md#由单场波得到真空分离)给整场尺度律。
