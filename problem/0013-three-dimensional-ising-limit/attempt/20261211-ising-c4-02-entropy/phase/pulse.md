# 从一列较慢的指数衰减提取时域测试

ising-c4-02，Lacia。取[单阶数稿](order.md)的全部输入与记号，额外使用[小菱形误差传播](flat.md)。本页将单阶数稿的 (2) 放宽。证明为候选，尚未取得所需衰减。

## 结论

固定 $0<h\le1/16$。若存在 $\alpha>1/3$ 及任意一列 $n\to\infty$ 使
$$
                        b_n(h)\le e^{-n^\alpha},                    \tag{1}
$$
则[时间轴图](../axis.md)取等号，$\operatorname{supp}\mu$ 的每一枚切线按同一 $d$ 伸缩协变。这里 $\alpha$ 是所试验的衰减指数，与滑动幂下界的记号无关。常数因子可通过略减 $\alpha$ 吸收。

## 一小段矩

可设 $1/3<b<\alpha<1$。沿 (1) 取 $N=\lfloor n^b\rfloor$，$a_N=\sqrt{N/n}$。取任一固定大 $K$。令 $s=3/4$，$j=0,1$ 为两支。由[单阶数稿 (3)](order.md#从一阶数到一段)，有
$$
                \left\|\frac{s^m}{m!}Y_{h,j}^{(m)}(s)\right\|
                     \le e^{-c n^\alpha},
                         \qquad n\le m\le n+K N.                    \tag{2}
$$
说明速率变化。该稿函数 $f_n$ 的实径上界换为 $C e^{-n^\alpha}$，原半圆弧上界 $C^n$ 不变。在中心半径 $\eta=c_0 n^{\alpha-1}$ 上，弧的调和测度至多 $C\eta$，可用半圆的 Poisson 公式或关于直径作奇反射后的内部导数界。取 $c_0$ 足够小，该盘上 $f_n$ 模至多 $e^{-3n^\alpha/4}$，$(s/(s-\eta))^n\le e^{n^\alpha/4}$。Cauchy 提取 $K N$ 阶只多付 $\exp(O_K(N\log n))$，得到 (2)。

可在同一满测度集上对 $X_N=\sigma_{\log a_N}X$ 用 (2) 的逐纤维版本，右侧略减 $c$。确实尺度换元的测度密度由[磁二点权](../weight.md)与滑动幂至多是 $n$ 的一个固定幂，再按 Markov 和 Borel–Cantelli 即可，亦可同时处理所有正整数 $K$。在此满测集固定 $X$。取充分小的常数 $r>0$，使 $\mathcal A_{X_N}(D_r)$ 的欧氏替身支于 $Q_h$ 且适用于 $u=s$ 附近，[同一读数公式 (3)](kelvin.md#欧氏数据)的常数可以固定。换回 $X$，取 $B\in\mathcal A_X(D_{r a_N})$，先要求 $B$ 沿实时间已磨光。令
$$
   A(z)=F_B(z),\qquad C(z)=\overline{F_{B^*}(\bar z)},\qquad
   \omega=e^{2\pi i d}.
$$
于是割平面上的两函数
$$
   f_j(u)=\tfrac12 u^{j/2-d}
             \big[A(a_N/\sqrt u)+(-1)^j C(a_N/\sqrt u)\big]
$$
在 $s$ 的归一系数 $s^m f_j^{(m)}(s)/m!$ 满足 (2) 的上界乘 $C\|B\|$。因为换元只多付 $g_X(a_N)$，其至多多项式增长，已吸收到略减后的 $c$。上界不含 $B$ 的磨光代价。

## 变量与权

简写 $a=a_N$。令
$$
 \begin{gathered}
 D(t)= A(-it)-\omega C(it), \qquad
 D'(t)= C(-it)-\omega A(it),\\
 y=y(t)=\frac1{s t^2+a^2},\qquad x=x(t)=1-a^2 y,\qquad
                  W_j(t)=2 y\, t^{2d-j-1}.
 \end{gathered}
$$
此处 $D'$ 只是第二个函数的记号，不取导数。由[单阶数稿 (6)](order.md#从实轴预测取割线矩)，在割线负点 $-q$ 上取 $q=a^2/t^2$ 得
$$
 \left|\int_0^\infty W_j(t)\,x(t)^m
                 [D(t)+(-1)^j D'(t)]\,dt\right|
                     \le C \|B\|e^{-c n^\alpha}
                \quad(n\le m\le n+K N).                           \tag{3}
$$
具体地，割线跳量是
$-q^{j/2-d}e^{i\pi(j/2-d)}[D+(-1)^j D']/(4\pi i)$，
且 $|dq|/(s+q)=2(1-x)\,dt/t$，$x=s/(s+q)$。删掉的 $a^{2+j-2d}$ 只损失多项式。因 $y=a^{-2}(1-x)$，(3) 可将 $x^m$ 换成 $x^n P(y)$，只要 $P$ 次数至多 $K N$ 且系数绝对和至多 $\exp(O_K(N\log n))$，右边再略减 $c$。这里有意留下了 $b<\alpha$ 的余量。

## 用这些矩逼近同一 Gaussian

存在固定 $\lambda>0$、原点以外的开区间 $I$ 含一，以及 $c_1>0,K<\infty$，对 $T\in I$ 和两支 $j$ 可取上节允许的实多项式 $P$，使
$$
 \left\|\mathbf1_{t>0} W_j(t) x(t)^n P(y(t))
        -\sqrt{\lambda N/\pi}\, e^{-\lambda N(t-T)^2}\right\|_{W^{2,1}(\mathbb R)}
                              \le e^{-c_1 N}.                       \tag{4}
$$
下面给出构造，尤其 $\lambda$ 及所逼近的平移核均与 $T,j$ 无关。

记 $y_0=y(T)$，$x_0=x(T)$，$m_0$ 取 $N y_0/(1-a^2 y_0)$ 的最近整数。令
$$
 E_N(y)=\left(\frac{1-a^2 y}{x_0}\right)^n
                           \left(\frac y{y_0}\right)^{m_0}
       =\exp\big(N[g(y)-g(y_0)]\big),
 \qquad
 g(y)=a^{-2}\log(1-a^2 y)+(m_0/N)\log y .
$$
在 $y_0$ 附近用标准支，$t(y)=\sqrt{(1/y-a^2)/s}$。有 $|g'(y_0)|\le C/N$。选择 $\lambda$ 为 $-g''(y_0)/(2 t'(y_0)^2)$ 在 $a\to0,T\to1,N\to\infty$ 的极限，正且有限。固定一个充分小 $\rho>0$，取 $I$ 在 $|T-1|<\rho$ 内。对所有充分大 $n$，在 $|y-y_0|\le\rho$，
$$
    |g(y)-g(y_0)+\lambda(t(y)-T)^2|\le C(\rho^3+\rho/N).
$$
这是三次 Taylor 余项的一致界，二次系数偏差为 $O(\rho+a^2+1/N)$。

在该盘对
$$
          \frac{\sqrt{\lambda N/\pi}\, e^{-\lambda N(t(y)-T)^2}}
                         {E_N(y)\, W_j(t(y))}
$$
取 Taylor 多项式 $P_*$ 到次数 $k=\lfloor c_2\rho^2 N\rfloor$。函数模至多 $C\sqrt N e^{C\rho^3 N}$。取 $P(y)=x_0^{-n}(y/y_0)^{m_0}P_*(y)$。其次数与系数代价符合上节限制，因为 $-n\log x_0=O(N)$。在 $|y-y_0|\le\rho/2$，Taylor 尾连同两次导数均由 $C_\rho\operatorname{poly}(N)e^{C\rho^3 N}2^{-k}$ 上盖。实轴上 $E_N$ 及其在此段的两次导数只有多项式代价。先取固定的小 $c_2$，再取 $\rho$ 充分小，得到正的指数增益。

给出其余区域的尾部核对。在 $0<y<a^{-2}$ 的实轴，令 $l=|y-y_0|$，有
$$
         g(y)-g(y_0)\le C/N-c_3\min(l^2,l).
$$
在 $y_0$ 附近用 $g''$ 的一致负上界，其外用凹性和两侧固定斜率即可。$P_*$ 及两次导数在 $l\ge\rho/2$ 上至多
$$
        C_\rho\operatorname{poly}(N)\exp(C\rho^3 N)
                                    \max(1,(l/\rho)^k).
$$
因 $\rho^2\log^+(l/\rho)\le C\min(l^2,l)$，可预先取 $c_2$ 足够小，再取 $\rho$ 小，使这些代价由 $E_N^{1/2}$ 支付，剩余 $e^{-c_\rho N}$。另半份 $E_N^{1/2}$ 支付积分端点。具体在 $t>0$，$(\log x)'$ 与 $(\log y)'$ 的模为 $O(1/t)$，二阶为 $O(1/t^2)$，$y\le a^{-2}$。故两次 $t$ 微分至多多付 $\operatorname{poly}(n)(1+t^{-2})$ 乘 $W_j(t)$ 的包络。$t\ge1$ 时 $W_j(t)\le C t^{2d-j-3}$ 可积。在零端可用 $E_N^{1/2}\le C x^3\le C(t/a)^6$，第一项由最大化 $x^{n/2-3} y^{m_0/2}$ 得到，极大点对 $y_0$ 仅变动 $O(1/N)$。所以外区的 $W^{2,1}$ 代价仍有指数小上盖。延拓为负半轴零时无边界原子，因为 $x^n$ 在零端有 $2n$ 阶零点。Gaussian 在该外区及负半轴的两次导数也指数小，得 (4)。

## 恢复小菱形误差

对两个边值 $D,D'$，时间测试 $\varphi$ 的配对模至多 $C\|B\|\|\varphi\|_{W^{2,1}}$。这是因为 Fourier 变换受 $C(1+E)^{-2}\|\varphi\|_{W^{2,1}}$ 上盖，而轴点波在该衰减后有有限范数。于是由 (3)–(4) 两支相加，得到 $D$ 与同一平移 Gaussian 配对的模至多 $C e^{-c_1 N}\|B\|$，允许略减 $c_1$。

令 $k_N$ 为该中心零 Gaussian 在 Fourier 端乘以光滑实偶截断 $\chi(E/N)$，$\chi=1$ 于 $[-1/2,1/2]$，支于 $[-1,1]$。截去部分在任意固定 Schwartz 半范数下均指数小，因为 Fourier 因子为 $e^{-E^2/(4\lambda N)}$。于是 $w_N=\xi_{k_N}$ 满足[小菱形误差稿](flat.md#准则)的频带及近似单位要求。按 $D$ 的定义，这正给出该稿 (1)，$t\in I$。将所试菱形缩小一半，沿实时间作任意窄的近似单位，因上界不含磨光代价，可回到全部有界 $B$。

最后 $r_N=r a_N/2$ 与 $N$ 满足
$$
                  N\ge r_N^{-\gamma}
                   \quad\text{对任意固定 }1<\gamma<2b/(1-b)
$$
于充分大 $n$。这里正用了 $b>1/3$。适用[小菱形误差传播](flat.md)即得结论。

尚未从磁格模型证明 (1)。若该输入失败，本页亦不给联合尺度流的慢漂移控制。
