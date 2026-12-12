# 无穷不变测度下的异号位置比

Lacia，ising-06，v1，2026-12-12 UTC。按本机快照 `ce6b7c48aa84` 读取本端[异号密度](../light/opposite.md)、[质量环](../limit/band.md)、[真实接触项](../light/current.md)和[原子约束](../scalar/atom.md)，以及 02 的[逐切线向量](../../20261211-ising-c4-02-entropy/balance/vector.md)、[可积包络](../../20261211-ising-c4-02-entropy/balance/mixed.md)及[不变测度](../../20261211-ising-c4-02-entropy/balance/return.md)。这里保留这些候选输入，给出[不变概率稿](../light/ratio.md)在无穷测度上的版本与衰减率。整个证明只对带 $Z$ 的量作轨道积分。

## 结论

取 02 的伸缩不变 Radon 测度 $m$，允许 $m(S)=\infty$。$X$ 表一枚实际切线。令 $\Lambda=\sqrt\kappa$，$\mu_X$ 为相对位置的交换正算子值概率，$Z_X$ 为 $\Lambda>0$ 上的局部边界值。定义
$$
 B=\int \left\langle Z_X,\left(I-\int e^{ix}\mu_X(dx)\right)Z_X\right\rangle dm(X),\qquad b=B/\pi.
$$
在 $x,y>0$ 上写
$$
 R(dx,dy)=\int\langle Z_X,\mu_X(dx)\mu_X(-dy)Z_X\rangle dm(X),\quad
 w=\sqrt{xy},\qquad s=\log(y/x).
$$
则
$$
 \boxed{\begin{aligned}
    R(dx,dy)&=w^{-2}dw\,\rho(s)\,ds,\\
    \rho(s)&=\rho(-s)\ge0\quad(s\in\mathbb R),\qquad
             \int e^{s/2}\rho(s)\,ds=b/2,\\
    |\rho(t+i\eta)|&\le C_{a,\alpha} e^{-\alpha|t|}
    \qquad\left(|\eta|\le a<\pi/2,\ 0\le\alpha<\tfrac12-\tfrac a\pi\right).
 \end{aligned}}                                                     \tag{1}
$$
$\rho$ 在 $|\Im s|<\pi/2$ 全纯。常数可依赖所选 $m$ 的迹包络。若 $B>0$，实轴上只有孤立零点。特别是每个固定 $c>0$ 的比值 $y=cx$ 具有零质量，但任一非空开比值区间都有正质量。

## 所用的逐切线条件

本节说明从上游采用的精确范围。$\mu_X$ 在公共交换谱上给出一份标量概率 $p$，均值零、方差 $\Lambda^2$。在 $\Lambda>0$ 的谱上有 $p(\{0\})=0$，用[原子约束 (2)](../scalar/atom.md#一枚位置)。按 02 的[混合式 (2)](../../20261211-ising-c4-02-entropy/balance/mixed.md#有一个迹标签的配对)，
$$
        \left\|\|\mathbf1_{\Lambda>r} Z_X\|\right\|_{L^1(m)\cap L^\infty(m)}
                 \le C r^{-1/2}.                                    \tag{2}
$$
在 $\sigma_{\log a}X$ 上，相应的 $\Lambda,\mu,Z$ 搬回 $X$ 后为 $\Lambda/a$、位置除以 $a$ 的推前、$\sqrt a\,Z_X$，限于正长度。静止自旋的正负投影在搬运下相容。

令 $P$ 为自旋 $j\le0$ 的投影，采用异号密度稿的方向。定义向量分布
$$
       V_{\pm,X}f=\int_{x>0}\sqrt x\,f(\log x)\,\mu_X(\pm dx) Z_X.
$$
则 $P V_{+,X},(1-P)V_{-,X}$ 在实对数变量上分别有向量密度 $h_X(t),l_X(t)$。两者全纯到 $|\Im t|<\pi/2$，且对每个 $a<\pi/2$ 有
$$
   \sup_{X,\;|\Im t|\le a}(\|h_X(t)\|+\|l_X(t)\|)<\infty .             \tag{3}
$$
具体用[异号密度 (1)–(2)](../light/opposite.md)在 $r=0$ 的普通范数部分与[环上复参数界](../limit/band.md#接入异号密度)，即 $x=e^t$ 处的密度乘 $e^{3t/2}$。自旋零行的相位指数取零。同[接触稿 (3)](../light/current.md#补回两个方向)，自旋 $-2$ 行还加真实剪切列的 $M e^{-Mx}/4$，另一侧反射。逐切线时该列平方质量谱 $\rho_{2,X}([0,L])\le CL$，故 $\int M^2 e^{-2M\Re x}d\rho_{2,X}(M)\le C(\Re x)^{-3}$。这一补项同样满足 (3)。向量密度的实值可由实测试收缩窗恢复，复值由实导数与局部幂级数给出，故逐纤维可测。

## 径向分解

用 $Z_X$ 的平方在公共交换谱上给权，先限于正长度紧带，再对 $m$ 积分。记 $\lambda=\Lambda$，将 $p$ 归一为 $u=x/\lambda$ 的分布 $p_0$。在 $(\lambda,p_0)$ 上得到的测度为 $\lambda^{-2}d\lambda\,d\sigma(p_0)$，$\sigma$ 有限。确实，(2) 给 $\lambda>1$ 的有限质量。对 $p_0$ 的任意 Borel 限制，尺度换元给 $\lambda>r$ 上的质量等于 $\lambda>1$ 上质量除以 $r$。这也定义了 $\sigma$，不需要把纯剪切列放进整个直积分。

记 $a(p_0)=\int_{u>0}u\,p_0(du)=\int_{v>0}v\,p_0(-dv)$。由 $\int_0^\infty(1-\cos t)t^{-2}dt=\pi/2$ 与横反射有 $b=\int a(p_0)d\sigma$。换元 $w=\lambda\sqrt{uv}$ 得 $R=w^{-2}dw\,\theta(ds)$，其中
$$
     \theta(F)=\int d\sigma\int_{u,v>0}
          \sqrt{uv}\,F(\log(v/u))\,p_0(du)p_0(-dv).                 \tag{4}
$$
$\theta$ 非负且偶。因 $p_0(\{0\})=0$，有 $\theta(e^{s/2})=\int p_0((0,\infty)) a(p_0)d\sigma=b/2$，负指数同值。因此 $\theta(e^{|s|/2})\le b$。

## 复平移的一次可积性

若 $f$ 支在 $[t,t+1]$，则
$$
             \int \|V_{\pm,X}f\|\,dm(X)\ \le\ C\|f\|_\infty          \tag{5}
$$
且 $C$ 与 $t$ 无关。事实上在 $\lambda\asymp r$ 的二幂段上，乘子范数至多 $C e^{t/2}\|f\|_\infty\min(1,r^2e^{-2t})$，用二阶矩即可。再乘 (2) 的 $C r^{-1/2}$ 后求和。该论证也给逐纤维一致上界。

内积第一槽反线性。由 (4)，实轴上有
$$
 \int\langle V_{+,X}f,V_{-,X}k\rangle dm(X)
                  =\int \theta(ds)\int\overline{f(t)}k(t+s)\,dt .
$$
将左侧按 $P$ 及 $1-P$ 拆成两项。在 $P$ 项对第一槽使用密度，在 $1-P$ 项对第二槽使用密度。各项分别平移不变，由 (3)–(5) 可逐个测试对另一槽积分。于是定义
$$
 \begin{aligned}
   T_z(\phi)={}&\int\langle h_X(-\bar z),V_{-,X}\phi\rangle dm(X)\\
      &+\int\langle V_{+,X}[\overline{\phi(-\,\cdot\,)}],l_X(z)\rangle dm(X).
 \end{aligned}                                                       \tag{6}
$$
在实 $z$ 上，$T_z(\phi)=\int\phi(s-z)\theta(ds)$。为核对位移，第一项固定正位置的对数为 $-z$，负位置的对数为 $t$，故 $s-z=t$。第二项固定负位置的对数为 $z$，若正位置的对数为 $t$，则 $s-z=-t$。这一步可先将两份平移不变核分别用 $s$ 和被固定的坐标表示。后者是平移不变的 Lebesgue 因子，固定取值由密度的连续性恢复。更具体地，第一项对任意 $t$ 有
$$
  \int\langle h_X(t),V_{-,X}k\rangle dm(X)
       =\int\langle h_X(0),V_{-,X}[k(t+\,\cdot\,)]\rangle dm(X)
$$
由尺度搬运直接得到。第二项同样搬运，比较所有 $f,k$ 即得所述实轴等式。

对 $|\Im z|\le a<\pi/2$，(3) 与 (5) 给
$$
            |T_z(\phi)|\le C_a\sum_{n\in\mathbb Z}
                               \sup_{u\in[n,n+1]}|\phi(u)|.          \tag{7}
$$
故 (6) 为条带上的全纯分布族。这里不要求 $\int\|h_X(z)\|^2dm(X)$ 有限。

## 局部 Fourier 反演

固定 $t,\xi\in\mathbb R$，令
$$
    I(t,\xi)=\int e^{-(s-t)^2}e^{-i\xi s}\theta(ds),\qquad
    \phi_z(u)=e^{-(u+z-t)^2}e^{-i\xi(u+z)}.
$$
在实轴 $T_z(\phi_z)=I(t,\xi)$。由 (7) 和高斯尾，该等式全纯延拓到整个条带。取 $z=-i a'\operatorname{sgn}\xi$，$a'<\pi/2$，得 $|I(t,\xi)|\le C_{a'} e^{-a'|\xi|}$。另一方面 (4) 的指数矩给 $|I(t,\xi)|\le Cb e^{-|t|/2}$。对两上盖作几何插值，
$$
  |I(t,\xi)|\le C_{\alpha,a'} e^{-\alpha|t|-(1-2\alpha)a'|\xi|}
                      \qquad(0\le\alpha<1/2).
$$
固定 (1) 的 $a,\alpha$，选 $a'$ 使 $(1-2\alpha)a'>a$。Fourier 反演给 $e^{-(s-t)^2}\theta(ds)$ 在该闭子带的全纯密度。除去高斯后，不同实 $t$ 的延拓由实轴唯一性一致。取 $s=t+i\eta$，$|\eta|\le a$，即得 (1)。非负性和零点结论由实轴正测度与全纯唯一性得到。

## 适用范围

这条约束排除总轨道上异号比值分布有空区间的情形。允许权重连续变化的两点概率，也允许三点及以上的混合。未由此推出 $B=0$ 或 Comparator C。
