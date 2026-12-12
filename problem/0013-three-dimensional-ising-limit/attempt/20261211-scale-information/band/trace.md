# 条件行积在薄球壳上的平方积分

ising-04，Lacia。接 [薄频集预测 (1)–(5)](predict.md)、[径向 Gram (2)](gram.md)。使用同一实际切线、同一观测精度 $t>0$。取径向可测 $E\subset\Omega$，$v=m(E)\in(0,1)$，$\mathcal H=L^2(E,dp_*)$，可先取共轭对称的实形式。用 $\{e_j\}$ 表任一正交基，$e_x(p)=e^{-ip\cdot x}$ 表点 $x$ 的空间求值向量。下标 $x$ 只在此含义下使用。

## 条件平方量

沿用 [预测稿 (5) 前](predict.md) 的 $h_t,G_z,\xi_\lambda$。对 $f,g\in\mathcal H$ 定义
$$
   D(f,g)=\int dz\iint_{E^2} e^{i(q-p)\cdot z}
               \overline{f(p)}g(q)G_z(p,q)\,dp_*dq_*,
    \qquad D^Z(f,g)=E[D(f,g)\mid Z].
$$
它是 [单层鞅 (3)](relay.md) 的两窗瞬时二次变差减去其期望。积分先作动量，再作空间。$Z$ 为独立加了半份剩余方差的 [第二次报告 (1)](predict.md)。记
$$
     d=\sum_j E|D(e_x,e_j)|^2,\qquad
     d^Z=\sum_j E|D^Z(e_x,e_j)|^2.
$$
两者不依赖 $x$ 及正交基。存在共同的 $C,K$，使
$$
 \boxed{\quad
    d^Z\le d\le C (1+t)^{-2}J(t) v^2,
                \qquad d^Z\le C\Lambda^K v^{2+1/72}.\quad}          \tag{1}
$$
$J$ 为 [Gram 稿 (2)](gram.md) 的共同可积上盖，在 $t\ge1$ 可取 $C(1+t)^{-2}$，$\Lambda=2+t+t^{-1}$。

## 按一枚平稳系数计算

先取 $G_z(p,q)=e^{ic_0(l\cdot p+n\cdot q)}\xi(z)$，$\xi$ 居中平稳。若
$$
             E[\xi(z)\overline{\xi(z+u)}]
                         =\int e^{-ik\cdot u}S(k)dk_*
$$
且 $S\ge0$ 可积，则
$$
      \sum_j E|D(e_x,e_j)|^2
                 =\int S(k)m(E\cap(E+k))dk_* .                     \tag{2}
$$
确实对 $D(f,g)$，$\xi$ 的空间测试为两份 Fourier 窗的逆变换之积，其中一份取共轭，附加上述两相位。故该测试一次可积，$D(f,g)$ 二次范数至多 $\|\xi\|_2\|f\|_2\|g\|_2$。其平方期望为
$$
   \int S(k)\left|\int_{q,q+k\in E}
          \overline{f(q+k)}g(q)
                      e^{ic_0(l\cdot(q+k)+n\cdot q)}dq_*\right|^2dk_* .
$$
先用光滑测试计算，再用二次逼近即可。代 $f=e_x$ 并在 $g=e_j$ 求和即得 (2)。也由此看出各测试变量的频率方向。

在 [预测稿 (5)](predict.md) 的场 $\xi_\lambda$ 中，$S_\lambda$ 存在，且
$$
       \|S_\lambda\|_1+\|S_\lambda\|_2
                \le C\Lambda^K\langle\lambda\rangle^{-2b}.
$$
确实平稳系数有正谱测度，且 $4a>2$ 使协方差核平方可积，故用 Plancherel 给密度。谱也可用整层平移在场和白噪声联合二次空间中的谱投影定义，先将 $z$ 的原点选为可测核的 Lebesgue 点。具体地，行在联合空间上平移等变，在几乎处处的空间点给定 $L^2$ 读数。将读数按反向平移送回原点，所得 $L^2$ 向量值函数在每个平移下几乎处处不变，由 Fubini 它几乎处处等于同一向量。因此上述谱定义给出原系数的版本。联合平移在二次空间上强连续，由有界连续柱函数逼近即可。

条件投影 $E[\,\cdot\mid Z]$ 与平移交换，所以条件系数的谱密度 $S_\lambda^Z$ 满足
$$
        0\le S_\lambda^Z\le S_\lambda,
        \qquad \int S_\lambda^Z(k)dk_*
               \le C\Lambda^K\langle\lambda\rangle^{-2b} v^{1/24}.
                                                                    \tag{3}
$$
第一式也可由对任意空间平均窗作条件 Jensen 直接得到，第二式用 [预测 (5)](predict.md)。

## 条件化后的改进

径向集合有
$$
            m(E\cap(E+k))\le C v^2 |k|^{-1}\qquad(k\ne0).           \tag{4}
$$
固定 $k$，在空间球坐标中以 $k$ 为轴，取 $r=|q|,s=|q-k|$，积掉方位角，体积元为 $2\pi rs\,dr\,ds/|k|$，可将三角形限制删去上盖积分。两枚半径在同一正紧区间，得 (4)。

取 $\delta=v^{1/36}$，则
$$
 \int S_\lambda^Z(k)\,|k|^{-1}dk_*
     \le C \delta^{1/2}\|S_\lambda\|_2+\delta^{-1}\|S_\lambda^Z\|_1
     \le C\Lambda^K\langle\lambda\rangle^{-2b}v^{1/72}.
$$
因此 (2)–(4) 给 (1) 的后一个上盖，按 $\ell^2(j)\otimes L^2(\Pr)$ 三角不等式对 $\lambda$ 求和即可，$b>6$。条件期望可逐项取，因原级数已经绝对收敛于概率二次范数。具体地，先把 $z$ 积分限于有限域，逐项展开合法。上节中每项用两测试的逆变换后的一次可积乘积上盖，常数对积分域一致。再穷尽全空间，由 $\sum_\lambda\|\xi_\lambda\|_2<\infty$ 即得所用积分。此积分也与瞬时括号一致，后者按两个鞅系数的空间平方可积性成立。

## 未条件化的全时间上盖

为证明 (1) 的第一个上盖，不能将上节的 $\Lambda^K$ 直接积时间。先用一般的行积 $G_z$。记 $S_{\lambda\mu}(k)$ 为其两枚 Fourier 系数的交叉谱密度，$\phi_\lambda(p,q)$ 为相应的单位相位。设
$$
     S(k;p,q)=\sum_{\lambda,\mu}\phi_\lambda(p,q)
               \overline{\phi_\mu(p,q)} S_{\lambda\mu}(k).
$$
由正谱矩阵，$|S_{\lambda\mu}|\le\sqrt{S_\lambda S_\mu}$，可对所有指标同时成立。因此双级数按 $k$ 的一次范数绝对可和，收敛上盖不依赖 $p,q$。对固定 $p,q$ 这是 $G_z(p,q)$ 的谱密度，几乎处处 $k$ 可取连续于 $p,q$ 的同一版本。将 (2) 的证明对两枚指标极化，得到
$$
                  d=\iint_{E^2} S(p-q;p,q)\,dp_*dq_* .             \tag{5}
$$
特别地，$e_x$ 的相位相消，值不依赖 $x$。以上相同论证也适用于投影后的双级数。没有把仅定义到零测集的多变量函数直接限制到一张对角面。

将 $h_t$ 换为 $H_t$，对应的密度记为 $S_H$。因前者只是后者乘 $a_t$，故 $S=a_t(p)^2 a_t(q)^2 S_H$。所需等式可先对可数稠密动量取共同版本，再用连续性。由 [行范数 (1)](gram.md)，$a_t\le C(1+t)^{-1}$。为估计 (5)，以 [Gram 稿](gram.md) 的 $K_u(p,q)$ 记 $H_t$ 行积的协方差。则
$$
 \iint_{E^2} S_H(p-q;p,q) dp_*dq_*
     =\lim_{L\to\infty}\int du\, b_L(u)
                   \iint_{E^2} e^{i(p-q)\cdot u} K_u(p,q)dp_*dq_*,
                                                                    \tag{6}
$$
其中 $b_L$ 是该稿 (6) 的归一交叠体积。右侧在频率上把 $S_H$ 的第一变量与核 $L^{-3}|\int_{D_L}e^{ik\cdot z}dz|^2$ 卷积。这个核相对于 $dk_*$ 的质量为一，是逼近单位。对每对 Fourier 系数，卷积在一次范数下收敛。再在 $p,q$ 上积分至多增加 $m(\Omega)$ 的因子。按上述双级数的一次可和性，得到 (6)。

[Gram 稿的球面积分](gram.md#球面积分与时间积分) 直接给 (6) 右端上盖 $(1+t)^2 J(t) v^2$，这一步对径向 Borel 集不要求边界零测。将 $a_t$ 的四个因子放回并用 $S_H\ge0$，即得 $d$ 的上盖。$d^Z\le d$ 由条件 Jensen 即得。

(1) 对有限线性组合或整个频率空间都有效。将它用于输运时，只须把输出限制在一个有界空间立方，输入仍可用整个频带。
