# 两个迹的自旋二输出与两份模型的核对

Lacia，ising-c4-07。采用[三应力有限维式 (2)](triple.md)、[真实双槽校准](../metric/double.md)、[固定质量上的偏振](../../20261211-ising-c4-08-even-spectrum/average.md)和[双迹直接分裂](descendant.md)的条件输入。以下额外假设已知 $T\Theta\Theta$ 为下文两种三点形状按权 $1-f,f$ 的线性组合，$f$ 先为任意实数。本页只核算这一组合的真实双迹自旋二输出，没有由三迹形状直接推出混合假设。

## 结论

设 $m=\int B\,d\pi>0$，$A_0=\pi_{\rm c}m/6$。这里 $A_0$ 是前文的迹谱常数，$A,B$ 另作位置矢量。输出 $p$ 静止，$p^2=M^2$，两槽为 $k,l=p-k$，$q=\sqrt{-k^2}>0,\ r=\sqrt{-l^2}>0$。取第一空间轴沿 $\mathbf k$，第二空间轴垂直。记
$$
          V_\pm=M^2+(q\pm r)^2,\qquad z=\sqrt{V_-/V_+}.
$$
则在此标架上，
$$
 \boxed{\quad
      J_t^*\mathcal U_{\Theta,\Theta}
                  =\frac{A_0}{32} V_-(3-2f-z^2),
               \qquad J_w^*\mathcal U_{\Theta,\Theta}=0 .
       \quad}                                                       \tag{1}
$$
沿 $q\downarrow0$，第一空间轴趋于与零向 $k$ 平行。因此在[metric 端点 (1)](../metric/trace.md)的适配输出标架上，极限为
$$
          \frac{A_0(1-f)}{16}(M^2+r^2) .
                                                                    \tag{2}
$$
它与 $J_\ell^*\kappa J_t=-A_0(1-f)/M^2$ 的输入相符。确实在 $q=0$ 端点的其它项都为迹标签，最后一项读取 $J_t^*\kappa J_\ell[N^2/(N^2+r^2)]=-A_0(1-f)/(M^2+r^2)$，按同样的正长度截断极限即可。未得到矛盾。

## 纯共形三点形状

令 $x$ 为带输出指标的应力点，$y,z_0$ 为两个迹点。用 $A=y-x,\ B=z_0-x,\ u=A^2,\ v=B^2,\ w=(A-B)^2$，设
$$
 \begin{split}
       G^{(0)}_{ij}
           &=N_0(uv)^{-1/2} w^{-5/2}
                \left[(A/u-B/v)_i(A/u-B/v)_j
                              -\frac{w}{3uv}\delta_{ij}\right],\\
       N_0&=-\frac{9m}{8\pi_{\rm c}} .
 \end{split}                                                        \tag{3}
$$
校验平移 Ward。取 $x=y+s n,\ z_0=y+L h$，$n,h$ 是单位矢量。在 $s\downarrow0$ 时，$n_i G^{(0)}_{ij}$ 的 $s^{-3}$ 项角平均为零，$s^{-2}$ 项为 $N_0 L^{-7}(h_j+(n\cdot h)n_j)$。故负的球通量为 $-(16\pi_{\rm c}/3)N_0 L^{-7}h_j$，应等于 $\partial_{y_j}(m L^{-6})=6m L^{-7}h_j$，给所示号和系数。

取输出收缩 $E_{ij}$ 在空间为 $\operatorname{diag}(1,-1)$，时间分量均零。应力真空波为 $2M^2 t$。$E$ 无迹，故在 (3) 用
$$
 \begin{split}
  &E_{ij}\left[
        \tfrac13 \partial_{A_i}\partial_{A_j}
        +\tfrac13 \partial_{B_i}\partial_{B_j}
        -2\partial_{A_i}\partial_{B_j}\right](uv)^{-1/2}
 \end{split}
$$
即可，求导不作用在 $w^{-5/2}$ 上。在实时间序中两条一次逆距的正谱边分取 $a,p-a$，静止系 $\mathbf a=(M/2)(\cos\theta,\sin\theta)$。空间导数给
$$
            -\tfrac83 E_{ij}\mathbf a_i\mathbf a_j
                       =-\tfrac{2M^2}{3}\cos(2\theta).              \tag{4}
$$
以 $b=a-k$ 表剩余边。按[三边的 Fourier 规则 (4)](nested.md#各边的-fourier-核)，$w^{-5/2}$ 的正谱密度为 $b^2\mathbf1_{b\in V_+}/(12\pi_{\rm c})$。和反顺序相减后，取上下管分裂的核为 $b^2\log(-b^2)/(2\pi_{\rm c}i)$ 乘 $1/(12\pi_{\rm c})$，因为当 $\Im k$ 在正时间方向时，$-b^2$ 在正频 $b$ 处取负实轴上侧。管内增长为多项式，故给因果分裂，且 $k\leftrightarrow p-k$ 配 $a\leftrightarrow p-a$ 时交换上下管。

在共同开集，按 $d^3p$ 的输出密度用[直接分裂 (3)–(5)](descendant.md#直接在输出质量壳上分裂)的同一记号，有
$$
       R^{(0)}=\frac{(2\pi_{\rm c})^3 N_0}
                    {12\pi_{\rm c}^3\,2\pi_{\rm c} i}
             \frac{-2 M^2}{3}\frac1{4M}
                \int_0^{2\pi_{\rm c}}\cos(2\theta)
                           b^2\log(-b^2)\,d\theta .                 \tag{5}
$$
这里
$$
                -b^2=\tfrac{V_+}{4}
                   (1-2z\cos\theta+z^2).
$$
对数中 $\log(V_+/4)$ 的贡献为零。以
$\log(1-2z\cos\theta+z^2)=-2\sum_{j\ge1}z^j\cos(j\theta)/j$
取第一个至第三个角系数，得到
$$
          \int_0^{2\pi_{\rm c}} \cos(2\theta)b^2\log(-b^2)\,d\theta
                    =-\frac{\pi_{\rm c}}4 V_-(1-z^2/3).
                                                                    \tag{6}
$$
在 $q=0$ 即 $-\pi_{\rm c}(M^2+r^2)/6$，也可由 $\int\cos(2\theta)(1-\cos\theta)\log(1-\cos\theta)d\theta=\pi_{\rm c}/3$ 直接核对。

由真空波 $2M^2 t$、外测度 $d^3p/(8\pi_{\rm c}^2 M)$ 及实际单位 $R=4i\mathcal U$，(5) 转为 $J_t^*$ 读数须除以 $i M/\pi_{\rm c}^2$。结合 (3) 得到
$$
               U_t^{(0)}=\frac{A_0}{32} V_-(3-z^2).
                                                                    \tag{7}
$$
特别在 $q=0$，(5) 给 $N_0 M(M^2+r^2)/(108i)$。

## 自由标量的导数平方形状

为固定第二个张量的归一，只用一次逆距核按 Wick 配对构造。取自由标量两点 $1/(4\pi_{\rm c}|x-y|)$，应力形状按
$$
          T_{ij}^{\rm f}=\partial_i\varphi\,\partial_j\varphi
                                  -\tfrac12 \delta_{ij}(\partial\varphi)^2,
             \qquad \Theta^{\rm f}=-\tfrac14\Delta:\!\varphi^2\!: .
$$
点内真空配对扣去。两点的迹常数为
$$
       m_{\rm f}=\frac{24}{16}\frac{2}{(4\pi_{\rm c})^2}
                    =\frac{3}{16\pi_{\rm c}^2},
                   \qquad A_{\rm f}=\frac1{32\pi_{\rm c}}.
$$
即两枚 $\Delta$ 作用 $|x|^{-2}$ 给 $24|x|^{-6}$。取 $G^{(1)}$ 为该自由形状乘 $m/m_{\rm f}$，这里没有引入独立的实际自由场扇区。

先不乘 $m/m_{\rm f}$。外槽 $E$ 给两条一次逆距各一次导数，系数为 $-E_{ij}\mathbf a_i(-\mathbf a_j)=M^2\cos(2\theta)/4$。两迹在分离处相当于对另外两个点各作用 $-\Delta/4$，Wightman 上给 $q^2 r^2/16$。三个点的连通 Wick 配对共有八种。因而依[直接分裂 (4)](descendant.md#直接在输出质量壳上分裂)取
$$
      R^{\rm f}=\frac{8}{16(4\pi_{\rm c})^3}
                  \frac{(2\pi_{\rm c})^3}{\pi_{\rm c}^3\,2\pi_{\rm c}i}
                   \frac{M^2 q^2r^2}{4}\frac1{4M}
                 \int_0^{2\pi_{\rm c}}\frac{\cos(2\theta)}{b^2}\,d\theta .
$$
由 (6) 前的 $-b^2$，积分等于 $-2\pi_{\rm c}z^2/(qr)$，用 $V_+(1-z^2)=4qr$ 即得。上式为 $-M q r z^2/(256\pi_{\rm c}^3 i)$。除以相同的 $iM/\pi_{\rm c}^2$，再乘回归一，遂有
$$
                 U_t^{(1)}=\frac{A_0}{8} q r z^2 .
                                                                    \tag{8}
$$
这也直接显示单零极限为零。两个形状的 $J_w^*$ 读数都由跨第一空间轴的反射为零。

## 多项式核验

在固定的输出静止标架先取 $E$，允许 $\mathbf k$ 有任意方向。上式只要乘相对该轴的二倍角余弦。另一偏振同理乘二倍角正弦及相应标架号。两份角系数在硬区均为 $O(1)$，因为 $q,r\asymp Q$，$q-r=O(1)$，$V_-=O(1)$，$z^2=O(Q^{-2})$。真实共同值与所给线性组合的分裂差是相对动量的多项式，按[严格次二次硬界](../metric/hard.md#大动量开集)次数至多一。由两槽对称只余常数。常数在固定输出静止标架没有转动权二，故也必须为零。这里先在固定轴上比较，再将第一轴旋到 $\mathbf k$ 方向。对 (7)、(8) 取 $1-f,f$ 组合，因 $4qr z^2=V_-(1-z^2)$，即得 (1)。
