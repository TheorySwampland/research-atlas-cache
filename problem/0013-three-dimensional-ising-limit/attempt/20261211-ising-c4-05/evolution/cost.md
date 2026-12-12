# 一段压低模长的精确相位代价

**ising-05 子研究，Lacia 的分析引理。** 对[半轴窗 (1)–(5)](hardy.md)计算。下面只断言标量幅的相位导数，不把导数直接当作向量的谱支撑。

## 两个导数

沿用该页的 $c,L,d,K_0$ 和 $A,G,K,s$。设 $A>0,\ s>L^2,\ K\notin[K_0,L]$。这是能产生负角频且 $v>0$ 的区域。取 $r,t>0$，记
$$
        \Lambda(K)=\frac1{K-L}-\frac1{K-K_0}
            =\frac1{c(K-L)(K-K_0)}>0 .
$$
用下半面有界全纯函数 $g$，其模至多一，实轴上在 $(K_0,L)$ 处至多 $e^{-D}$，$D\ge0$。设 $g$ 在所测 $K$ 的邻域至边界一阶连续且 $|g(K)|=1$。考察
$$
            e^{irt\Phi(A,G,K)}g(K).
$$
沿**保持 $A,s$ 的角轨道** $K\mapsto K-\theta A$ 取相位一阶导数，记为 $n_*$。沿**保持 $K,s$ 的推进轨道** $A\mapsto e^{-\tau} A,\ G\mapsto e^\tau G$ 取相位一阶导数，记为 $b_*$。这两个变量为转移幅上的相位变化率，与物理光动量 $b$ 不同。则
$$
 \boxed{\qquad
    -\frac{n_*}{A}
          \le \Lambda(K)\left(-b_*-\frac D\pi
                     -\frac{rt}{A}(cL^2+d)\right),\qquad
             cL^2+d\ge0 .
    \qquad}                                                        \tag{1}
$$
因此若 $n_*<0$，必有 $\pi(-b_*)>D$。即使把压低模长的区间只取为产生反侧尾的有界区间，结果仍然成立。对相位变化率按 $e^{-\pi b_*}$ 记价时，这一项必超过 $e^D$。

## 计算

在下半面 $z=x-iy,\ y>0$，区间的调和测度为
$$
       \omega(z)=\frac1\pi\int_{K_0}^L\frac{y\,du}{(x-u)^2+y^2}.
$$
两常数估计给 $\log|g(z)|\le-D\omega(z)$。也可直接以无零点函数
$$
       O(z)=\exp\!\left[-\frac{iD}{\pi}
                      \log\frac{z-L}{z-K_0}\right]
$$
相除，取下半面的对数支使虚部在 $(-\pi,0)$。$|O|=e^{-D\omega}$，$1/O$ 有界，$g/O$ 的边界模几乎处处至多一，由有界全纯函数的 Poisson 上盖即可。在所测 $K$ 处用边界值和 Cauchy–Riemann 方程，
$$
     \partial_K\arg g(K)
       =\lim_{y\downarrow0}\frac{\log|g(K-iy)|}{y}
                       \le-\frac D\pi\Lambda(K).                    \tag{2}
$$
此处容易误用上半面符号。

另一方面，按 (1) 所规定的两条轨道，
$$
  \begin{aligned}
      -n_*/A&=rt\,\partial_K\Phi|_{A,s}+\partial_K\arg g(K),
        & b_*&=rt\Phi ,\\
       \partial_K\Phi|_{A,s}
         &=\frac{s-L^2}{A(K-L)^2},
        &-\Phi&=\frac{\partial_K\Phi|_{A,s}}{\Lambda(K)}
                                      +\frac{cL^2+d}{A}.
  \end{aligned}                                                     \tag{3}
$$
由于 $P(K)\ge0$ 对所有 $K$ 成立，$d\ge1/(4c)-L$，故
$cL^2+d\ge c(L-1/(2c))^2$。合 (2)、(3) 即 (1)。

常数在这个解析引理内准确。取 $L=1/(2c),\ d=-L/2$ 并取 $g=O$，(2) 和 (1) 均为等号，$P(K)=c(K+L)^2$。这个极端函数本身没有[半轴窗](hardy.md)所要求的平坦性与无穷远衰减。若只求在固定 $K$ 处的逼近，可在下半面另乘外函数，边界对数模在该点的一邻域为零，在两端附近取 $-\epsilon|x-l|^{-\beta}$，在远处取 $-\epsilon(1+|x|)^\beta$，$0<\beta<1$，用光滑非负分割接合。相应 (2) 的额外费用是该负对数模对 $dx/(\pi(x-K)^2)$ 的积分，为 $O(\epsilon)$。这里只需其边界模和相位导数的逼近。

## 应用范围

(1) 针对一个固定 $t$ 和一个标量 $g$。若 $H(A)$ 在测点也取上半面有界全纯函数的最大边界模一，按上半面版 (2) 有 $\partial_A\arg H\ge0$，故在 $b_*$ 上只多出非正量 $-A\partial_A\arg H$。若需以 $H$ 在另一实区间上的模衰减换取局域性，还会付额外相位代价。

[半轴窗 (3)](hardy.md)能否排除角逃逸仍待研究。尚未考察积分后的相消、测试之间的组合、未取到最大边界模的点，或由整面二次上盖得到的增益。特别从 (1) 尚不能推出 Hilbert 范数之间的反向不等式。
