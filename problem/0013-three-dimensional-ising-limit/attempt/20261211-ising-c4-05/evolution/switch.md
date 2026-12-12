# 正法向半轴上的两次 Mellin 切换

**ising-05 子研究，Lacia 的独立分析引理。** 检查[半轴窗 (1)–(6)](hardy.md)所用的支撑和角频。此处 $F$ 是标量时空 Schwartz 测试，$\widehat F$ 按单位 Fourier 变换归一，以 $-iAu-iGv+iKy$ 反演。结论只在 Lebesgue 测试空间，尚未给出作用在窄角源上以后的反向估计。

## 同时保留三个频率

令 $s=K^2-2AG$。用 $\tau,\sigma\in\{+1,-1\}$ 分别标记 $A$ 和 $s$ 的符号。在同一空间 $\mathcal L=L^2(dx\,dt\,dK)$ 写四个等距块
$$
  F_{\tau,\sigma}(x,t,K)=
      \frac{e^{t/2}}{\sqrt2}\,
       \widehat F\left(\tau e^x,\frac{K^2-\sigma e^t}{2\tau e^x},K\right).
$$
这里 $x=\log |A|,\ t=\log |s|$。体积元是 $e^t dx\,dt\,dK/2$，故四块范数平方之和即为 $\|F\|_2^2$。设
$$
   \mathcal B=i\partial_x,\qquad \mathcal D=i\partial_t,\qquad
   \Pi=\mathbf1_{i\partial_K<0},\qquad
   J=\mathbf1_{\{K^2<e^t\}},\qquad
   p(\mathcal B)=(1+e^{-2\pi\mathcal B})^{-1/2}.
$$
前三者强对易，$J$ 只与 $\mathcal B$ 强对易。角变换在 $A>0$ 时将 $K$ 换成 $K-\theta A$，所以 $\Pi$ 是负角频投影。$\mathcal B$ 作用于转移幅，$\mathcal D$ 保留 $A,K$，对类时块是对数质量平方的谱导数。

**切换式。** 若 $F$ 支在 $u\ge0$，写 $W=\mathbf1_{\{v<0\}}F$，则
$$
 \boxed{\quad
 F_{+,+}=J\big(W_{+,+}-e^{-\pi\mathcal B}W_{-,+}\big)
                       -i\, e^{\pi\mathcal D}F_{+,-}.
 \quad}                                                           \tag{1}
$$
右侧在每个有界 $\mathcal B$ 带成立，$J$ 在括号之外。特别有
$$
 \boxed{\quad
 \left\|(1+e^{-2\pi\mathcal B}+e^{2\pi\mathcal D})^{-1/2}
                                       \Pi F_{+,+}\right\|^2
 \le \|J W_{+,+}\|^2+\|J W_{-,+}\|^2+\|\Pi F_{+,-}\|^2 .
 \quad}                                                           \tag{2}
$$
若 $\Pi F_{+,-}=0$，则加强为
$$
 \boxed{\quad
         \|p(\mathcal B)\Pi F_{+,+}\|
                          \le\|\mathbf1_{v<0}F\| .
 \quad}                                                           \tag{3}
$$
在 $W=0$ 且 $\Pi F_{+,-}=0$ 时连 $\Pi F_{+,+}$ 本身也为零。

## 从升能类时块延拓

对 $x$ 作单位变换，用 $e^{i\nu x}$，此时 $\mathcal B=\nu$。固定实 $\nu$ 和 $K$。对 $\Im z<0$ 定义
$$
   M_\nu(z,K)=
    \frac1{\sqrt{2\pi}}\int_0^\infty
          \left(\frac{K^2-z}{2G}\right)^{i\nu}
                 \widehat F\left(\frac{K^2-z}{2G},G,K\right)
                                                     \frac{dG}{G}.
                                                                    \tag{4}
$$
幂在上半面用主支。因 $u\ge0$，$\widehat F(A,G,K)$ 在 $A$ 的闭上半面有任意固定阶的快速下降，由分部积分，边界无项。只把 $G,K$ 取实。故 (4) 全纯，对 $\nu$ 在任意紧段有上盖
$$
 |M_\nu(z,K)|
  \le C_j(1+|K|)^{-j}
       (1+|K^2-z|)^{-j}
        \left(1+\log^+\frac1{|K^2-z|}\right).                       \tag{5}
$$
确实取 $l=|K^2-z|$，只需积分 $(1+G+l/G)^{-m}dG/G$。$l\ge1$ 时按 $\sqrt l$ 两侧求幂积分，$l<1$ 时只有 $l<G<1$ 的对数长度。两个实边界值在 $z\ne K^2$ 时也由支配收敛得到。

在 $0<\Im w<\pi$ 上令
$$
             L_\nu(w,K)=\frac{e^{w/2}}{\sqrt2}M_\nu(-e^w,K).
$$
其水平线关于 $(\Re w,K)$ 的二次范数有共同上盖，且到两边界二次连续。事实上 (5) 中 $|K^2+e^{t+i\theta}|\ge |K^2-e^t|$，放入平方积分后 $e^t dt=d(e^t)$，对数平方局部可积，$K$ 的尾用任意固定大 $j$。故在紧 $\nu$ 带的直积分中，顶边等于 $e^{\pi\mathcal D}$ 作用在底边。可对 $t$ 先作 Fourier 变换，Cauchy–Riemann 方程给每个紧频段的常系数一阶方程，再用两端二次极限得域及等式。

底边由 $A=(K^2+e^t)/(2G)>0$ 正好是 $F_{+,-}$ 的 $x$ 变换。顶边在 $K^2>e^t$ 是 $i$ 乘 $F_{+,+}$ 的 $x$ 变换，在 $K^2<e^t$ 是 $i e^{-\pi\nu}$ 乘 $F_{-,+}$ 的 $x$ 变换。后一处因 $A$ 从上半面趋于负实轴。于是
$$
    -i e^{\pi\mathcal D} F_{+,-}
          =(1-J)F_{+,+}+J e^{-\pi\mathcal B}F_{-,+} .             \tag{6}
$$
此式尚未切 $v$。从 (4) 看到，在 $s>0$ 的整个 $K$ 轴上延拓所得的量并非处处用物理 $A>0$ 的幅。

## 只剩负纵坐标

令 $V=F-W$，则 $u,v$ 均非负。给定 $l=(e^t-K^2)/2>0$，在上半面把
$$
               A^{i\nu}\widehat V(A,-l/A,K)\,\frac{dA}A
$$
的积分从正实轴转至负实轴。因 $-l/A$ 仍在上半面，可同时使用两个半轴支撑。无穷大弧由 $A$ 的快降消去，原点小弧用 $G=-l/A$ 的一次衰减。后者即使在 $v=0$ 有硬切也成立，对 $v$ 分部一次支付边界值即可。$A^{i\nu}$ 始终有界，允许常数依赖 $\nu$。负轴从零向外读，得到
$$
                   J V_{+,+}=J e^{-\pi\mathcal B} V_{-,+}.
$$
此处 $x$ 积分对几乎每个 $(t,K)$ 绝对收敛，由上面的大小弧同一上盖即可。对 $W$ 也有相同的实轴可积性。代回 (6) 即得 (1)。

最后对 (1) 先取 $\Pi$，在共同的 $\mathcal B,\mathcal D$ 谱上，将三份数据
$\Pi J W_{+,+},\Pi J W_{-,+},\Pi F_{+,-}$
乘以行向量 $(1,-e^{-\pi\nu},-i e^{\pi\mathcal D})$。用行向量的长度归一，按 Cauchy 即得 (2)，同时可穷尽 $\mathcal B$ 紧带。最后一份消失时改用二分量的行向量，得 (3)。证明中从未把 $J$ 送过 $\Pi$ 或 $\mathcal D$。

## 对测试的限制

[半轴窗 (4)](hardy.md)对升能类时部分用逐轨道的准确消去。该页 (2) 的标量转移幅本身满足 $\Pi F_{+,-}=0$。依 (3)，完全压低整窗的负纵坐标尾时，其类空幅在同一模权和负角频内也会被压低。若想保留强信号，一条可能的方向是利用 (2) 里很小但非零的类时部分的高正 $\mathcal D$ 分量。这里没有给这种分量作用于源后的上盖。

另有一种更直接的限制。设 $f(K,z)$ 在实 $K$、$\Im z<0$ 时为 $z$ 的有界全纯函数，具有共同常数及实边界连续性。若每个实 $z<0$ 时 $f(\cdot,z)$ 为 $K$ 下半面的有界 Hardy 边值，则所有实 $z$ 也无负角频。确实配任意 Fourier 支在禁侧紧段的 Schwartz 测试，得到关于 $z$ 的有界全纯函数，在负实轴取零，边界唯一性给恒零。故直接以只含 $K,s$ 的这种相位消去 $\mathcal B$ 漂移，也会把需要的角频一并消去。
