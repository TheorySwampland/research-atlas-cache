# 缩窄窗在二点标签上能读出的下界

ising-c4-02，Lacia。沿用 [磁标量稿](../scalar.md) 和 [相邻投影](limit.md)。本页的下界不假定有限损失。记 $\gamma(dq)=dq/(\pi(1+q^2))$。

## 结论

对有界实标签 $f(X)$，以 $Z_f$ 表为直积分乘法，令
$$
                       J^*Z_f J=w_f(M).
$$
该式右侧确为质量乘法，$\|w_f\|_\infty\le\|f\|_\infty$。有
$$
   \boxed{\displaystyle
      \|f\|_\infty^2\liminf_{N\to\infty}\ell_N^2
            \ge \frac12\operatorname{Var}_{q\sim\gamma}w_f(|q|).
          }                                                          \tag{1}
$$
若对所有有界实标签方差都为零，则 $\mu$ 支撑中每个 $X$ 的二点为 $r^{-2d}$。这尚未给出高点。若 $K_*<\infty$，由 [缩窄窗极限 (2)](kernel.md) 得
$$
   \operatorname{Var}_{q\sim\gamma} w_f(|q|)
       \le \|f\|_\infty^2\int (1-e^{-\pi a})^2\rho(da).
$$

## 质量与中心

所有中心标签与平移、推进、横向 Weyl 对及截锥模酉对易。按 [磁标量稿 (1)](../scalar.md#表示)，它们在 $b,k$ 变量上为恒等，作用在内部空间，且与 $\Lambda$ 强对易。压缩 $J^*Z_fJ$ 也与 $M^2$ 的谱乘法对易，因而在 $L^2(dM)$ 上为乘法。换元 $V_s Z_f V_s^{-1}=Z_{f\circ\sigma_{\log s}}$ 给
$$
          w_{f\circ\sigma_{\log s}}(M)= w_f(sM).
$$
于是写 $Z_N=Z_{f\circ\sigma_{-\log N}}$，有
$$
             L^*Z_N L=\mathcal B w_f(M/N)\mathcal B^*.              \tag{2}
$$
在源长变量 $R$ 上记 $H=\mathcal B M^2\mathcal B^*$。有
$$
   \|\mathbf1_{(0,1)}(R)w_f(\sqrt H/N)v_N\|
      \le \|f\|_\infty \ell_N .                                      \tag{3}
$$
这是 (2) 和 $\mathbf1_{(0,1)}(R)L^*=\mathbf1_{(0,1)}(R)L^*\mathbf1_{[0,1]}(\Lambda)$ 的直接结果。

若全部方差为零，则每个 $w_f$ 为常数。按单位轴距的点波测试得 $w_f=\mu(f)$。再取任意轴距，得 $\int f(X)G_X(r)d\mu(X)=r^{-2d}\mu(f)$。由连续性及支撑定义即得所述二点结论。

## 缩放极限

先令 $w_f$ 在 $(0,\infty)$ 连续。作单位变换 $x=N(R-1)$，输入 $v_N$ 变成
$$
         \sqrt2\,\mathbf1_{x>0}(1+x/N)^{-N-1/2}
             \longrightarrow u_+(x)=\sqrt2\,\mathbf1_{x>0}e^{-x}
                     \quad\text{于 }L^2(\mathbb R).
$$
这是逐点收敛和单位范数给出的。变换后的 $H/N^2$ 在 $x\le-N$ 上补零算子，所得非负自伴算子强预解收敛到 $P^2=-\partial_x^2$。事实上每个 $C_c^\infty(\mathbb R)$ 测试在所有充分大 $N$ 的定义域内，其作用为
$$
             -\partial_x^2+(d-1)(d-2)/(x+N)^2 .
$$
局部微分式可直接与 [磁标量稿 (3)](../scalar.md#参考磁波) 的 Gaussian 波配对。那些波为算子核，因为在质量方按 $1+M^4$ 加权后仍由 Laplace 唯一性稠密。分部积分无端点项，故紧支测试在自伴域。极限的 $C_c^\infty$ 为核，由预解式恒等式即得所述收敛。极限在零能无原子，故有界连续谱函数 $w_f(\sqrt{\cdot})$ 在零点即使无极限也可截断后强收敛。由 (3)，
$$
      \|\mathbf1_{x<0} w_f(|P|)u_+\|
                      \le \|f\|_\infty\liminf_N\ell_N.               \tag{4}
$$

## Cauchy 方差

用 Fourier 核 $e^{-iqx}$，$\widehat u_+(q)=\sqrt2/(1+iq)$。变换
$$
          b(q)\longmapsto \widehat u_+(q)b(q)
$$
是 $L^2(\gamma)$ 到 $L^2(dq/(2\pi))$ 的酉同构。令 $z(q)=(1-iq)/(1+iq)$，在 $\gamma$ 下为单位圆的均匀变量，故 $z^j,\ j\in\mathbb Z$ 给全正交基。对 $j\ge0$，$\widehat u_+z^j$ 是 $(1+iq)^{-l}$，$l\ge1$ 的有限线性组合，其逆 Fourier 支在正半轴。对 $j<0$ 同理为 $(1-iq)^{-l}$ 的有限线性组合，逆变换支在负半轴。因 $w_f$ 为实函数，其圆周 Fourier 系数的正负频率范数相同。故 (4) 左边平方恰为 $\frac12\operatorname{Var}_\gamma w_f(|q|)$。

最后用 $\log s$ 的光滑正近似单位平均 $f\circ\sigma_{\log s}$。对应 $w$ 是 $w_f(e^x)$ 在 $x$ 上的光滑化，范数不增且几乎处处收敛，故由有界收敛得一般的 (1)。
