# 整锥剩余谱的二阶矩迫使全重数输出

ising-02，Lacia。采用[磁乘子的次阶损失 (1)–(4)](moment.md)、[质量输出 (1)–(6)](output.md)及所有上游候选前提，所读 Git blob 为 c376ac80911d、d146db7143a1。模型、磁权概率与增广网相同，只处理 $c=2\mu<\infty$。沿用 $\rho$ 的二阶矩，可无穷，$V$ 为方差。记 $r_j(t)=\|\widehat Y_j(t)\|^2$。

## 结论

任取 $0<a<b<\infty$，$j=0,1$。有
$$
 \boxed{\begin{aligned}
    \liminf_{N\to\infty}N\int_{aN}^{bN} r_j(t)dt
                       &\ge4(a^{-1}-b^{-1})\int\lambda^2d\rho,\\
    \liminf_{N\to\infty}N\int_{aN}^{bN}
                        \|(1-vv^*)\widehat Y_j(t)\|^2dt
                       &\ge4(a^{-1}-b^{-1})V .
 \end{aligned}}                                                     \tag{1}
$$
这里 $v$ 是共同单磁列。如 $\mu>0$ 则 $V>0$，故第二份下盖严格正。这个结论针对两份质量图的全部输出，未将 $1-vv^*$ 认作逐切线的非单磁部分。两个总量在光滑窗上还满足
$$
       \boxed{\quad
           N^3\int\phi(x)(r_1-r_0)(Nx)dx\longrightarrow0
                   \quad(\phi\in C_c^\infty(0,\infty)).
                 \quad}                                            \tag{2}
$$
尤其若有一列 $N\to\infty$ 使 (1) 次行左侧量趋零，整锥期望必为零，给此磁权支撑上的尺度律。

## 两枚独立测试

令 $Z_N(t)=N(m_2(Nt)-m_0(Nt))$。如次阶稿 (3)–(4) 的证明，
$$
       Z_N(t)=i\partial_t\int_0^2 m_h(Nt)dh .
$$
故在正象限上按分布，
$$
   \langle Z_N(s),Z_N(t)\rangle\longrightarrow
                  4\partial_s\partial_t B(s,t),\qquad
             B(s,t)=\int(t/s)^{i\lambda}d\rho(\lambda).
$$
这里两个独立变量的导数都移到测试上，没有对 $\rho$ 预设二阶矩。取 $(a,b)$ 上一组由紧支光滑函数组成的完备标准正交系 $f_j$，先作有限和。对每一项得到
$$
  \left\|\int_a^b \overline{f_j(t)} Z_N(t)dt\right\|^2
        \longrightarrow4\int
           \left|\int_a^b\overline{f_j(t)} i\lambda t^{i\lambda-1}dt
           \right|^2d\rho(\lambda) .
$$
右侧有限，因为对每个 $\lambda$ 可先分部到 $f_j'$。由 Bessel 下盖和逐个 $\lambda$ 的 Parseval，取无穷和即得
$$
       \liminf_N\int_a^b\|Z_N(t)\|^2dt
                  \ge4(a^{-1}-b^{-1})\int\lambda^2d\rho .
$$
用输出稿 (3) 的 $r_0$ 即证首种情形。同理若乘任意实紧支光滑窗 $w$，下盖中的 $a^{-1}-b^{-1}$ 换成 $\int w^2(t)t^{-2}dt$。

## 两份谱密度的差

在对数长度 Fourier 实变量 $t$ 上，输出稿的公式给
$$
 \begin{aligned}
   r_0(t)&=2\Re D_1(t+i)-D_2(t),\\
   r_1(t)&=2(1-2/L(t))D_1(t)
                    -\Re\big[(1+(4it-4)/L(t))D_2(t+i)\big].
 \end{aligned}
$$
$D_1(t+i)$ 取边值。对 $x$ 在任意正内紧段，
$$
    N D_1(Nx)\to c/x,\qquad
    N D_2(Nx)\to 2c/x\quad\text{于 }L^1_{\rm loc}.
$$
第一式由逐点大端极限甚至局部一致。第二式用 $2D_1-D_2\ge0$ 且积分 $\Phi_2$ 有限即可。记 $d_{j,N}(x)=D_j(Nx)$。在 (2) 的测试意义中
$$
       D_j(Nx+i)=d_{j,N}+iN^{-1}d_{j,N}'-
                     \tfrac12 N^{-2}d_{j,N}''+O(N^{-4}).
$$
确实 Taylor 展开至三阶，余项的四次导数分部到测试上，只需条带内有界。三阶项也可按 $O(N^{-4})$ 读，因为 $d_{j,N}=O(1/N)$。先在高度 $1-\epsilon$ 作展开再取边值即可。以上分布误差对固定紧支且前四阶导数一致有界的测试也一致。代入两份谱密度，按 $N^3$ 放大后，极限为
$$
    (c/x)''+\tfrac12(2c/x)''
            +\frac4{x^2}(2c/x-c/x)+\frac4x(2c/x)'=0 .
$$
这是 (2)。因此先用紧支于 $(a,b)$ 的 $0\le w^2\le1$，再逼近全区间，即从第一种情形得到 $r_1$ 的下盖。最后 $N^2 D_1(Nx)^2\to c^2/x^2$ 在闭段一致，用 $c=2\mu$ 和输出稿 (3) 扣掉共同单磁方向，给出 (1) 次行。

## 零阶质量图的正交补

还须扣去 $r_0$ 中的 $|D_1(t+i)|^2$。对实 $t$ 记 $B=D_1(t+i)$，则
$$
     2\Re B=D_2+r_0,\qquad
     (t^2+\nu^2-1)\Im B=2t(D_0-\Re B)-2C[m_0(t)] .
$$
后一式由次阶稿 (6) 证明中的同一上边界式取虚部得到。由 $D_0,r_0$ 非负有界可积，$D_2$ 在大端趋零，且 $|C[m_0]|^2\le A[m_0]$、$\int A[m_0]/(1+t^2)<\infty$，可知
$$
              N^2\int_a^b |\Im D_1(Nx+i)|^2dx\to0 .
$$
对实部先去掉尖峰。固定 $0<\epsilon<1$，令 $E_N=\{x\in(a,b):r_0(Nx)\le\epsilon\}$。把开头的 $Z_N$ 替成 $\mathbf1_{E_N}Z_N$ 时，每个光滑测试的向量误差趋零，因为
$$
      N|(a,b)\setminus E_N|\le\epsilon^{-1}
                                \int_{aN}^{bN}r_0(t)dt\to0
$$
且 $\|Z_N\|\le 2N$。故首种下盖在只积分 $E_N$ 时仍成立。此集上在 $t=Nx$ 有
$$
  r_0(t)-(\Re B)^2
       \ge(1-\epsilon/4-o(1))r_0(t)-D_2(t)^2/4 .
$$
又 $N D_2(Nx)\to2c/x$ 在该闭段二次收敛，由一次收敛和 $D_2\le2 D_1$ 即得。在补集直接使用压缩后的非负性，最后送 $\epsilon\downarrow0$。因此 (1) 次行对 $j=0$ 也成立。这个步骤未把上边界的平方直接替换成内部的平方。式 (2) 没有给锐截区间的三阶误差。
