# 四点去掉有限枚低壳后越过两对相反权

沿用[斜反射](tilted.md)及[全部低质量 (1)](discrete.md)。取同一径向非负非零光滑紧支磁窗 $f$ 的四个平移，记其**正号约定**的四阶累积量为 $U_4(\mathbf x)$。下文的正号约定指直接使用 $\kappa_4$，未给它符号。$p_i\in\mathbb C^3,\sum_i p_i=0$。用
$$
       D(t)=\prod_{\mu<\Lambda,\ {\rm 单磁}}(\mu^2-t),
       \qquad P(t)=\prod_{\nu<\Lambda,\ {\rm 全空间非真空}}(\nu^2-t).
$$
每种质量只取一次。$m<\Lambda<2m$。在四个中心上取实际微分
$$
        W=\prod_i D(\Delta_i)\,
                    \prod_{j=2}^4 P((\nabla_1+\nabla_j)^2)\ U_4 .
 \tag{1}
$$
每个二二分组取一次即可。$\mathcal W$ 表在 $x_4=0$ 后、以 $\exp(\sum p_i\cdot x_i)$ 为权的变换。以下专用相反两对
$$
 \begin{aligned}
      p_1&=m(c n+s e),\qquad p_2=m(c n-s e),\\
      p_3&=-p_1,\qquad p_4=-p_2,\qquad
          c=\cos\theta,\quad s=\sin\theta,\quad
           |n|=|e|=1,\quad e\perp n .
 \end{aligned}                                                     \tag{2}
$$
本页 $s$ 只为几何变量。固定 $\theta_0>0$，取 $\theta_0\le\theta\le\arcsin(3/5)$。则可取 $\Lambda$ 充分靠近 $2m$，使 $\mathcal W$ 的绝对收敛域包含 (2) 的**共同复邻域**，以及它与零的凸包上的邻域。初始小动量管中的原变换 $\mathcal U_4$ 因而有亚纯延拓
$$
             \boxed{\quad
             \mathcal U_4(\mathbf p)=
             \frac{\mathcal W(\mathbf p)}
                  {\prod_i D(p_i^2)\prod_{j=2}^4 P((p_1+p_j)^2)} .
                      \quad}
 \tag{3}
$$
$\theta_0$ 可任意小，但不包含零。这个结论不需要大范围的散射穿越假设。

## 沿任一轴的分组估计

取任意单位时间轴，沿其投影排序四中心，记前中后三间隙为 $a,b,d$，前两枚横距为 $u$，后两枚为 $v$。将 (1) 中与该二二分组对应的一枚 $P$ 留出，其余两枚扩大为作用在各个测试上的有限个微分乘积。这些微分仍保留每份外 $D$。若选取的是互补二元组，总平移不变性使算子完全相同。固定切口宽度 $\tau$ 足够大。

当 $b>2\tau+1$，先把同侧两个去壳窗的乘积减期望，两端得到[斜反射稿](tilted.md)的 $\Psi_1,\Psi_2$。对这份配对再作用所留 $P$，等于
$$
      \langle\Psi_1,
           e^{-(b-2\tau)H} U(z) P(H^2-|\mathbf P|^2)\Psi_2\rangle ,
 \tag{4}
$$
$U(z)$ 为横移。确实微分同时移动整对，在两对间隔足够大的开集内只作用于总时间和总空间平移，联合谱条件给 $|\mathbf P|\le H$，多项式由一单位的时间间隙吸收。另须扣的两种交叉配对可直接对两点核求导，合计至多 $C e^{-\Lambda(a+2b+d)}$。这个交叉项不能只按直径去估。

(4) 的非真空能量低于 $\Lambda$ 的部分为零，因为其质量亦低于 $\Lambda$。用全范数上盖即得 $C e^{-\Lambda(a+b+d)}$。若 $b\le2\tau+1$，把所有微分摊回各窗，[四窗 (2)](tilted.md)及三个配对均给同样估计，常数吸收有界 $b$。以直径为轴得
$$
                      |W(\mathbf x)|\le C e^{-\Lambda\,\mathrm{diam}(\mathbf x)} .
 \tag{5}
$$
同理只减均值、不去任何壳，给 $U_4$ 在初始管的绝对积分。上述上盖对任意固定阶位置导数仍成立。

再取 $\Lambda$ 足够大使 $3m<2\Lambda$。对 (4) 中 $H\ge3m$ 的部分可用 $C e^{-\Lambda(a+d)-3mb}$。将 $[\Lambda,3m]$ 分成若干小区间 $[\lambda_-,\lambda_+]$，任一该段的配对绝对值至多
$$
       C\exp\{-\lambda_- b-\tfrac12\lambda_+(a+d)
                                      -b_\Lambda(\lambda_+)(u+v)\} .
 \tag{6}
$$
这是对两端分别使用[斜反射 (1)](tilted.md)。上盖不需对此带再作任何离散性假设。

## 直径取等的全部形状

归一 $\operatorname{diam}(\mathbf x)=1$，移 $x_4$ 至零。所有这种图形构成紧集。由相反两对，
$$
          \sum_i p_i\cdot x_i
              =p_1\cdot(x_1-x_3)+p_2\cdot(x_2-x_4)\le2m .
$$
若取等，则 $x_1-x_3=c n+s e$，$x_2-x_4=c n-s e$。令 $w$ 为这两条有向直径的中点差，则 $|w\pm c n|\le1$，故 $\alpha=|w\cdot n|\le1-c$。沿 $n$ 排序必以前两枚同号时间权作一组，另两枚为一组（整体反序无影响）。实际几何间隙满足
$$
            a=d=\alpha,\quad b=c-\alpha\ge2c-1\ge3/5,\qquad
            u+v=|w_\perp+s e|+|w_\perp-s e|\ge2s .
$$
在这里把估计各指数除以未归一的直径，考察直径趋无穷。交叉项的指数至少 $2\Lambda c$，$H\ge3m$ 项至少 $3mc$，均严格大于 $2m$。对 (6) 先看 $\Lambda=2m$、$[\lambda_-,\lambda_+]$ 宽度为零的数值极限，其指数至少
$$
                   \lambda c+2s b_{2m}(\lambda)
                          \qquad(2m\le\lambda\le3m).
$$
这是严格递增的，因 $2b'_{2m}(\lambda)=-\sqrt{(4m/\lambda)^{2/3}-1}>-1$，且 $c>s$。在 $\lambda=2m$ 时严格大于 $2m$，等价于
$$
                    \tan(\theta/2)<2(1-2^{-2/3})^{3/2}.
$$
左侧至多 $1/3$，右侧大于 $1/3$。由 $\theta\ge\theta_0$，该增益有统一正下界。

## 返回可用的有限截断

故在上述所有取等形状的一个共同邻域，当 $\Lambda$ 充分接近 $2m$ 但严格小于它、(6) 的能量分档充分细时，各指数仍严格大于 $2m$，并保持 $b$ 是直径的正比例。排序的内部先后交换不影响上盖。先取这个邻域，再对其紧补集使用原来的权差，得到 $\sum p_i\cdot x_i\le2m-\eta$。可使 $\Lambda>2m-\eta/2$，故 (5) 在补集也有严格余量。所有常数可以在选好最后的 $\Lambda$ 后固定，只用有限个质量和有限次微分。从而变换有共同绝对收敛复邻域，初始处的微分变换恒等式给 (3)。可乘任意固定阶的相对位置幂，故沿管内取所需参数导数亦成立。
