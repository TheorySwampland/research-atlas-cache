# 共同谱带在单磁旋转不变分量上的必要支撑

固定[共同谱带 (1)–(5)](band.md)的切线和候选前提。用[平方根传播稿](tube.md)的光坐标 $u=t-x,w=t+x$，取 t16w [单磁质量][magnetic]和 02 [适配表示][frame]的规范。$P_\lambda$ 为全部抛物线荷的谱带交投影，$P$ 为其谱算子。这里不假定单磁投影和任何一份荷对易。

## 结论

$K$ 为轴距一归一的二点，$\psi_t$ 为时间轴高度 $t>0$ 的热磁波。则
$$
   \boxed{\quad
      e^{-2\lambda/t}K(2t)
          \ \le \|(1-P_\lambda)\psi_t\|^2
          \ \le C(1+\lambda/t)^{2\beta-1}e^{-2\lambda/t}K(2t) .
      \quad}                                                       \tag{1}
$$
首个不等式还对任意正热时的 Gram 矩阵成立，
$$
       [\langle\psi_t,(1-P_\lambda)\psi_u\rangle]_{t,u}
           \ \succeq\
       [e^{-\lambda(1/t+1/u)}K(t+u)]_{t,u}.                        \tag{2}
$$
故 $\psi_t\in\operatorname{Dom} e^{aP}$ 对 $a\ge0$ 恰当 $a<1/t$。谱带交在这个热磁波上给出了一个两侧相同的临界指数。

## 一维横坐标给出二维径向支撑

取 $\mathcal H_\sigma$ 为单磁平移波的闭线性张成，按质量 $m$ 和空间动量 $\mathbf p$ 分解，有
$$
      d\rho(m)\,\frac{d^2\mathbf p}{E},
           \qquad E=\sqrt{m^2+|\mathbf p|^2}.
$$
这是正能量的标量表示。$K(2t)=2\pi\int d\rho(m)\int_m^\infty e^{-2t E}\,dE$。投影到该子空间与 Poincaré 群对易，因而在适配标架中可先按 $b,k$ 纤维投影到内部磁列。这里 $b$ 为 $w$ 的光向动量，$k$ 为横向动量，$4ab=m^2+k^2$，$d^2\mathbf p/E=db\,dk/b$，$E=a+b$。确实该投影和 $b,k$ 及 $b$ 的伸缩、$k$ 的零旋转平移都对易，所以内部列的正交投影独立于 $b,k$。特别它和横位置 $Y=i\partial_k$ 的谱投影对易。坐标 $Y$ 与内部长度 $\Lambda$ 强对易。

若 $v\in\mathcal B_\lambda$ 关于圆心空间转动不变，其单磁投影仅依赖 $m,E$，记为 $F(m,E)$。由一根轴的 $Q=b(Y^2+\Lambda^2)$ 谱限制，每个 $b$ 处 $|Y|\le\sqrt{\lambda/b}$，故
$$
           k\longmapsto F\!\left(m,b+\frac{k^2+m^2}{4b}\right)
$$
的 Fourier 变换支在 $[-\sqrt{\lambda/b},\sqrt{\lambda/b}]$，对几乎所有 $m,b$ 成立。这里已把内部长度丢弃，不能据此对 $\Lambda$ 作磁压缩。

固定良好的 $m$ 及一枚良好的 $b$，令 $A=b+m^2/(4b)\ge m$。由一维 Fourier 反演和偶性，有一份有限复测度 $\nu$ 满足
$$
     F(m,E)=\int_0^{2\sqrt\lambda}
                  \cos\big(s\sqrt{E-A}\big)\,d\nu(s)
                                     \quad(E>A\text{ 几乎处处}).
$$
确实取 $k=2\sqrt b\sqrt{E-A}$，有限频带上的二次系数亦一次可积。右端整于 $E$。任两枚良好 $b$ 的延拓在共同半线上相同，故相同于全平面。又可取良好 $b$ 使 $A\downarrow m$，所以这给 $F(m,\cdot)$ 在 $[m,\infty)$ 的版本。无需假定 $b=m/2$ 那一条纤维可直接取值。

置 $U(z)=F(m,m+z_1^2+z_2^2)$。在 $z=x+iy$ 处，
$$
            |\Im\sqrt{z_1^2+z_2^2-(A-m)}|
                      \le\sqrt{|y|^2+A-m}.
$$
将复平方的实部与模代入即可。因此 $U$ 是二元整函数且 $|U(z)|\le C_{m,b}e^{2\sqrt\lambda |y|}$。在实轴平面它二次可积，由极坐标和 $F(m,\cdot)\in L^2([m,\infty))$。故 Fourier 支撑在半径 $2\sqrt\lambda$ 的闭盘。亦可直接测试开半平面 $\{p\cdot n>2\sqrt\lambda\}$ 内紧支的 Fourier 窗，积分平移到虚部 $-R n$，窗变换的指数衰减胜出，再送 $R\to\infty$；用有限方向分片即排除闭盘外的全部支撑。

换回径向变量，定义
$$
       (\mathcal A F)(m,h)=
              \int_0^\infty J_0(2\sqrt{hr})F(m,m+r)\,dr .
$$
按二次极限，$\mathcal A$ 是每条质量纤维上从 $dE$ 到 $dh$ 的等距满射，由实平面的 Fourier 等式，用 $|x|=\sqrt r$、$|p|=2\sqrt h$。上段结论即
$$
       \boxed{\qquad
         \mathbf1_{h>\lambda}\mathcal A F=0 .
               \qquad}                                             \tag{3}
$$

## 热波和余量

$P_\lambda$ 与所有空间转动对易，由所有方向共同取交。对 $\psi_t$ 任意有限线性组合 $v$，其最优逼近 $P_\lambda v$ 也转动不变。由 (3) 先投到单磁，再取 $h>\lambda$，得
$$
               \|(1-P_\lambda)v\|^2\ge
                          \|\mathbf1_{h>\lambda}\mathcal A v\|^2 .
$$
$\mathcal A\psi_t=t^{-1}e^{-tm-h/t}$ 由二维 Gaussian 变换。按 $2\pi\,d\rho\,dh$ 配对得到 (2)。另一侧是[谱带稿 (2)](band.md)。对 (2) 以 $\gamma\lambda^{\gamma-1}d\lambda$ 积分，任意 $\gamma>0$ 有
$$
       [\langle\psi_t,P^\gamma\psi_u\rangle]_{t,u}
           \succeq
       \left[\frac{\Gamma(1+\gamma)\,K(t+u)}
                     {(1/t+1/u)^\gamma}\right]_{t,u}.             \tag{4}
$$
指数临界点的结论同理由 (1) 直接得到。未证明 (3) 是单磁投影的充分条件。即使在一枚质量上横坐标的限制精确取到，内部长度与其余输出的限制仍在。

[magnetic]: ../../20261211-conformal-locality/light/scalar.md
[frame]: ../../20261211-ising-c4-02-entropy/isolate/cap.md
