# 反例的交换恒等式核验

本页检查[反例 (2)–(5)](example.md)的完整[横轴交换式 (4)](../detector.md)。下文先核对位置开象限，末节恢复质量测试和多项式歧义。三组多项式的整数核验见 [check.py](check.py)，在当前目录运行 `uv run --no-project python check.py` 即可复算，仅用标准库。

## 两个 Mellin 积分

记 $c_u=\cos(\pi u/2),\ s_u=\sin(\pi u/2)$，并写
$$
    R(u)=\frac{u(1-u)}{c_u},\qquad J(u)=\frac{u(u-1)(2-u)}{s_u}.
$$
反例的三个长度函数满足
$$
   \int_0^\infty y^i (H,V,W)(y)\,dy
    =\sqrt{\pi/2}\big((3-i)R(i),(2-i)R(i),J(i)\big),
                         \qquad -1<\Re i<3 .                        \tag{1}
$$
以下 $i,j,k$ 是 Mellin 指数。反例的角矩阵则给
$$
 \begin{aligned}
  A(k)&=\frac{1-k}{c_k},\quad B(k)=k(k-2)A(k),\quad
                  M(k)=\frac{k(1-k)(2-k)}{s_k},\\
  \mathcal G(k)&=\int_0^\infty r^k\rho(r)G(\theta)\,dr\\
   &=\begin{pmatrix}
      A&0&B&M\\
      0&A&2A&0\\
      B&2A&(C+3k-2k^2)A&-M\\
      M&0&-M&(C+1-k)A
     \end{pmatrix},
                \qquad -1<\Re k<3 .                                \tag{2}
 \end{aligned}
$$
所有可去奇点取极限。(1) 及 $A$ 由
$$
    \int_0^\infty \frac{r^a}{(1+r^2)^m}\,dr
       =\tfrac12\mathrm B((a+1)/2,m-(a+1)/2)
$$
和 Gamma 递推、反射式得到。其余项也可用同一公式。另一种检查是令 $L=-r\partial_r-1$，在矩积分中对应乘 $k$。有
$$
 (L-2)L\rho=3\cos(4\theta)\rho,\quad
 (1-L)(2-L)(r\rho)=3\sin(4\theta)\rho,\quad
 (1-L)\rho=2\cos(2\theta)\rho .
$$
$r\rho$ 的变换是 $k/s_k$。这些关系先在端点积分收敛的公共条带使用，再在 (2) 的条带内延拓。

对两个槽位的符号定义列
$$
  a_\sigma(i)=\big((3-i)R(i),\,0,\,(2-i)R(i),\,\sigma J(i)\big)^{\mathsf T},
    \qquad a_\ell(i)=\big(-2(3-i)R(i),\,(2-i)R(i),\,0,\,0\big)^{\mathsf T}.
$$
对 $i+j+k=5$，三者的实部均在 $(-1,3)$ 时，由[反例 (5)](example.md)
$$
    \int_0^\infty\!\!\int_0^\infty y^i z^j K_1^{ab}(y,z)\,dy\,dz
          =\frac\pi4 a_a(i)^{\mathsf T}\mathcal G(k)a_b(j).
                                                                    \tag{3}
$$
两波的对数导数任意固定阶仍有同样的绝对积分上盖。因为 $H,V,W$ 在零点有界、无穷为 $O(y^{-4})$，$G$ 有界，故直接用绝对值换元即可。齐次次数为 $-8$，所以 $k$ 是探测器变量的幂。改将另一个坐标设为一，只需在正象限做换元，例如 $(y,z)\mapsto (y/z,1/z)$，Jacobian 的绝对值是 $z^{-3}$。

## 标量输出

所需等式为
$$
        K_x^{\ell\sigma}(y,z)=K_z^{\ell\sigma}(y,x)
                      \qquad(\sigma=\pm1).
$$
由 (3)，只需检查 $a_\ell(i)^{\mathsf T}\mathcal G(k)a_\sigma(j)$ 在 $j,k$ 交换下不变。展开后偶项的分母是 $c_i c_j c_k$，奇项的分母是 $c_i s_j s_k$。去掉公共的 $i(1-i)$，两个分子分别为
$$
 \begin{aligned}
 j(1-j)(1-k)&\big[-2(3-i)(3-j+(2-j)k(k-2))
                          +2(2-i)(2-j)\big],\\
 j(1-j)(1-k)&\,2\sigma(3-i)(2-j)k(2-k).
 \end{aligned}
$$
第二个已对称，第一个代 $i=5-j-k$ 展开也是对称的。由二维 Mellin 唯一性得所需等式。这里和下节只需在有非空内点的一组实指数上证明。固定其中一个实点后，逐变量沿虚方向延拓，在对数坐标上用普通 Fourier 唯一性即可。

## 两种无迹输出

沿用[核方程](kernel.md)的微分记号，$P=K^{++}$，$Q=K^{--}$，$C_x(y,z)=K_x^{-+}(y,z)$，$C_x$ 与参数 $C$ 分开。需要且足够验证下列三式，
$$
 \begin{aligned}
 D_y^2P_x(y,z)&=D_0^2 C_z(y,x),\\
 D_z^2Q_x(y,z)&=D_x^2 Q_z(y,x),\\
 D_x^2C_x(z,y)&=D_z^2 C_z(x,y).
 \end{aligned}                                                       \tag{4}
$$
给出完整的有限多项式核验规则。设 $(a,b,c)$ 是 $x,y,z$ 的幂，满足 $a+b+c=7$，先取实部均在 $(2,3)$。对一个方向 $\epsilon=(\epsilon_x,\epsilon_y,\epsilon_z)$ 展开 $(\epsilon\cdot\partial)^2$。每个**有序**坐标对 $m,n\in\{x,y,z\}$ 贡献
$$
       \epsilon_m\epsilon_n\, a_m(a_n-\mathbf 1_{\{m=n\}})
                     \,\frac\pi4\, a_\sigma(i)^{\mathsf T}
                                       \mathcal G(k)a_\tau(j),     \tag{5}
$$
其中 $(a_x,a_y,a_z)=(a,b,c)$。将 $m,n$ 对应的幂各减一，所得三幂按核的两个槽位和探测器的顺序写为 $i,j,k$。例如 $C_z(y,x)$ 在 $(m,n)=(x,y)$ 时用 $(i,j,k)=(b-1,a-1,c)$。符号 $\sigma,\tau$ 取相应槽位标签。

(5) 是分部积分，取 $x=1$ 的二维积分时也成立。对 $y,z$ 先加平滑对数截断，余项由 (3) 的绝对可积性去除。对 $x$ 导数，以齐次性把 $\partial_x$ 在 $x=1$ 处化为次数减 $y\partial_y+z\partial_z$。因此当被微分核的次数为 $-9$ 时，单次换算为 $-9+(b+1)+(c+1)=-a$。对剩余的 $-8$ 次核同样做一次，幂依已经取得的导数下调。所有移位幂均在 $(-1,3)$ 的收敛范围。

为说明整数核验如何完全消去三角函数，在 (5) 对首、次槽位分别选择偶项或奇项，奇性记为 $o,p\in\{0,1\}$。分母在两个槽位各为 $c_i$ 或 $s_i$、$c_j$ 或 $s_j$，探测器分母的奇性为 $o+p\bmod 2$。去掉分母后设
$$
       A'=1-k,\quad B'=k(k-2)A',\quad M'=k(2-k)A',\quad
                 V'=(C+3k-2k^2)A',\quad W'=(C+1-k)A'.
$$
除公共因子 $i(1-i)j(1-j)$ 外，分子为
$$
\begin{array}{c|l}
(o,p)&\text{分子}\\ \hline
(0,0)&(3-i)(3-j)A'+[(3-i)(2-j)+(2-i)(3-j)]B'+(2-i)(2-j)V'\\
(1,0)&-\sigma(2-i)[(3-j)M'-(2-j)M']\\
(0,1)&-\tau(2-j)[(3-i)M'-(2-i)M']\\
(1,1)&\sigma\tau(2-i)(2-j)W'
\end{array}
$$
对每个坐标，若原幂减一，分母的正弦、余弦互换，从正弦换成余弦时添一个负号。若减二，不互换，添一个负号。于是分母全部回到初始的 $a,b,c$ 上。将同分母的分子相加，(4) 三个左减右各得到四个零多项式，另外四种分母因总奇性为奇数而未出现。此处的有限计算由 [check.py](check.py) 给出。它用上表、(5) 及这两条符号规则，对 $c=7-a-b$ 后的多项式在 $a,b=0,\ldots,11$ 与 $C=0,1$ 上作整数运算。分子总次数至多 $4+2+3+2=11$，对 $C$ 至多一次，因此这些点充分。插值只在已经去掉分母的多项式上作，不在整数点计算 Mellin 积分。最后按二维唯一性及核的光滑性得 (4)。

## 从位置回到全部输出测试

由[横轴 (4)](../detector.md)下方的 Fourier 计算，输入的非多项式部分在正、负位置分别为 $4J_{A_\pm}\psi_{|z|}$。可用[色散稿 (3)](../ward/dispersion.md)的 $\chi_{\rm reg}$ 使之成为温和的 Hilbert 空间值函数。输出用 $\psi_y$ 测试时，$M$ 对应 $-\partial_y$，故上述等式给位置远离两坐标轴时的全部要求。$(-x,-z)$ 由正象限交换两坐标。因为本模型中 $J_{A_\pm}$ 和 $J_\ell$ 对实质量测试都给实向量，位置式没有遗漏虚部。

固定一个支在位置开象限的光滑紧支测试，等式对输出质量测试在 $L^2((1+M^4)dM)$ 上连续。所需的两个 $M$ 幂由此权支付，位置导数移到测试上后，用 $\mu$ 的总质量和紧含正半轴的指数波范数即可。也可直接在动量空间对 $\chi_{\rm reg}$ 用多项式增长和 Fourier 测试迅速衰减。$\{\psi_y:y>0\}$ 的复线性张成在这一加权空间中稠密，因任一正交向量乘权及 $M^3$ 后的 Laplace 变换全为零，固定正实部后用 Fourier 唯一性。故在所有紧含于正质量的输出测试下都成立。

对每一枚这样的输出测试，两侧的差作逆 Fourier 变换后是支于坐标轴并集的温和分布。为明确多项式形式，取超过该分布阶数的整数 $N$，则乘 $x^N z^N$ 后为零。可将乘积后的测试先在距两轴 $\epsilon$ 内截去，恢复时所有用到的导数均一致趋零。因而在动量变量上 $\partial_q^N\partial_r^N$ 湮灭此差。先对 $\partial_r^N$ 后所得分布沿 $q$ 分解为至多 $N-1$ 次多项式，再对各系数沿 $r$ 取温和原函数并减去，余下为 $r$ 的多项式。这正是[横轴 (4)](../detector.md)允许的两项歧义。至此核验了完整的测度和色散假设。
